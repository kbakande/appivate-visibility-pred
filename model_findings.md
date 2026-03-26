# Classification Model


Model results:

               precision    recall  f1-score   support

            0       0.46      0.30      0.36        86
            1       0.53      0.26      0.35       371
            2       0.95      0.99      0.97      4800

        accuracy                        0.93      5257
       macro avg    0.64      0.52      0.56      5257
    weighted avg    0.91      0.93      0.91      5257

3 visibility classes:

- 0 (low visibility)
- 1 (medium visibility)
- 2 (high visibility)

Support column shows that dataset is imbalanced as almost all observations are in the high visibility class. This is good because it shows visibility is mostly good (which is realistic for weather), but not great for modelling.

For the high visibility class, the model predicts good visibility well, but struggles with the other two classes.

Accuracy is also off as it looks good that it is 0.93 (93% accurate), but that's because it's mainly predicting on high visibility.

Classification model performed well at identifying high visibility conditions but struggled to detect lower visibility classes due to significant class imbalance in the dataset. This limits the usefulness of the classification approach for operational forecasting.

-----

# Linear Regression Model


Predicting continuous visibility values by using available meteorological variables.

Model trained using an 80/20 train-test split and evaluated using MAE and R2.

Model performance:

    MAE: 745.0256890422336
    R2: 0.4740261869224467

MAE indicates that predictions are on average appx 745 decametres (7.5km) away from observed visibility values. R2 score of 0.47 suggests the model explains roughly 47% of variance in visibility observations, indicating meteorologies variables provide meaningful predictive info.

Scatter plot shows positive relationships between predictions and observations. Although spread due to varied atmospheric conditions, the model still shows an upward trend where higher observed visibility corresponds to higher predicted visibility.

Regression coefficients suggest dewpoint temperature has the strongest influence on the model's visibility predictions, likely because it reflects atmospheric moisture conditions associated with fog and reduced visibility. Other moisture related variables like relative humidity also contribute to the model.

-------
# Model Comparison


Both classification and regression approaches explored for predicting runway visibility. While classification model received a high accuracy score, the dataset shows much imbalance, with the majority representing high visibility conditions.

Regression model avoids this issue by predicting continuous visibility values rather than categories, preserving full info contained within observations and allow ops to make decisions off the back of predictions.

For these reasons, we're best going with linear regression.

Model predicts current visibility, so we need to shift target variable forward by adding to the model.
