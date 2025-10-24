from utils.connection import connect_mysql, connect_redis, disconnect_redis
from config import *
import mysql.connector
import redis
import json
import comparemodule
import requests

question_id = 23


# 连接MySQL数据库
# def connect_mysql():
#     cnx = mysql.connector.connect(user=mysql_config.user, password=mysql_config.password,
#                                   host=base_host, database=mysql_config.database)
#     return cnx


# 查询答案
def query_answers(question_id):
    conn = connect_mysql()
    cursor = conn.cursor()
    sql = "SELECT answer_id, content , user_id, question_id ,update_time  FROM answers WHERE question_id = " + \
        str(question_id) + \
        " AND update_time < '2023-03-28 19:00:00' AND score = 0 ORDER BY update_time ASC"
    print(sql)
    cursor.execute(sql)
    results = cursor.fetchall()

    cursor.close()
    conn.close()
    return results


# 比较回答，获取相似度
def answer_comp(answer_id, question_id, pic1):
    print("has pic ")
    url = pic_server_config.url + '/answer/comp'
    data = {
        'answerId': answer_id,
        'questionId': question_id,
        'pic1': pic1,
    }
    headers = {'Content-Type': 'application/json'}

    response = requests.post(url, json=data, headers=headers)
    res = response.json()
    print(res)
    if res["code"] == "200":
        similarity = res["data"]["similarity"]
        r = connect_redis()
        # 将json对象转换为字符串并存储到redis中
        key = 'pic_answer_'+str(answer_id)
        value = {
            'answerId': answer_id,
            'similarity': similarity,
            'base64': pic1
        }
        print("set redis key " + key + " :  "+str(similarity))
        r.set(key, json.dumps(value))
        disconnect_redis(r)


# 获取相似度并评分
def get_similarity_and_score(answer):
    # answer_id, content , user_id, question_id ,update_time
    answer_id = answer[0]
    content = answer[1]
    user_id = answer[2]
    question_id = answer[3]
    update_time = answer[4]

    # 连接redis
    r = connect_redis()
    key = "pic_answer_" + str(answer_id)
    value = r.get(key)
    # 存在redis缓存
    if value:
        json_obj = json.loads(value)
        similarity = json_obj.get('similarity')
        if similarity and similarity > 0.9:
            print("Answer id {} has 90 similarity property".format(answer_id))
            judge_score(answer_id)
            # judge_err()
        elif similarity:
            print("Answer id {} has no 90 similarity property".format(answer_id))
        else:
            pic1 = json_obj.get("base64")
            print("Answer id {} has no similarity property".format(answer_id))
            if pic1:
                answer_comp(answer_id, question_id, pic1)
    # 不存在redis缓存
    else:
        print("Answer id {} has no save property".format(answer_id))
        # 截图 + 比较
        url = pic_server_config.url + '/html/shot'
        data = {
            'answerId': answer_id,
            'html': content,
            'cache': True
        }
        headers = {'Content-Type': 'application/json'}

        response = requests.post(url, json=data, headers=headers)
        res = response.json()
        print("shot: " + str(answer_id))
        answer_pic = res["result"]["base64"]
        answer_comp(answer_id, question_id, answer_pic)
    # 断开连接
    disconnect_redis(r)


# 评分函数
now_score = comparemodule.initScore(question_id)
isSecond = False
question_pic = ""


def judge_score(answer_id):
    global isSecond
    global now_score
    conn = connect_mysql()
    cursor = conn.cursor()
    sql = "UPDATE answers SET score = %s WHERE answer_id = %s"
    cursor.execute(sql, (now_score, answer_id))
    conn.commit()
    cursor.close()
    conn.close()
    print(f"judge {answer_id} ==》 {now_score}")
    if isSecond:
        now_score -= 1
    isSecond = (not isSecond)


# def judge_err(user_id,question_id,err="[]"):


# 主函数
if __name__ == '__main__':

    # 获取问题的对应的图片
    question_pic = comparemodule.get_question_pic(question_id)
    # 请求问题下的所有回答
    answers = query_answers(question_id)

    for answer in answers:
        print("answer:")
        print(answer[0])
        get_similarity_and_score(answer)
