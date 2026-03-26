import pandas as pd
import os


def extract_data(file_paths):
    dataframes = []

    float_columns = [
        "wind_direction",
        "wind_speed",
        "cld_base_ht",
        "visibility",
        "msl_pressure",
        "air_temperature",
        "dewpoint",
        "wetb_temp",
        "rltv_hum",
        "stn_pres",
        "snow_depth",
    ]

    data_type_dict = dict.fromkeys(float_columns, "float64")

    columns_to_keep = ["ob_time"] + float_columns

    for file in file_paths:
        try:
            df = pd.read_csv(
                file, dtype=data_type_dict, na_values=["NA"], usecols=columns_to_keep
            )
            dataframes.append(df)

        except FileNotFoundError:
            print("No file found.")

    if not dataframes:
        print("No data loaded.")
        return None

    return pd.concat(dataframes, ignore_index=True)


def validate_data(df):
    # validate columns
    expected_columns = [
        "ob_time",
        "wind_direction",
        "wind_speed",
        "cld_base_ht",
        "visibility",
        "msl_pressure",
        "air_temperature",
        "dewpoint",
        "wetb_temp",
        "rltv_hum",
        "stn_pres",
        "snow_depth",
    ]

    missing_cols = [col for col in expected_columns if col not in df.columns]

    if missing_cols:
        raise ValueError(f"Data is missing required columns: {missing_cols}")

    # check for incorrect negative values
    non_neg_cols = ["wind_speed", "visibility", "cld_base_ht", "rltv_hum", "snow_depth"]
    negative_check = (df[non_neg_cols] < 0).any()
    incorrect_cols = negative_check[negative_check].index.tolist()

    if incorrect_cols:
        raise ValueError(f"Found negative values in these columns: {incorrect_cols}")

    print("Passed Validation")
    return True


def transform_data(df):

    clean_df = df.copy()

    clean_df["ob_time"] = pd.to_datetime(clean_df["ob_time"], errors="coerce")
    clean_df = clean_df.dropna(subset=["ob_time"])

    clean_df["hour"] = clean_df["ob_time"].dt.hour
    clean_df["month"] = clean_df["ob_time"].dt.month
    clean_df["dayofyear"] = clean_df["ob_time"].dt.dayofyear

    clean_df = clean_df.drop(columns=["ob_time"])

    clean_df["snow_depth"] = clean_df["snow_depth"].fillna(0)

    clean_df = clean_df.dropna(subset=["visibility"])

    clean_df = clean_df.fillna(clean_df.median())

    return clean_df


if __name__ == "__main__":

    script_dir = os.path.dirname(os.path.abspath(__file__))
    data_dir = os.path.join(script_dir, "../data")
    clean_data_dir = os.path.join(script_dir, "../clean_data")

    all_files = [
        os.path.join(
            data_dir,
            "midas-open_uk-hourly-weather-obs_dv-202507_oxfordshire_00605_brize-norton_qcv-1_2019.csv",
        ),
        os.path.join(
            data_dir,
            "midas-open_uk-hourly-weather-obs_dv-202507_oxfordshire_00605_brize-norton_qcv-1_2020.csv",
        ),
        os.path.join(
            data_dir,
            "midas-open_uk-hourly-weather-obs_dv-202507_oxfordshire_00605_brize-norton_qcv-1_2020.csv",
        ),
    ]

    raw_data_df = extract_data(all_files)

    if raw_data_df is not None:
        validate_data(raw_data_df)
        clean_data_df = transform_data(raw_data_df)
        os.makedirs(clean_data_dir, exist_ok=True)
        output_path = os.path.join(
            clean_data_dir, "hourly-weather-obs-2019-2020-2021.csv"
        )

        clean_data_df.to_csv(output_path, index=False)
        print("Clean data saved to clean_data folder")
