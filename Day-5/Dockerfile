FROM python:3.12-slim

WORKDIR /app

COPY Day-5/requirements.txt Day-5/requirements.txt

RUN pip install --no-cache-dir -r Day-5/requirements.txt

COPY Day-5/app.py Day-5/app.py

COPY Day-3/chroma_db Day-3/chroma_db

EXPOSE 8000

CMD ["uvicorn", "app:app", "--app-dir", "Day-5", "--host", "0.0.0.0", "--port", "8000"]