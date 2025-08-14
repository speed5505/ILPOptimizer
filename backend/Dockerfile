# Use SageMath image (x86_64 emulation for Apple Silicon)
FROM --platform=linux/amd64 sagemath/sagemath:9.8


# Set working directory inside container
WORKDIR /app

# Copy backend folder into /app/backend in container
COPY . /app/backend

# Install Python dependencies
RUN sage -pip install fastapi uvicorn[standard] 

# Expose FastAPI port
EXPOSE 8000

# Run Uvicorn
CMD ["uvicorn", "backend.app:app", "--host", "0.0.0.0", "--port", "8000", "--reload"]
