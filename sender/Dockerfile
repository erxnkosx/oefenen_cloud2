FROM python:3.12 
WORKDIR /app
COPY app.py .
RUN pip install pika 
EXPOSE 5000
CMD ["python", "app.py"]