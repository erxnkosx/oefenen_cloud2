from flask import Flask, render_template_string
import pika

app = Flask(__name__)

HTML_TEMPLATE = """
<!doctype html>
<html>
  <head>
    <title>Ontvangen berichten</title>
  </head>
  <body>
    <h1>Ontvangen berichten</h1>
    {% if messages %}
      <ul>
        {% for msg in messages %}
          <li>{{ msg }}</li>
        {% endfor %}
      </ul>
    {% else %}
      <p>Geen berichten in de wachtrij.</p>
    {% endif %}
  </body>
</html>
"""

messages = []

@app.route("/")
def index():
    connection = pika.BlockingConnection(pika.ConnectionParameters('rabbitmq'))
    channel = connection.channel()
    channel.queue_declare(queue='messages', durable=True)

    while True:
        method_frame, header_frame, body = channel.basic_get(queue='messages', auto_ack=True)
        if method_frame:
            messages.append(body.decode())
        else:
            break

    connection.close()
    return render_template_string(HTML_TEMPLATE, messages=messages)

