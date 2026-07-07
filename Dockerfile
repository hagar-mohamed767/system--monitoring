FROM python:3.11-alpine
WORKDIR /app
COPY monitor.py .
ENV PYTHONUNBUFFERED=1
CMD ["python", "monitor.py"]
