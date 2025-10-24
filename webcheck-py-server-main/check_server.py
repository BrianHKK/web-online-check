import math
import threading
import time
from flask import Flask, request, jsonify
from flask_cors import CORS

from queue import Queue

import time
import mysql.connector
import importlib
import datetime
import requests
import json
import re
from utils.connection import connect_mysql
import difflib


import matplotlib
matplotlib.use('Agg')


# 服务器端代码
app = Flask(__name__)
# CORS(app)
# CORS(app, resources={r"/*": {"origins": "*"}})
CORS(app, resources=r'/*')


answer_queue = Queue()

precondition_flag = "条件不足"


def remove_html_comments(html):
    # 使用正则表达式替换掉注释
    cleaned_html = re.sub(r'<!--.*?-->', '', html, flags=re.DOTALL)
    return cleaned_html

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
    html = remove_html_comments(html)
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
        check_num = module.get_check_num()
        print(result)
        data = {'message': result, 'status': 200, 'num': check_num}
    else:
        data = {'message': "实验标题不匹配", 'status': 400, 'num': 0}
    return data


def calculate_similarity(content1, content2):
    matcher = difflib.SequenceMatcher(None, content1, content2)
    return matcher.ratio()


def check_similarity_of_past_answers(question_id, user_id, answer_id, current_content):
    # 创建新的 cursor
    cnx = connect_mysql()
    cursor = cnx.cursor()

    # 查询过去相同问题的所有答案，排除当前用户提交的答案
    query = ("SELECT answer_id, user_id, content "
             "FROM answers "
             "WHERE question_id = %(question_id)s AND user_id != %(user_id)s")
    data = {'question_id': question_id, 'user_id': user_id}
    cursor.execute(query, data)
    past_answers = cursor.fetchall()

    highest_similarity = 0.0
    highest_similarity_user_id = None
    highest_similarity_answer_id = None

    # 遍历过去的答案，计算相似度
    for (past_answer_id, past_user_id, past_content) in past_answers:
        similarity_ratio = calculate_similarity(current_content, past_content)
        # print(
        #     f"检查{past_user_id}的答案{past_answer_id}与当前答案{answer_id}的相似度为{similarity_ratio}")

        # 设置相似度的阈值，比如0.95，表示相似度大于95%则提示雷同
        if similarity_ratio > 0.95:
            # 记录最高相似度和对应的 user_id
            if similarity_ratio > highest_similarity:
                highest_similarity = similarity_ratio
                highest_similarity_user_id = past_user_id
                highest_similarity_answer_id = past_answer_id

            print(
                f"学生 {user_id} 的回答{answer_id}与过去{past_user_id} 的答案{past_answer_id} 相似度超过95%！")

    if highest_similarity_user_id:
        print(
            f"最高相似度的学生是 {highest_similarity_user_id}，相似度为 {highest_similarity}")
        # 插入或更新到 copy_check 表
        insert_or_update_copy_check(
            cursor, question_id, user_id, highest_similarity_user_id, answer_id, highest_similarity_answer_id, highest_similarity)
    else:
        print(f"没有找到相似度超过95%的学生")
        # 检查是否存在记录，若存在，则删除
        query_exist = ("SELECT * FROM copy_check "
                       "WHERE question_id = %(question_id)s AND (user_id1 = %(user_id)s OR user_id2 = %(user_id)s)")
        data_exist = {'question_id': question_id, 'user_id': user_id}
        cursor.execute(query_exist, data_exist)

        existing_records = cursor.fetchall()  # 获取所有记录

        if existing_records:
            # 打印存在的记录信息
            for record in existing_records:
                print(f"存在的记录：{record}")

            # 确认是否删除
            # 删除所有记录
            query_delete = ("DELETE FROM copy_check "
                            "WHERE question_id = %(question_id)s AND (user_id1 = %(user_id)s OR user_id2 = %(user_id)s)")
            cursor.execute(query_delete, data_exist)
            print("删除记录成功")

    cnx.commit()

    # 关闭新的 cursor
    cursor.close()


