
FROM python:3.14-slim

# Create a dedicated non-root user
RUN useradd --uid 1000 --create-home appuser

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY . .

# Give the application directory to appuser
RUN chown -R appuser:appuser /app

EXPOSE 5000

USER 1000

CMD ["python", "app.py"]
