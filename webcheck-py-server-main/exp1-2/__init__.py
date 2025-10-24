from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options

import time
import checkmodule
"""
实验1.2的检查项
1.标题为“Google搜索”
2.窗口首行文字为“欢迎使用Google搜索！”
3.文字下方为图片“http://172.31.233.204/resource/img/exp1_1.jpg”
4.背景颜色为#FFFF33；
5.水平分隔线粗细为5、颜色为#0033FF
"""


def check(html, options=None):
    errs = []

    driver = checkmodule.initDriver(html)

    # 等待页面渲染完成,检查页面标题
    errs.extend(checkmodule.checkTitle(driver, "Google搜索"))
    time.sleep(0.2)
    # 检查页面文字
    errs.extend(checkmodule.checkContent(driver, "欢迎使用Google搜索！"))
    # 检查图片链接
    errs.extend(checkmodule.checkImgSrc(
        driver, "http://172.31.233.204/resource/img/exp1_1.jpg"))
    # 检查背景颜色
    errs.extend(checkmodule.checkBackgroundColor(driver, "body", "#ffff33"))
    # 检查水平分隔线
    errs.extend(checkmodule.checkOneHrTag(driver, "#0033ff", "5"))

    driver.quit()
    return errs


def get_check_num():
    return 5
