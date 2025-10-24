from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options

import time
import checkmodule

"""
实验5.2（图像画廊）检查项
1. 页面标题为“图像画廊”。
2. 窗口第一行文字是居中的2号标题“图像画廊”。
3. 上下的水平分隔线颜色均为#00FF31，粗细为5。
4. 采用无序列表加载5幅图像，并利用marquee实现5幅图像从右向左，左右来回滚动显示。
"""


def get_check_num():
    return 10


def check(html, options=None):
    errs = []

    driver = checkmodule.initDriver(html)

    # 等待页面渲染完成,检查页面标题
    errs.extend(checkmodule.checkTitle(driver, "图像画廊"))
    time.sleep(0.2)
    # 检查页面文字
    contentArr = ["图像画廊"]
    errs.extend(checkmodule.checkContentArr(driver, contentArr))

    # 窗口第一行文字是居中的2号标题“图像画廊”。
    h2_checks = checkmodule.checkTagExists(driver, "h2")
    errs.extend(h2_checks)
    errs.extend(checkmodule.checkTextCenterByJs(driver, "图像画廊"))

    # 检查水平分隔线
    # 上下的水平分隔线颜色均为#00FF31，粗细为5。
    try:
        hr_elements = driver.find_elements(By.TAG_NAME, "hr")
        for hr_element in hr_elements:
            errs.extend(checkmodule.checkHrTagByHr(
                driver, hr_element, "#00FF31", "5"))
    except Exception as e:
        errs.append("找不到水平分隔线hr")

    # 采用无序列表加载5幅图像，并利用marquee实现5幅图像从右向左，左右来回滚动显示。
    errs.extend(checkmodule.findElementByXPath(
        driver, "//ul[.//img[@src]]", "未使用无序列表加载图像"))

    # 检测marquee标签
    errs.extend(checkmodule.checkTagExists(driver, "marquee"))
    # direction="left"
    errs.extend(checkmodule.checkAttributeWithCondition(
        driver, "marquee", "direction", ["left", "", None], "marquee没有从右向左"))

    # behavior="alternate"
    errs.extend(checkmodule.checkAttributeWithCondition(
        driver, "marquee", "behavior", ["alternate"], "marquee没有来回滚动"))

    driver.quit()
    return errs
