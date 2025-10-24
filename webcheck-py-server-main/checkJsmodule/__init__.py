# -*- coding: utf-8 -*-
import cv2
import numpy as np
from PIL import Image
import requests
from io import BytesIO
import matplotlib
import base64
import matplotlib.pyplot as plt
import argparse
import redis  # 导入redis模块，通过python操作redis 也可以直接在redis主机的服务端操作缓存数据库
import mysql.connector
import re
from config import base_url, pic_server_config
from utils.connection import connect_mysql

import matplotlib
matplotlib.use('Agg')  # 使用Agg后端，而不是TkAgg


# 获取html文本内的所有script脚本
def get_html_script_list(html_code):
    regex = r"<script\b[^>]*>(.*?)</script>"
    script_list = re.findall(regex, html_code, re.DOTALL)
    # print(script_list)
    return script_list


# 删除html文本内所有的替换文本
def filterHtml(html_code, replace_list):
    new_html_code = html_code
    for script in replace_list:
        new_html_code = new_html_code.replace(script, "")
    return new_html_code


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
        return None


# 获取问题的对应的图片
def get_question_pic(question_id, default_cache=False):
    q_html = get_question_html(question_id)
    url = pic_server_config.url + '/html/shot'
    data = {
        'questionId': question_id,
        'html': q_html,
        'cache': default_cache
    }
    headers = {'Content-Type': 'application/json'}

    response = requests.post(url, json=data, headers=headers)
    res = response.json()
    question_pic = res["result"]["base64"]
    return question_pic


def get_answer_pic(answer_id, content, default_cache=True, question_id=None):
    # 截图 + 比较
    url = pic_server_config.url + '/html/shot'
    data = {
        'answerId': answer_id,
        'html': content,
        'cache': default_cache
    }
    if question_id is not None:
        data["questionId"] = question_id

    headers = {'Content-Type': 'application/json'}

    response = requests.post(url, json=data, headers=headers)
    res = response.json()
    print("shot: " + str(answer_id))
    answer_pic = res["result"]["base64"]
    return answer_pic

# 获取当前实验的最高分数


def initScore(question_id):
    # cnx = mysql.connector.connect(user='web_user', password='web123',
    #                               host='118.31.165.150', database='web')
    cnx = connect_mysql()

    cursor = cnx.cursor()
    query = ("SELECT IFNULL(MIN(answers.score), 100) FROM answers WHERE question_id = %(question_id)s AND score > 0;")

    data = {'question_id': question_id}  # 查询的问题ID为1
    cursor.execute(query, data)
    result = cursor.fetchall()  # 获取所有记录，实际上就一条
    print("result")
    print(result)
    cursor.close()
    cnx.close()

    return result[0][0]
