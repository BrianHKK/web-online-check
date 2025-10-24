from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options

import time
import checkmodule
import exp_similarity
import checkJsmodule
import re

"""
（所有JS实验需使用HTML模板）
实验13.1 （九九乘法表）检查项
1. 使用模板html
2. 使用JS输出九九乘法表：注意排版，空格

"""


def get_check_num():
    return 5


def check(html, options=None):
    errs = []

    script_list = checkJsmodule.get_html_script_list(html)
    new_html_code = checkJsmodule.filterHtml(html, script_list)

    driver = checkmodule.initDriver(new_html_code)
    driver.set_window_size(1024, 768)

    # 等待页面渲染完成,检查页面标题
    errs.extend(checkmodule.checkTitle(driver, "九九乘法表"))

    # 检查页面文字，防止使用HTML
    if "1*1=1" in driver.page_source:
        print("未执行js，仍有数据")
        errs.append("需使用JS渲染数据，而非文本")

    # 执行学生的JS代码
    for script in script_list:
        driver.execute_script(script)

    # 检查页面内容
    equations = []
    for i in range(1, 10):
        for j in range(1, i + 1):
            equation = f"{j}*{i}={i * j}"
            # print(equation)
            equations.append(equation)

    # 防止重复
    if driver.execute_script("return document.body.innerText").count("9*9=81") > 1:
        errs.append("疑似重复")

    # 防止乱序
    if "2*1=2" in driver.page_source:
        errs.append("内容不匹配")

    contentArr = equations
    errs.extend(checkmodule.checkContentArr(driver, contentArr))

    driver.quit()
    return errs
