FROM python:3.9-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY ./src .

COPY run_all.py .

CMD ["tail", "-f", "/dev/null"]