from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options

import time
import checkmodule
import re

"""
实验11.2 （应聘页面）检查项
1. 文字正确，部分文本加粗。
2. 表单内容：
    - 工作地点为单选下拉列表
    - 月薪要求为单行文本输入框
    - 要求住房为复选框
    - 应聘行业为多选下拉列表，名称name为industry，边框为3px黑色实线
    - 提交按钮，类型为submit
    - 重置按钮，类型为reset
"""


def get_check_num():
    return 12


def check(html, options=None):
    errs = []

    driver = checkmodule.initDriver(html)
    driver.set_window_size(1024, 768)
    # 等待页面渲染完成,检查页面标题
    # errs.extend(checkmodule.checkTitle(driver, "Head Line"))
    time.sleep(0.2)

    # 检查页面文字
    contentArr = ["希望工作地点：", "北京", "月薪要求：", "要求提供过渡住房", "请选择应聘行业：", "计算机软件", "计算机硬件", "计算机服务", "通信/电信/网络设备",
                  "互联网/电子商务", "网络游戏", "电子技术/半导体/集成电路", "仪器仪表/工业自动化"]
    errs.extend(checkmodule.checkContentArr(driver, contentArr))

    # 部分文本加粗。
    errs.extend(checkmodule.checkFontWeightByContent(
        driver, "希望工作地点", 401, "工作地点：非加粗"))
    errs.extend(checkmodule.checkFontWeightByContent(
        driver, "月薪要求", 401, "月薪要求：非加粗"))
    errs.extend(checkmodule.checkFontWeightByContent(
        driver, "请选择应聘行业", 401, "应聘行业：非加粗"))

    errs.extend(checkmodule.checkTagExists(driver, "select"))
    errs.extend(checkmodule.checkTagExists(driver, "input"))
    errs.extend(checkmodule.findElementByXPath(
        driver, "//input[@type='checkbox']", "找不到（住房要求）复选框"))

    errs.extend(checkmodule.findElementByXPath(
        driver, "//*[@type='submit']", "无“submit”按钮"))
    errs.extend(checkmodule.findElementByXPath(
        driver, "//*[@type='reset']", "无”reset“按钮"))

    try:
        dom = driver.find_element(By.XPATH, "//select[@multiple]")
        errs.extend(checkmodule.checkCSSWithConditionWithCompatibility(driver, "select", "border-bottom-style", ["solid", "", "None"],
                                                                       "多选边框非实线"))
        errs.extend(
            checkmodule.checkCSSWithConditionWithCompatibility(driver, "select", "border-bottom-width", ["3px"],
                                                               "多选边框非3px"))
        errs.extend(checkmodule.checkColorByCSS(driver, "select",
                    "border-bottom-color", "#000000", "多选边框非黑色"))

    except Exception as e:
        errs.append("不存在多选的下拉列表")

    try:
        dom = driver.find_element(By.XPATH, "//select/option")
    except Exception as e:
        errs.append("下拉列表内无选项")

    driver.quit()
    return errs
