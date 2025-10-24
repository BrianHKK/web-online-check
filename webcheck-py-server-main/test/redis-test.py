import redis
import json
import requests
from config import redis_config, base_url


# 在每次调用接口的时候连接Redis，并进行数据操作
def redis_operation():
    redis_pool = redis.ConnectionPool(
        host=redis_config.host, port=redis_config.port, db=redis_config.db, password=redis_config.password)
    redis_conn = redis.Redis(connection_pool=redis_pool)

    # 将对象序列化为JSON字符串，并存储到Redis中
    obj = {'answerId': 1, 'base64': 'xxxx'}
    json_str = json.dumps(obj)
    redis_conn.set('abc', json_str)

    # 从Redis中获取JSON字符串，并反序列化为Python对象
    json_str = redis_conn.get('abc')
    obj = json.loads(json_str)
    print(obj['base64'])

# redis_operation()


# 请求问题的html
def get_question_html(question_id):
    url = base_url + '/question/search'
    params = {'questionId': question_id}  # 替换成实际的questionId
    response = requests.get(url, params=params)

    if response.status_code == 200:
        data = response.json()
        # print(data["data"])
        return data["data"]
    else:
        print('请求失败，状态码：', response.status_code)


get_question_html("23")
