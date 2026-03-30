FROM python:3.14

WORKDIR /app

COPY src/frontend/requirements.txt requirements.txt

COPY system_certificate_SF.pem /usr/local/share/ca-certificates/skyforge.crt

ENV REQUESTS_CA_BUNDLE=/usr/local/share/ca-certificates/skyforge.crt
RUN apt-get update && update-ca-certificates



RUN pip install -r requirements.txt

COPY src/frontend .

EXPOSE 8501

ENTRYPOINT ["streamlit", "run", "dashboard.py"]