def insert_or_update_copy_check(cursor, question_id, user_id1, user_id2, answer_id1, answer_id2, similarity):
    # 查询是否已存在记录
    query_exist = ("SELECT * FROM copy_check "
                   "WHERE question_id = %(question_id)s AND ((user_id1 = %(user_id1)s AND user_id2 = %(user_id2)s) OR "
                   "(user_id1 = %(user_id2)s AND user_id2 = %(user_id1)s))")
    data_exist = {'question_id': question_id,
                  'user_id1': user_id1, 'user_id2': user_id2}
    cursor.execute(query_exist, data_exist)
    existing_record = cursor.fetchone()

    if existing_record:
        # 更新已存在的记录
        query_update = ("UPDATE copy_check "
                        "SET similarity = %(similarity)s "
                        "WHERE question_id = %(question_id)s AND ((user_id1 = %(user_id1)s AND user_id2 = %(user_id2)s) OR "
                        "(user_id1 = %(user_id2)s AND user_id2 = %(user_id1)s))")
        data_update = {'question_id': question_id, 'user_id1': user_id1,
                       'user_id2': user_id2, 'similarity': similarity}
        cursor.execute(query_update, data_update)
        print("更新成功")
    else:
        # 插入新记录
        query_insert = ("INSERT INTO copy_check (question_id, user_id1, user_id2, answer_id1, answer_id2, similarity) "
                        "VALUES (%(question_id)s, %(user_id1)s, %(user_id2)s, %(answer_id1)s, %(answer_id2)s, %(similarity)s)")
        data_insert = {'question_id': question_id, 'user_id1': user_id1,
                       'user_id2': user_id2, 'answer_id1': answer_id1, 'answer_id2': answer_id2, 'similarity': similarity}
        res = cursor.execute(query_insert, data_insert)
        print("插入成功", res)


def job(question_id, user_id, screen_width=None):
    global times
    print("I'm working... " + str(times))

    # 连接数据库
    # cnx = mysql.connector.connect(user='web', password='web123',
    #                               host='172.31.233.204', database='web')
    cnx = connect_mysql()
    cursor = cnx.cursor()
    times += 1

    query_time_limit = ""  # 如果检查次数大于1，需要限制当前搜索的提交内容是上次的

    # 执行查询操作
    query = ("SELECT answer_id, question_id, user_id, content, update_time, score , submit_times  "
             "FROM answers "
             "WHERE question_id = %(question_id)s AND user_id = %(user_id)s " + query_time_limit)

    # 查询的问题ID为1，且user_id与变量a相同
    data = {'question_id': question_id, 'user_id': user_id}
    print(str(question_id) + " question's query sql: " + query)
    cursor.execute(query, data)

    # 处理查询结果
    for (answer_id, question_id, user_id, content, update_time, score, submit_times) in cursor:
        options = {
            "answer_id": answer_id,
            "question_id": question_id,
            "user_id": user_id,
            "content": content,
            "update_time": update_time,
            "score": score,
            "submit_times": submit_times,
            "screen_width": screen_width
        }
        try:
            print(f"----------检查学生{user_id}-----------")
            json = {
                "html": content,
                "title": question_id
            }
            # / html / check

            res = check_code(content, question_id, options)
            print(f"回答id:{answer_id} " + str(res))

            # 如果res["message"]字符串数组里面元素包含 子串precondition_flag，则赋值为60分
            if len(res["message"]) > 0 and precondition_flag in res["message"][0]:
                score = max(60, score)

            # if precondition_flag in res["message"]:
            #     score = max(60, score)
            # 存储学生的错误,同时评分
            save_err(user_id, question_id,
                     res["message"], score, submit_times, res['num'])

            similarity_thread = threading.Thread(target=check_similarity_of_past_answers, args=(
                question_id, user_id, answer_id, content))
            similarity_thread.start()
        except Exception as e:
            error_message = str(e)
            print(f"检查学生{user_id} 出错 error: {error_message}")
            # 保存错误信息
            if error_message == 'Message: timeout: Timed out receiving message from renderer: 300.000':
                save_err(user_id, question_id, [
                         "检查超时，请稍后再试"], score, submit_times - 1, 1)
            elif 'javascript error' in error_message:
                match = re.search(r'(.+?)\(', error_message, re.DOTALL)
                if match:
                    content_before_error = match.group(1)
                    save_err(user_id, question_id, [
                        content_before_error], score, submit_times, 1)
                else:
                    save_err(user_id, question_id, [
                        "JS错误"], score, submit_times, 1)
            else:
                save_err(user_id, question_id, [
                    "校验异常，请稍后再试"], score, submit_times - 1, 1)

    print("---------------------")

    # 关闭数据库连接
    cursor.close()
    cnx.close()


