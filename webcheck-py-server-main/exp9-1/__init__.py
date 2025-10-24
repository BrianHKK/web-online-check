import redis
import comparemodule
import mysql
import requests
import json
from config import *
import exp_similarity
import checkmodule
import time
from selenium.webdriver.common.by import By

"""
实验9.1 （欢度春节）检查项
1. 标题“欢度春节”，文本正确，图片链接正确。
2. 参考教材10.1，使用三行二列模式的div结构。
3. 参考教材10.2，使用无序列表+超链接来设计导航菜单。
4. 去除菜单列表项前的符号，并通过设置列表项浮动使其水平排列。
5. 使用3号标题表示"欢度新春佳节",设置字间距为6px。
6. 相似度需大于0.9。
"""


def get_check_num():
    return 9


# 要求传入options，获取问题的id
def check(html, options):
    answer_id = options["answer_id"]
    question_id = options["question_id"]
    content = options["content"]
    user_id = options["user_id"]
    target_similarity = options.get("target_similarity") or 0.9
    screen_width = options.get("screen_width") or 1024

    print("Answer ID: {}".format(answer_id))
    print("Question ID: {}".format(question_id))
    print("Content: {}".format(content))
    print("User ID: {}".format(user_id))
    print("Target Similarity: {}".format(target_similarity))
    print("screen_width: {}".format(screen_width))

    errs = []

    #
    driver = checkmodule.initDriver(html)
    driver.set_window_size(screen_width, 768)

    # 等待页面渲染完成
    errs.extend(checkmodule.checkTitle(driver, "欢度春节"))
    time.sleep(0.2)

    # 1. 校验图片：http://172.31.233.204/resource/img/exp9_2.jpg
    errs.extend(checkmodule.checkImgSrc(
        driver, "http://172.31.233.204/resource/img/exp9_2.jpg"))

    # 1. 检查页面文字
    contentArr = ["首页", "博客", "设计", "论坛", "关于",
                  "欢度新春佳节", "Copyrights", "前端开发工作室", "中国江苏"]
    errs.extend(checkmodule.checkContentArr(driver, contentArr))

    # 2. 校验外层的三个div
    body_children = driver.find_elements(By.XPATH, '//body/div')
    print(len(body_children))
    if len(body_children) == 3:
        print("外层的三个div校验通过！")
        if len(body_children[1].find_elements(By.XPATH, '*')) == 2:
            print("body_children[1]有两个直接子元素，校验通过！")
        else:
            print("body_children[1]没有两个直接子元素，校验失败。")
            errs.append("三行二列模式的div结构错误")
    else:
        print("外层的三个div校验失败。")
        errs.append("三行二列模式的div结构错误")

    # 3. 检查 li + a
    anchor_li_num = driver.find_elements(By.XPATH, '//li/a')
    if len(anchor_li_num) == 0:
        errs.append("结构：未使用无序列表+超链接")

    # 4. 检查列表项符号
    # ul样式为“去除列表项前的符号”;
    errs.extend(checkmodule.checkCSSWithCondition(
        driver, "ul", "list-style", ["none", "outside none none"], "ul列表项符号未去除"))

    if "float" not in driver.page_source:
        errs.append("未设置浮动属性")

    # 5. 检查"字间距"
    errs.extend(checkmodule.checkCSSWithCondition(
        driver, "h3", "letter-spacing", ["6px"], "未设置h3字间距"))

    errs.extend(exp_similarity.get_similarity_and_score(
        answer_id, question_id, content, user_id, target_similarity, screen_width))

    return errs


# def connect_mysql():
#     cnx = mysql.connector.connect(user=mysql_config.user, password=mysql_config.password,
#                                   host=base_host, database=mysql_config.database)
#     return cnx


# # 连接Redis
# def connect_redis():
#     redis_pool = redis.ConnectionPool(
#         host=redis_config.host, port=redis_config.port, db=redis_config.db, password=redis_config.password)
#     r = redis.Redis(connection_pool=redis_pool)
#     return r


# # 断开连接
# def disconnect_redis(redis_conn):
#     redis_conn.connection_pool.disconnect()


# # 比较回答，获取相似度
# def answer_comp(answer_id, question_id, answer_pic):
#     print("answer_comp: " + str(answer_id))
#     url = pic_server_config.url + '/answer/comp'
#     data = {
#         'answerId': answer_id,
#         'questionId': question_id,
#         'pic1': answer_pic,
#     }
#     headers = {'Content-Type': 'application/json'}

#     response = requests.post(url, json=data, headers=headers)
#     res = response.json()
#     print(res)
#     if res["code"] == "200":
#         similarity = res["data"]["similarity"]
#         r = connect_redis()
#         # 将json对象转换为字符串并存储到redis中
#         key = 'pic_answer_'+str(answer_id)
#         value = {
#             'answerId': answer_id,
#             'similarity': similarity,
#             'base64': answer_pic
#         }
#         print("set redis key " + key + " :  "+str(similarity))
#         r.set(key, json.dumps(value))
#         disconnect_redis(r)
#         return similarity
#     print("请求比较相似度失败")
#     return 0
