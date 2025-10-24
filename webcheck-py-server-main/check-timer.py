import time
import mysql.connector
import importlib
import datetime
import requests
import json
import matplotlib


# 读取 实验对应的校验模块列表
def init_code_list():
    code_list = {}
    with open('data.json', encoding='utf-8') as a:
        # 读取文件
        code_list = json.load(a)
        print(code_list)
    return code_list


code_list = init_code_list()  # 读取实验对应的校验模块列表
check_modules = {}

# 记录当前校验的次数
times = 0


def check_code(html, question_id, options=None):
    global check_modules
    question_id = str(question_id)
    print("check question id:" + question_id)

    module = check_modules.get(code_list[question_id])
    if module == None:
        # 动态导入模块
        print("导入模块")
        module = importlib.import_module(code_list[question_id])
        check_modules[code_list[question_id]] = module

    data = {}
    if str(question_id) in code_list.keys():
        # 调用模块中的函数并获取返回值
        result = module.check(html, options)
        print(result)
        data = {'message': result, 'status': 200}
    else:
        data = {'message': "实验标题不匹配", 'status': 400}
    return data


def job(question_id):
    global times
    print("I'm working... " + str(times))

    # 连接数据库
    cnx = mysql.connector.connect(user='web', password='web123',
                                  host='172.31.233.204', database='web')
    cursor = cnx.cursor()
    times += 1

    query_time_limit = ""  # 如果检查次数大于1，需要限制当前搜索的提交内容是上次的

    # 执行查询操作
    query = ("SELECT answer_id, question_id, user_id, content, update_time,score "
             "FROM answers "
             "WHERE question_id = %(question_id)s " + query_time_limit + " ORDER BY update_time ASC")

    data = {'question_id': question_id}  # 查询的问题ID为1
    print(str(question_id) + " question 's query sql:" + query)
    cursor.execute(query, data)
    count = 0
    errs = [0] * 15
    # 处理查询结果
    for (answer_id, question_id, user_id, content, update_time, score) in cursor:
        options = {
            "answer_id": answer_id,
            "question_id": question_id,
            "user_id": user_id,
            "content": content,
            "update_time": update_time,
            "score": score
        }
        # 如果没评分数才管
        if score == 0:
            try:
                print(f"----------检查学生{user_id}-----------")
                json = {
                    "html": content,
                    "title": question_id
                }
                # / html / check

                res = check_code(content, question_id, options)
                count += 1
                print(f"回答id:{answer_id} -- 当前第{str(count)}：" + str(res))
                errs[res["message"].__len__()] += 1
                # 存储学生的错误,同时评分
                save_err(user_id, question_id, res["message"], i)
            except Exception as e:
                print(f"检查学生{user_id} 出错 error:" + str(e))
                save_err(user_id, question_id, ["执行学生代码异常，请检查html是否正确"])
        else:
            print(f"----------跳过学生{user_id}---问题：{question_id}--------")
    print(f"\nquestion id: {question_id} 的最终统计结果")
    print(errs)
    print("---------------------")

    # 关闭数据库连接
    cursor.close()
    cnx.close()


def save_err(user_id, question_id, content):
    err_number = len(content)
    content = str(content)
    # 连接数据库
    cnx = mysql.connector.connect(user='web', password='web123',
                                  host='172.31.233.204', database='web')
    cursor = cnx.cursor()
    update_time = datetime.datetime.now()  # 获取当前时间

    # 提交记录
    # 检查记录是否已经存在
    query = ('SELECT * FROM `errs` WHERE question_id = %(question_id)s AND user_id = %(user_id)s')
    query_values = {
        "question_id": question_id,
        "user_id": user_id
    }
    cursor.execute(query, query_values)
    result = cursor.fetchall()  # 获取所有记录，实际上就一条
    if result:
        # 如果记录已经存在，则更新该记录的内容
        update_data = (
            'UPDATE `errs` SET content = %(content)s , update_time = %(update_time)s WHERE question_id = %(question_id)s AND user_id = %(user_id)s')
        update_values = {
            "content": content,
            "update_time": update_time,
            "question_id": question_id,
            "user_id": user_id
        }
        cursor.execute(update_data, update_values)
    else:
        # 如果记录不存在，则插入一条新记录
        add_data = ('INSERT INTO errs '
                    '(question_id, user_id , content , update_time) '
                    'VALUES (%(question_id)s, %(user_id)s , %(content)s , %(update_time)s)')
        add_values = {
            "content": content,
            "update_time": update_time,
            "question_id": question_id,
            "user_id": user_id
        }
        cursor.execute(add_data, add_values)

    # 提交更改
    cnx.commit()

    # 修改分数
    update_query = "UPDATE answers SET score = %(score)s WHERE question_id = %(question_id)s AND user_id = %(user_id)s"
    data = {
        "score": 0,
        "question_id": question_id,
        "user_id": user_id
    }
    if err_number == 0:
        # 全对的
        data["score"] = 100
        cursor.execute(update_query, data)
        cnx.commit()
    elif times == 4:
        # 最后一次了还有错的
        data["score"] = 60
        cursor.execute(update_query, data)
        cnx.commit()
    print("修改分数：" + str(data))

    # 关闭数据库连接
    cursor.close()
    cnx.close()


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
