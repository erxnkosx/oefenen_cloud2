import pika
import time
from datetime import datetime

def send_message():
    connection = pika.BlockingConnection(pika.ConnectionParameters('rabbitmq'))
    channel = connection.channel()
    channel.queue_declare(queue='messages', durable=True)

    message = f"Bericht gestuurd om {datetime.now()}"
    channel.basic_publish(exchange='', routing_key='messages', body=message)
    print(f"Verstuurd: {message}")

    connection.close()

if __name__ == "__main__":
    while True:
        send_message()
        time.sleep(60)
