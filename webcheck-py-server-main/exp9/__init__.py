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
（pdf：166页）
1. 标题“欢度春节”，文本正确，图片链接正确。
2. 参考教材10.1，使用三行二列模式的div结构。
3. 参考教材10.2，使用无序列表+超链接来设计导航菜单。
4. 去除菜单列表项前的符号，并通过设置列表项浮动使其水平排列。
5. 相似度需大于0.9。

"""


def get_check_num():
    return 5


# 要求传入options，获取问题的id
def check(html, options):
    answer_id = options["answer_id"]
    question_id = options["question_id"]
    content = options["content"]
    user_id = options["user_id"]
    target_similarity = options.get("target_similarity") or 0.9

    print("Answer ID: {}".format(answer_id))
    print("Question ID: {}".format(question_id))
    print("Content: {}".format(content))
    print("User ID: {}".format(user_id))
    print("Target Similarity: {}".format(target_similarity))

    errs = []

    #
    driver = checkmodule.initDriver(html)
    driver.set_window_size(1024, 768)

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
        errs.append("未使用无序列表+超链接")

    # 4. 检查列表项符号
    # ul样式为“去除列表项前的符号”;
    errs.extend(checkmodule.checkCSSWithCondition(
        driver, "ul", "list-style", ["none", "outside none none"], "ul列表项符号未去除"))

    if "float" not in driver.page_source:
        errs.append("未设置浮动属性")

    errs.extend(exp_similarity.get_similarity_and_score(
        answer_id, question_id, content, user_id, target_similarity))

    return errs
