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
实验9.2 （DIV+CSS）检查项
1. 标题“DIV+CSS布局”，文本正确。
2. 相似度需大于0.9。
3. 使用多行多列模式的div结构。

- div层级关系如下(使用class标识div)：
```
.logo
.nav
.content
    .content-left
    .content-center
        .content-center-left
        .content-center-right
    .content-right
.footer
```
"""


def get_check_num():
    return 4


# 要求传入options，获取问题的id
def check(html, options):
    answer_id = options["answer_id"]
    question_id = options["question_id"]
    content = options["content"]
    user_id = options["user_id"]
    target_similarity = options.get("target_similarity") or 0.9
    screen_width = options.get("screen_width") or 800

    print("Answer ID: {}".format(answer_id))
    print("Question ID: {}".format(question_id))
    print("Content: {}".format(content))
    print("User ID: {}".format(user_id))
    print("Target Similarity: {}".format(target_similarity))
    print("screen_width: {}".format(screen_width))

    errs = []

    #
    driver = checkmodule.initDriver(html)
    driver.set_window_size(800, 700)

    # 等待页面渲染完成
    errs.extend(checkmodule.checkTitle(driver, "DIV+CSS布局"))
    time.sleep(0.2)

    # 1. 检查页面文字
    contentArr = ["logo", "nav", "Content-left", "Content-center-left", "Content-center-right",
                  "Content-right", "Footer"]
    errs.extend(checkmodule.checkContentArr(driver, contentArr))

    # class_check = driver.find_elements(By.CLASS_NAME, "content-center-left")
    # if len(class_check) == 0:
    #     errs.append("未使用正确的class标识")

    # 2. 校验div层级关系
    body_children = driver.find_elements(By.XPATH, '//body/div')
    print(len(body_children))
    if len(body_children) == 4:
        print("外层的4个div校验通过！")
        content_children = body_children[2].find_elements(By.XPATH, '*')
        if len(content_children) == 3:
            print("content层有3个直接子元素，校验通过！")
            center_children = content_children[1].find_elements(By.XPATH, '*')
            if len(center_children) == 2:
                print("content_center层有2个直接子元素，校验通过！")
            else:
                print("content-center层没有2个直接子元素，校验失败。")
                errs.append("结构：content-center层内部有误。")
        else:
            print("content层没有3个直接子元素，校验失败。")
            errs.append("结构：content层内部有误。")
    else:
        print("外层的三个div校验失败。")
        errs.append("结构：外层的div结构错误")

    # 相似度校验
    errs.extend(exp_similarity.get_similarity_and_score(
        answer_id, question_id, content, user_id, target_similarity, screen_width))

    return errs
