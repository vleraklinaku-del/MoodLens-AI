
# Use an official Python base image
FROM python:3.11-slim

# Set the working directory
WORKDIR /app

# Configure the model cache and disable analytics
ENV HF_HOME=/app/hf_cache \
    GRADIO_ANALYTICS_ENABLED=False \
    PYTHONUNBUFFERED=1

# Copy the required libraries list
COPY requirements.txt .

# Install CPU-only PyTorch
RUN pip install --no-cache-dir torch==2.8.0 --index-url https://download.pytorch.org/whl/cpu

# Install the remaining Python libraries
RUN pip install --no-cache-dir -r requirements.txt

# Copy the model download script
COPY download_model.py .

# Download the AI model during the build
RUN python download_model.py

# Enable offline model usage
ENV HF_HUB_OFFLINE=1 \
    TRANSFORMERS_OFFLINE=1

# Copy the application and Dockerfile
COPY app.py Dockerfile ./

# Allow access to the application port
EXPOSE 7860

# Start the Gradio application
CMD ["python", "app.py"]
