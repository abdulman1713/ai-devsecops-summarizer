FROM python:3.10-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install -r requirements.txt
RUN pip install torch --index-url https://download.pytorch.org/whl/cpu

COPY . .

EXPOSE 5001

CMD ["python", "app.py"]

