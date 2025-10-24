from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options

import time
import checkmodule

"""
实验1.1的检查项
1.标题为“求知家园”，
2.窗口文字为“欢迎来到我们的求知家园！”
3.文字颜色为blue
4.背景颜色为#99FFFF
5.水平分隔线&粗细为5颜色为#FF3333.
"""


def check(html, options=None):
    errs = []

    # 初始化浏览器驱动
    driver = checkmodule.initDriver(html)
    # 等待页面渲染完成,检查页面标题
    errs.extend(checkmodule.checkTitle(driver, "求知家园"))
    time.sleep(0.2)
    # 检查窗口文字
    errs.extend(checkmodule.checkContent(driver, "欢迎来到我们的求知家园！"))
    # 检查文本颜色
    errs.extend(checkmodule.checkTextColor(driver, "body *", "#0000ff"))
    # 检查背景颜色
    errs.extend(checkmodule.checkBackgroundColor(driver, "body", "#99ffff"))
    # 检查水平分隔线
    errs.extend(checkmodule.checkOneHrTag(driver, "#ff3333", '5'))

    driver.quit()
    return errs


def get_check_num():
    return 5
