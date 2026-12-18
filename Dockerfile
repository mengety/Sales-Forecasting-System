
FROM python:3.12-slim

# Set the working directory inside the container
WORKDIR /app

# Python configuration
ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

# Copy dependencies
COPY requirements.txt .

# Install dependencies
RUN pip install --no-cache-dir -r requirements.txt

# Copy API source code
COPY src/ ./src/

# Copy the trained model
COPY artifacts/ ./artifacts/

# Document the application port
EXPOSE 8000

# Start the FastAPI application
CMD ["sh", "-c", "uvicorn src.api.main:app --host 0.0.0.0 --port ${PORT:-8000}"]
