FROM python:3.13-slim

WORKDIR /app

ENV PYTHONUNBUFFERED=1

COPY monitor.py watch.py dashboard.py dashboard.html config.json ./
COPY demo-service ./demo-service
COPY tests ./tests

RUN useradd --system --uid 10001 monitoruser \
    && mkdir -p /app/logs \
    && chown -R monitoruser:monitoruser /app

USER monitoruser

EXPOSE 8080

CMD ["python", "watch.py"]
