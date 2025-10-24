from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options

import time
import checkmodule
"""

实验3.1的检查项
1.页面标题为“windows不同版本”
2.列表1-8，列表项的编序和内容准确，包括字母大小写
3.列表项3、4的子项采用黑圆点编序，内容准确，包括字母大小写
"""


def get_check_num():
    return 7


def check(html, options=None):
    errs = []
    # 初始化浏览器驱动
    driver = checkmodule.initDriver(html)
    # 等待页面渲染完成,检查页面标题
    errs.extend(checkmodule.checkTitle(driver, "windows不同版本"))
    time.sleep(0.2)
    answer_content = "windows 95 windows 98 windows NT windows NT Workstation windows NT Server windows 2000 windows 2000 Professional windows 2000 Server windows 2000 Advance Server windows xp windows vista windows 7 windows 8"
    errs.extend(checkmodule.checkContent(driver, answer_content))

    errs.extend(checkmodule.checkTagExists(driver, "ol"))
    errs.extend(checkmodule.checkTagExists(driver, "li"))
    errs.extend(checkmodule.checkTagExists(driver, "ul"))

    # 获取元素

    # 判断列表项是否为黑圆点
    try:
        elements = driver.find_elements(By.TAG_NAME, "ul")
        for element in elements:
            assert element.get_attribute('list-style-type') == 'disc' or element.get_attribute(
                'type') == 'disc' or "disc" == element.value_of_css_property("list-style-type") or "disc" == element.value_of_css_property("list-style")
    except Exception as e:
        errs.append("无序列表项非黑圆点")

    driver.quit()
    return errs
