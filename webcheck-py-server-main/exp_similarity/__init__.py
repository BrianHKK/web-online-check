
import mysql.connector
import redis
import json
import comparemodule
import requests
from config import *


# 连接MySQL数据库
def connect_mysql():
    cnx = mysql.connector.connect(user=mysql_config.user, password=mysql_config.password,
                                  host=base_host, database=mysql_config.database)
    return cnx


# 连接Redis
def connect_redis():
    redis_pool = redis.ConnectionPool(
        host=redis_config.host, port=redis_config.port, db=redis_config.db, password=redis_config.password, socket_timeout=10)
    r = redis.Redis(connection_pool=redis_pool)
    return r


# 断开连接
def disconnect_redis(redis_conn):
    redis_conn.connection_pool.disconnect()


# 比较回答，获取相似度
def answer_comp(answer_id, question_id, answer_pic):
    print("answer_comp: " + str(question_id) + " / " + str(answer_id))
    if answer_pic == None:
        print("传入的图片参数为空")

    url = pic_server_config.url + '/answer/comp'
    data = {
        'answerId': answer_id,
        'questionId': question_id,
        'pic1': answer_pic,
    }
    headers = {'Content-Type': 'application/json'}

    response = requests.post(url, json=data, headers=headers)
    try:
        print(response)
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
                'base64': answer_pic
            }
            print("set redis key " + key + " :  "+str(similarity))
            r.set(key, json.dumps(value))
            disconnect_redis(r)
            return similarity
    except Exception as e:
        print("JSON转化失败" + str(e))
        print(str(response))
        return -1
    print("请求比较相似度失败")
    return 0


# 获取相似度并评分
def get_similarity_and_score(answer_id, question_id, content, user_id, target_similarity, screen_width=None):
    errs = []

    # 连接redis
    r = connect_redis()
    key = "pic_answer_" + str(answer_id)

    # value = r.get(key)
    value = False

    # 存在redis缓存
    if value:
        json_obj = json.loads(value)
        similarity = json_obj.get('similarity')
        if similarity and similarity > target_similarity:
            # print(f"Answer id {str(answer_id)} has  {str(target_similarity)} similarity property")
            print("Answer id {} has {} similarity property".format(
                answer_id, target_similarity))
        elif similarity:
            print("Answer id {} has no {} similarity property".format(
                answer_id, target_similarity))
            errs.append("相似度不超过 {}".format(target_similarity))
        else:
            pic1 = json_obj.get("base64")
            print("Answer id {} has no similarity property".format(answer_id))
            if pic1:
                similarity = answer_comp(answer_id, question_id, pic1)
                if similarity == -1:
                    errs.append("请求量过大，截图比较相似度错误。")
                elif similarity < target_similarity:
                    errs.append("相似度不超过{}".format(target_similarity))

            else:
                print(key + " 缓存中不存在base64属性(不可能事件)")

    # 不存在redis缓存
    else:
        # 截图 + 比较
        print("Answer id {} has no save property".format(answer_id))
        answer_pic = comparemodule.get_answer_pic(
            answer_id, content, False, question_id, screen_width)
        similarity = answer_comp(answer_id, question_id, answer_pic)
        if similarity == -1:
            errs.append("请求量过大，截图比较相似度错误。")
        elif similarity < target_similarity:
            errs.append("相似度不超过{}".format(target_similarity))

    # 断开连接
    disconnect_redis(r)
    return errs


# 要求传入options，获取问题的id
def check(html, options):
    answer_id = options["answer_id"]
    question_id = options["question_id"]
    content = options["content"]
    user_id = options["user_id"]
    target_similarity = options.get("target_similarity") or 0.9

    print("Answer ID: {}".format(answer_id))
    print("Question ID: {}".format(question_id))
    print("User ID: {}".format(user_id))
    print("Target Similarity: {}".format(target_similarity))

    errs = []
    errs.extend(get_similarity_and_score(
        answer_id, question_id, content, user_id, target_similarity))
    return errs