def save_err(user_id, question_id, content, old_score=0, submit_times=0, check_num=0):
    err_number = len(content)
    content = str(content)
    # 连接数据库
    cnx = mysql.connector.connect(user='web', password='web123',
                                  host='172.31.233.204', database='web')
    cursor = cnx.cursor()
    update_time = datetime.datetime.now()  # 获取当前时间

    # 提交记录
    # 检查记录是否已经存在
    query = (
        'SELECT * FROM `errs` WHERE question_id = %(question_id)s AND user_id = %(user_id)s')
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
    update_query = ("UPDATE answers SET score = %(score)s , submit_times = %(submit_times)s  WHERE question_id = %(" +
                    "question_id)s AND user_id = %(user_id)s")

    data = {
        "score": old_score,
        "submit_times": submit_times + 1,
        "question_id": question_id,
        "user_id": user_id
    }
    # check_num:校验点 、 err_number：错误点
    new_score = math.ceil(100 * (check_num - err_number) / check_num)
    print(f"check_num:{check_num}、err_num:{err_number}、new_score:{new_score}")

    if new_score >= old_score:
        data["score"] = old_score + \
            (new_score - old_score) * max(0.0, (10 - submit_times) * 0.1)
    cursor.execute(update_query, data)
    cnx.commit()

    print("修改分数：" + str(data))

    # 关闭数据库连接
    cursor.close()
    cnx.close()


# 处理队列中的元素
def process_queue():
    while True:
        if not answer_queue.empty():
            item = answer_queue.get()
            func(item['userId'], item['questionId'], item.get("screenWidth"))
        time.sleep(2)


# 模拟处理函数
def func(user_id, question_id, screen_width=None):
    job(question_id, user_id, screen_width)
    print(
        f"Processing userId: {user_id}, questionId: {question_id} , screenWidth: {screen_width}")


# 添加元素到队列
def add_to_queue(user_id, question_id, screen_width=None):
    answer_queue.put(
        {'userId': user_id, 'questionId': question_id, 'screenWidth': screen_width})


# 处理客户端请求
@app.route('/check_queue', methods=['POST'])
def check_queue():
    data = request.json
    user_id = data['userId']
    question_id = data['questionId']
    screen_width = data.get("screenWidth")

    add_to_queue(user_id, question_id, screen_width)
    return 'Added to queue'


# POST 接口函数
@app.route('/check_similarity', methods=['POST'])
def check_similarity():
    try:
        # 获取请求中的参数
        question_id = request.json['questionId']
        print(f"检查相似度，question_id: {question_id}")
        # 连接数据库
        cnx = connect_mysql()
        cursor = cnx.cursor()

        # 查询同一问题下的所有答案记录
        query = ("SELECT answer_id, user_id, content "
                 "FROM answers "
                 "WHERE question_id = %(question_id)s")
        data = {'question_id': question_id}
        cursor.execute(query, data)
        answers = cursor.fetchall()

        # 遍历答案记录，调用检查相似度的函数
        for (answer_id, user_id, content) in answers:
            check_similarity_of_past_answers(
                question_id, user_id, answer_id, content, cnx)

        # 关闭数据库连接
        cursor.close()
        cnx.close()

        return jsonify({'status': 'success'})

    except Exception as e:
        return jsonify({'status': 'error', 'message': str(e)})


