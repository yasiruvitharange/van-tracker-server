# Use a lightweight official Python environment
FROM python:3.10-slim

# Create an app folder inside the container
WORKDIR /app

# Copy dependencies and install them
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Copy all code files (app.py, templates, etc.) into the container
COPY . .

# Expose port 7860 (Hugging Face forces all traffic through port 7860)
EXPOSE 7860

# Start the eventlet production real-time socket server
CMD ["gunicorn", "-k", "eventlet", "-w", "1", "-b", "0.0.0.0:7860", "app:socketio"]
