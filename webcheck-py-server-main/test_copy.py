import math
import threading
import time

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

cnx = connect_mysql()


test_content = """
<!DOCTYPE html>
<html lang="en">

<head>
    <meta charset="UTF-8">
    <meta http-equiv="X-UA-Compatible" content="IE=edge">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>随机产生20个4位整数</title>
</head>

<body>
    <div>
        <textarea name="num-area" id="num-area" cols="50" rows="10"></textarea>
    </div>
    <div>
        <button id="random-btn" onclick="handleGenerate()">随机产生20个整数</button>
        <button id="divide-btn" onclick="handleSearch()">找出能被5整除的整数</button>
        <button id="reset-btn" onclick="handleReset()">重置</button>
    </div>

    <script>
        // write your code here
        var isGenerated = false;
        var nums = Array(20);

        function $(id) {
            return document.getElementById(id);
        }

        function handleGenerate() {
            $("num-area").value = "随机产生20个4位整数，分别如下：\n";
            var n = 1000;
            var m = 9999;
            for (var i = 0; i < 20; ++i) {
                nums[i] = Math.round(Math.random() * (n - m) + m);
            }
            $("num-area").value += nums.join(',');
            $("num-area").value += '\n';

            nums.sort();
            $("num-area").value += "从小到大排序后结果为：\n";
            $("num-area").value += nums.join(',');
            $("num-area").value += '\n';
            isGenerated = true;
        }
        function handleSearch() {
            if (isGenerated) {
                $("num-area").value += "能被5整除的整数有：\n";
                var tmp = new Array();
                nums.forEach(element => {
                    if (element % 5 == 0) {
                        tmp.push(element);
                    }
                });
                $("num-area").value += tmp.join(',');
                $("num-area").value += '\n';
            }
        }
        function handleReset() {
            $("num-area").value = "";
            isGenerated = false;
        }
        // 不可删, 用于自动化测试
        window.handleGenerate = handleGenerate;
        window.handleSearch = handleSearch;
        window.handleReset = handleReset;
    </script>
</body>

</html>

"""

# 从数据库中读取题目信息


def calculate_similarity(content1, content2):
    matcher = difflib.SequenceMatcher(None, content1, content2)
    return matcher.ratio()


def check_similarity_of_past_answers(question_id, user_id, answer_id, current_content, cnx):
    # 创建新的 cursor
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
        print(
            f"检查{past_user_id}的答案{past_answer_id}与当前答案{answer_id}的相似度为{similarity_ratio}")

        # 设置相似度的阈值，比如0.95，表示相似度大于95%则提示雷同
        if similarity_ratio > 0.90:
            # 记录最高相似度和对应的 user_id
            if similarity_ratio > highest_similarity:
                highest_similarity = similarity_ratio
                highest_similarity_user_id = past_user_id
                highest_similarity_answer_id = past_answer_id

            print(
                f"学生 {user_id} 的回答{answer_id}与过去{past_user_id} 的答案{past_answer_id} 相似度超过90%！")

    # 打印最高相似度信息
    if highest_similarity_user_id:
        print(
            f"最高相似度的学生是 {highest_similarity_user_id}，相似度为 {highest_similarity}")
        # 插入或更新到 copy_check 表
        insert_or_update_copy_check(
            cursor, question_id, user_id, highest_similarity_user_id, answer_id, highest_similarity_answer_id, highest_similarity)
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


# 测试相似度计算
check_similarity_of_past_answers(40, "test", 4916, test_content, cnx)
