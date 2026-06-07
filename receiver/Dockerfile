FROM python:3.12 
WORKDIR /app
COPY app.py .
RUN pip install flask && pip install pika 
EXPOSE 5000
CMD ["flask", "run", "--host=0.0.0.0"]