# 获取 copy_check 表中数据
@app.route('/get_copy_check', methods=['GET', 'OPTIONS'])
def get_copy_check():
    try:
        # 获取请求中的参数
        question_id = request.args.get('questionId')
        user_id = request.args.get('userId')
        print(
            f"获取 copy_check 表中的所有数据，question_id: {question_id}, user_id: {user_id}")

        # 连接数据库
        cnx = connect_mysql()
        cursor = cnx.cursor()

        # 构建查询 copy_check 表的 SQL 语句
        if question_id and user_id:
            query = ("SELECT * FROM copy_check "
                     "WHERE question_id = %(question_id)s AND (user_id1 = %(user_id)s OR user_id2 = %(user_id)s)")
            data = {'question_id': question_id, 'user_id': user_id}
            cursor.execute(query, data)
        elif question_id:
            query = ("SELECT * FROM copy_check "
                     "WHERE question_id = %(question_id)s")
            data = {'question_id': question_id}
            cursor.execute(query, data)
        elif user_id:
            query = ("SELECT * FROM copy_check "
                     "WHERE user_id1 = %(user_id)s OR user_id2 = %(user_id)s")
            data = {'user_id': user_id}
            cursor.execute(query, data)
        else:
            query = "SELECT * FROM copy_check"
            cursor.execute(query)

        copy_check_data = cursor.fetchall()

        # 关闭数据库连接
        cursor.close()
        cnx.close()

        return jsonify({'status': 'success', 'data': copy_check_data})

    except Exception as e:
        return jsonify({'status': 'error', 'message': str(e)})


@app.route('/get_copy_check_table', methods=['POST'])
def get_copy_check_table():
    try:
        # 获取请求中的 JSON 数据
        request_data = request.json

        # 连接数据库
        cnx = connect_mysql()
        cursor = cnx.cursor()

        # 构建查询 copy_check 表的 SQL 语句
        query = ("SELECT copy_check.question_id, copy_check.user_id1, copy_check.user_id2, "
                 "copy_check.answer_id1, copy_check.answer_id2, copy_check.similarity, "
                 "question.title, answers1.content as content1, answers2.content as content2 "
                 "FROM copy_check "
                 "JOIN question ON copy_check.question_id = question.question_id "
                 "JOIN answers AS answers1 ON copy_check.answer_id1 = answers1.answer_id "
                 "JOIN answers AS answers2 ON copy_check.answer_id2 = answers2.answer_id")

        # 如果存在 question_id 参数，则添加 WHERE 子句
        if 'question_id' in request_data:
            query += " WHERE copy_check.question_id = %(question_id)s"
            data = {'question_id': request_data['question_id']}
            cursor.execute(query, data)
        else:
            cursor.execute(query)

        # 获取查询结果
        result = cursor.fetchall()

        # 关闭数据库连接
        cursor.close()
        cnx.close()

        # 格式化结果为 JSON 数据并返回
        response_data = []
        for row in result:
            item = {
                'title': row[6],
                'user_id1': row[1],
                'user_id2': row[2],
                'content1': row[7],
                'content2': row[8],
                'similarity': row[5]
            }
            response_data.append(item)

        return jsonify({'status': 'success', 'data': response_data})

    except Exception as e:
        return jsonify({'status': 'error', 'message': str(e)})


def get_question_ids():
    cnx = connect_mysql()
    cursor = cnx.cursor()

    query = "SELECT question_id FROM question"
    cursor.execute(query)
    question_ids = [row[0] for row in cursor.fetchall()]

    cursor.close()
    cnx.close()

    return question_ids


# 查重所有的答案
@app.route('/check_all', methods=['POST'])
def check_all():
    try:
        question_ids = get_question_ids()
        print(f"question_ids: {question_ids}")
        for question_id in question_ids:
            url = f"http://localhost:5540/check_similarity"
            payload = {'questionId': question_id}
            response = requests.post(url, json=payload)

            if response.status_code == 200:
                print(
                    f"Success: Check similarity for question_id {question_id}")
            else:
                print(
                    f"Error: Failed to check similarity for question_id {question_id}, Status Code: {response.status_code}, Response: {response.text}")
                return jsonify({'status': 'error', 'message': response.text})
        return jsonify({'status': 'success', 'message': '查重完成'})
    except Exception as e:
        return jsonify({'status': 'error', 'message': str(e)})


if __name__ == '__main__':
    # 创建并启动线程
    for _ in range(3):
        t = threading.Thread(target=process_queue)
        t.daemon = True
        t.start()

    # 启动服务器
    app.run(host='0.0.0.0', port=5540, debug=False)
