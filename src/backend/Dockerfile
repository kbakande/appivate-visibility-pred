FROM python:3.10

WORKDIR /app

COPY src/backend/requirements.txt .

# COPY system_certificate_SF.pem /usr/local/share/ca-certificates/skyforge.crt
# ENV REQUESTS_CA_BUNDLE=/usr/local/share/ca-certificates/skyforge.crt

# RUN apt-get update && update-ca-certificates
RUN pip install -r requirements.txt

COPY src/backend .

RUN mkdir -p clean_data
COPY clean_data clean_data/.


EXPOSE 5000

ENTRYPOINT ["fastapi", "run", "app.py","--host","0.0.0.0","--port","5000"]
