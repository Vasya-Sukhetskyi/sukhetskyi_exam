FROM python:3.11-slim
WORKDIR /app
COPY 13_sukhetskyi.py .
CMD ["python", "13_sukhetskyi.py"]