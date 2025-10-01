FROM sagemath/sagemath:9.8

WORKDIR /app/backend

COPY requirements.txt .
COPY app.py .
COPY backend ./backend

RUN sage -pip install --upgrade pip
RUN sage -pip install --no-cache-dir -r requirements.txt

# Add /app/backend to PYTHONPATH so imports work
ENV PYTHONPATH=/app/backend

EXPOSE 8000

CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000"]
