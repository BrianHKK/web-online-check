from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options

import time
import checkmodule

"""
实验4.1的检查项：apple网站
1. 页面标题为“apple网站”
2. 窗口第一行文字是居中的2号标题“apple网站”
3. 上方与下方的水平分隔线粗细均为3px，颜色为#5BFF24
4. 为图片加上链接，点击图片时跳转到对应的网址，满足课本的关系表。
"""


def get_check_num():
    return 7


def check(html, options=None):
    errs = []

    driver = checkmodule.initDriver(html)

    # 等待页面渲染完成,检查页面标题
    errs.extend(checkmodule.checkTitle(driver, "apple网站"))
    time.sleep(0.2)
    # 检查页面文字
    contentArr = ["apple网站"]
    errs.extend(checkmodule.checkContentArr(driver, contentArr))

    # 检查居中的2号标题
    errs.extend(checkmodule.checkTagExists(driver, "h2"))
    errs.extend(checkmodule.checkTextCenterByJs(driver, "apple网站"))

    # 检查水平分隔线
    # 3.上方与下方的水平分隔线粗细均为3px，颜色为#5BFF24
    try:
        hr_elements = driver.find_elements(By.TAG_NAME, "hr")
        for i in range(len(hr_elements)):
            hr_element = hr_elements[i]
            errs.extend(checkmodule.checkHrTagByHr(
                driver, hr_element, "#5BFF24", "3"))
    except Exception as e:
        errs.append("找不到对应的<hr>水平分割线")

    # 检查图片链接是否更新
    errs.extend(checkmodule.checkImgSrc(
        driver, "http://172.31.233.204/resource/img/exp4_1.jpg"))

    # 为图片加上链接，点击图片时跳转到对应的网址，满足课本的关系表。
    errs.extend(checkmodule.findElementByXPath(
        driver, "//a[@href][.//img[@src]]", "图片外无超链接"))

    driver.quit()
    return errs
