
FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY . .

# Store database in the mounted volume location
ENV DB_PATH=/data/expenses.db

EXPOSE 5000

CMD ["python", "app.py"]
