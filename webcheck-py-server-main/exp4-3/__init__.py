from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options

import time
import checkmodule

"""
实验4.3（浮动框架应用）检查项
1. 页面标题为“浮动框架应用”
2. 窗口第一行文字是居中的3号标题“浮动框架中打开新页面”
3. 两个浮动框架名称分别是“left”，“right”。
5. 两个超链接分别在左、右两个浮动框架中打开两个网页。两个超链接的target属性分别指向两个浮动框架left、 right。
"""


def get_check_num():
    return 6


def check(html, options=None):
    errs = []

    driver = checkmodule.initDriver(html)

    # 等待页面渲染完成,检查页面标题
    errs.extend(checkmodule.checkTitle(driver, "浮动框架应用"))
    time.sleep(0.2)
    # 检查页面文字
    contentArr = ["浮动框架中打开新页面"]
    errs.extend(checkmodule.checkContentArr(driver, contentArr))

    # 窗口第一行文字是居中的3号标题“浮动框架中打开新页面”
    h3_checks = checkmodule.checkTagExists(driver, "h3")
    errs.extend(h3_checks)
    errs.extend(checkmodule.checkTextCenterByJs(driver, "浮动框架中打开新页面"))

    # 两个浮动框架名称分别是“left”，“right”。
    try:
        iframe_elements = driver.find_elements(By.TAG_NAME, "iframe")
        name_arr = ["left", "right"]
        assert len(iframe_elements) > 0
        # for i in range(len(iframe_elements)):
        #     iframe_element = iframe_elements[i]
        errs.extend(checkmodule.checkAttributeWithElement(
            driver, iframe_elements, "name", name_arr, "iframe名称属性不正确"))
    except Exception as e:
        errs.append("找不到浮动框架iframe")

    # 两个超链接的target属性分别指向两个浮动框架left、 right。
    errs.extend(checkmodule.checkAttributeWithCondition(
        driver, "a", "target", ["left", "right"], "超链接的target属性不正确"))

    driver.quit()
    return errs
