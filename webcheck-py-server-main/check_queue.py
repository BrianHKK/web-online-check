import pika

def send_message(user_id, question_id):
    connection = pika.BlockingConnection(pika.ConnectionParameters('localhost'))
    channel = connection.channel()

    channel.queue_declare(queue='待处理事件')

    message = f'{user_id} {question_id}'
    channel.basic_publish(exchange='', routing_key='待处理事件', body=message)

    print(f'Sent message: {message}')

    connection.close()

# 使用示例
user_id = 123
question_id = 456
send_message(user_id, question_id)
