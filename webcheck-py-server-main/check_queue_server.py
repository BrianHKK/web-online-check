from flask import Flask, request
import threading
import queue
import time

app = Flask(__name__)

# 全局队列
check_queue = queue.Queue()

# 处理队列的函数
def process_queue():
    while True:
        user_id, question_id = check_queue.get()  # 获取队列中的第一个元素
        if user_id and question_id:
            # 调用 func 处理 user_id 和 question_id
            func(user_id, question_id)
        time.sleep(1)  # 避免过于频繁地检查队列

# 新建三个线程处理队列
for _ in range(3):
    threading.Thread(target=process_queue).start()

# 提供 POST 接口
@app.route('/add_to_queue', methods=['POST'])
def add_to_queue():
    user_id = request.form.get('userId')
    question_id = request.form.get('questionId')
    if user_id and question_id:
        check_queue.put((user_id, question_id))
        return "Added to queue"
    else:
        return "Invalid parameters"

# 示例的 func 函数，你需要替换成实际的处理逻辑
def func(user_id, question_id):
    print(f'Processing User ID={user_id}, Question ID={question_id}')

if __name__ == '__main__':
    app.run()
