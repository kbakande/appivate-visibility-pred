FROM python:3.10

WORKDIR /app

COPY src/frontend/requirements.txt requirements.txt

# COPY system_certificate_SF.pem /usr/local/share/ca-certificates/skyforge.crt

# ENV REQUESTS_CA_BUNDLE=/usr/local/share/ca-certificates/skyforge.crt
# RUN apt-get update && update-ca-certificates

# RUN echo $REQUESTS_CA_BUNDLE



RUN pip install -r requirements.txt

COPY src/frontend .

EXPOSE 8501

ENTRYPOINT ["streamlit", "run", "dashboard.py"]