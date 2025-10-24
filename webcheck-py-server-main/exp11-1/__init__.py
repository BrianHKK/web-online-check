from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options

import time
import checkmodule

"""
实验11.1 （登录页面）检查项
1. 使用表单<form>、定义域<fieldset>及域标题<legend>,标题内容为”登录页面“
2. 文字正确，中文冒号，需对齐。
3. 各输入表单要求：
- 用户名：名称name需为"username"，单行文本输入框
- 密码：名称为"password"，密码输入框
- 类型：名称为"usertype",单选按钮
- 记住密码：名称为"remember",复选框
- 自动登录：名称为"autologin",复选框
- 提交按钮：点击后能执行submit操作
- 重置按钮：点击后能重置全部表单

"""


def get_check_num():
    return 10


def check(html, options=None):
    errs = []

    driver = checkmodule.initDriver(html)
    driver.set_window_size(1024, 768)
    # 等待页面渲染完成,检查页面标题
    # errs.extend(checkmodule.checkTitle(driver, "Head Line"))
    time.sleep(0.2)

    # 检查页面文字
    contentArr = ["登录页面", "用", "户", "名", "密", "码", "类",
                  "型", "管理员", "普通用户", "记住密码", "自动登录"]
    errs.extend(checkmodule.checkContentArr(driver, contentArr))

    # 图片：http://www.yywebsite.cn/webcheck/img/exp8-2.jpg
    # errs.extend(checkmodule.checkAttributeWithCondition(driver,"img","src",["http://www.yywebsite.cn/webcheck/img/exp8_2.jpg"],"图片链接不正确"))

    # 1. 使用表单 < form >、定义域 < fieldset > 及域标题 < legend >, 标题内容为”登录页面“
    errs.extend(checkmodule.checkTagExists(driver, "form"))
    errs.extend(checkmodule.checkTagExists(driver, "fieldset"))
    errs.extend(checkmodule.checkTagExists(driver, "legend"))

    # - 用户名：名称name需为
    # "username"，单行文本输入框
    # try:
    #     dom = driver.find_element(By.NAME, "username")
    #
    #     if dom.get_attribute("type") not in ["", "None", "text"]:
    #         errs.append("用户名非单行文本输入框")
    # except Exception as e:
    #     errs.append("找不到name:username")

    # - 密码：名称为
    # "password"，密码输入框
    # try:
    #     dom = driver.find_element(By.NAME, "password")
    #     if dom.get_attribute("type") not in ["password"]:
    #         errs.append("密码非密码输入框")
    # except Exception as e:
    #     errs.append("找不到name:password")
    #
    # # - 类型：名称为
    # # "usertype", 单选按钮
    # try:
    #     dom = driver.find_element(By.NAME, "usertype")
    #     if dom.get_attribute("type") not in ["radio"]:
    #         errs.append("类型非单选框")
    # except Exception as e:
    #     errs.append("找不到name:usertype")

    # - 记住密码：名称为
    # "remember", 复选框
    errs.extend(checkmodule.findElementByXPath(
        driver, "//*[@type='password']", "缺失type:password密码框"))
    errs.extend(checkmodule.findElementByXPath(
        driver, "//*[@type='radio']", '缺失type:radio单选框'))
    errs.extend(checkmodule.findElementByXPath(
        driver, "//*[@type='checkbox']", "缺失type:checkbox复选框"))
    errs.extend(checkmodule.findElementByXPath(
        driver, "//*[@type='submit']", "缺失type:submit按钮"))
    errs.extend(checkmodule.findElementByXPath(
        driver, "//*[@type='reset']", "缺失type:reset按钮"))

    # - 自动登录：名称为
    # "autologin", 复选框
    # try:
    #     dom = driver.find_element(By.NAME, "autologin")
    #     if dom.get_attribute("type") not in ["checkbox"]:
    #         errs.append("自动登录非复选框")
    # except Exception as e:
    #     errs.append("找不到name:autologin")

    # - 提交按钮：点击后能执行submit操作
    # - 重置按钮：点击后能重置全部表单
    # er1 = checkmodule.findElementByXPath(driver,"//input[@type='submit']","无“submit”按钮")
    # er2 = checkmodule.findElementByXPath(driver, "//button[@type='submit']", "无“”按钮")
    # if len(er1) > 0 and len(er2) > 0:
    #     errs.append("无“submit”按钮")
    #
    # if len(er1) > 0 and len(er2) > 0:
    #     errs.append("无“reset”按钮")

    # 文字正确，中文冒号，需对齐。
    # 获取三个中文冒号的位置

    # 获取包含冒号的元素（限定body）
    elements = driver.find_elements(
        By.XPATH, '//body//*[contains(text(), "：")]')

    # 获取元素位置信息
    locations = [element.location['x'] for element in elements]

    if len(locations) == 0:
        errs.append("没有中文冒号")
    else:
        # 判断x轴坐标是否相似
        tolerance = 5  # 可接受的x轴坐标误差
        print(f"locations:{locations}")
        if max(locations) - min(locations) <= tolerance:
            print('冒号对齐')
        else:
            print('冒号未对齐:' + str(max(locations)) + " - " + str(min(locations)))
            errs.append("冒号未对齐")

    driver.quit()
    return errs
