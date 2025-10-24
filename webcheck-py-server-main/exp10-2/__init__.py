from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options

import time
import checkmodule
import exp_similarity

"""
实验10.2 （计算器）检查项
1. 文本、图片正确
2. 设置下方表格id为body-table,左上边框颜色为gray、右下边框颜色为black
3. 通过CSS的border-spacing或cellspacing标签属性来设置表格的边框间距。
4. 设置所有单元格内文本居中，黑色实线边框
5. 相似度评分（宽高：475px*525px）（背景色：#E6E682）

"""


def get_check_num():
    return 10

# 要求传入options，获取问题的id


def check(html, options):
    answer_id = options["answer_id"]
    question_id = options["question_id"]
    content = options["content"]
    user_id = options["user_id"]
    target_similarity = options.get("target_similarity") or 0.9
    screen_width = options.get("screen_width") or 477

    print("Answer ID: {}".format(answer_id))
    print("Question ID: {}".format(question_id))
    print("Content: {}".format(content))
    print("User ID: {}".format(user_id))
    print("Target Similarity: {}".format(target_similarity))
    print("screen_width: {}".format(screen_width))

    errs = []

    driver = checkmodule.initDriver(html)
    driver.set_window_size(800, 700)

    # 1. 校验图片：http://172.31.233.204/resource/img/exp9_2.jpg
    errs.extend(checkmodule.checkImgSrc(
        driver, "http://172.31.233.204/resource/img/exp10_1.jpg"))

    # 1. 检查页面文字
    contentArr = ["1", "2", "3", "+", "-",
                  "*", "/", "CE", "="]
    errs.extend(checkmodule.checkContentArr(driver, contentArr))

    #  2. 设置下方表格id名为body-table,左上边框颜色为gray、右下边框颜色为black
    try:
        table_dom = driver.find_element(By.ID, "body-table")
        print(
            f" borer-top: {table_dom.value_of_css_property('border-top-color')}")
        print(
            f" borer-bottom: {table_dom.value_of_css_property('border-bottom-color')}")

        if table_dom.value_of_css_property('border-top-color') != 'rgba(128, 128, 128, 1)':
            errs.append("表格上边框颜色错误")

        if table_dom.value_of_css_property('border-left-color') != 'rgba(128, 128, 128, 1)':
            errs.append("表格左边框颜色错误")

        if table_dom.value_of_css_property('border-bottom-color') != 'rgba(0, 0, 0, 1)':
            errs.append("表格下边框颜色错误")

        if table_dom.value_of_css_property('border-right-color') != 'rgba(0, 0, 0, 1)':
            errs.append("表格右边框颜色错误")

        # errs.extend(checkmodule.checkAttributeWithCondition(
        #     driver, "#body-table", "border-top-color", ["gray", "rgba(128, 128, 128, 255)"]))
        # errs.extend(checkmodule.checkAttributeWithCondition(
        #     driver, "#body-table", "border-left-color", ["gray", "rgba(128, 128, 128, 255)"]))
        # errs.extend(checkmodule.checkAttributeWithCondition(
        #     driver, "#body-table", "border-bottom-color", ["black", "rgba(0, 0, 0, 255)"]))
        # errs.extend(checkmodule.checkAttributeWithCondition(
        #     driver, "#body-table", "border-right-color", ["black", "rgba(0, 0, 0, 255)"]))

        print(
            f" border-spacing: {table_dom.value_of_css_property('border-spacing')}")

        print(
            f" -webkit-border-horizontal-spacing: {table_dom.value_of_css_property('-webkit-border-horizontal-spacing')}")

        try:
            spacing = table_dom.value_of_css_property(
                '-webkit-border-horizontal-spacing')
            numeric_value = 0
            if spacing.endswith("px"):
                numeric_value = int(spacing[:-2])
            elif spacing.endswith("%"):
                numeric_value = int(spacing[:-1])
            if numeric_value == 0:
                errs.append("单元格边框间距未设置")
        except Exception as e:
            print("err:", e)
            # errs.append("校验异常")

        # errs1 = (checkmodule.checkAttributeWithCondition(
        #     driver, "#body-table", "border-spacing", ["36", "36px"]))

        # errs2 = (checkmodule.checkAttributeWithCondition(
        #     driver, "#body-table", "-webkit-border-horizontal-spacing", ["36", "36px"]))

        # if len(errs1) == 0 or len(errs2) == 0:
        #     pass
        # else:
        #     errs.extend(errs1)

    except Exception as e:
        print("查不到元素")
        errs.append("找不到id为body-table元素")

    # 3.通过CSS的border-spacing或cellspacing标签属性来设置表格的边框间距。
    content = driver.page_source
    if "border-spacing" not in content and "cellspacing" not in content:
        errs.append("未正确设置表格边框间距")

    # 设置所有单元格内文本居中，黑色实线边框
    errs.extend(checkmodule.checkTextCenterByJs(driver, "CE"))
    # errs.extend(checkmodule.checkAttributeWithCondition(
    #     driver, "td", "text-align", ["center"]))

    errs.extend(checkmodule.checkCSSWithConditionWithCompatibility(
        driver, "td", "border-color", ["black", "rgba(0, 0, 0, 1)", "rgb(0, 0, 0)"], "单元格颜色非黑色"))
    # 相似度校验
    errs.extend(exp_similarity.get_similarity_and_score(
        answer_id, question_id, content, user_id, target_similarity, screen_width))

    return errs
