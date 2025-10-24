from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options

import time
import checkmodule

"""
实验4.2的检查项：桂林山水
1. 页面标题为“桂林山水风景图片”
2. 窗口第一行文字是红色居中的3号标题“桂林山水风景图片”
3. img样式为宽100px、高100px、边框0px，
4. ul样式为“去除列表项前的符号、内容居中显示”; 
5. li样式为“显示方式行内块显示（display:inline-block）、宽度120px、行高30px"。
6. 为图片加上链接，点击图片时可以浏览大图。
7. 每张图片下方文字正确。
"""


def get_check_num():
    return 14


def check(html, options=None):
    errs = []

    driver = checkmodule.initDriver(html)

    # 等待页面渲染完成,检查页面标题
    errs.extend(checkmodule.checkTitle(driver, "桂林山水风景图片"))
    time.sleep(0.2)
    # 检查页面文字
    contentArr = ["桂林山水1", "桂林山水2", "桂林山水3", "桂林山水4"]
    errs.extend(checkmodule.checkContentArr(driver, contentArr))

    # 检查红色居中的3号标题
    h3_checks = checkmodule.checkTagExists(driver, "h3")
    errs.extend(h3_checks)
    errs.extend(checkmodule.checkTextCenterByJs(driver, "桂林山水风景图片"))
    if len(h3_checks) == 0:
        errs.extend(checkmodule.checkTextColor(driver, "h3", "#ff0000"))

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

    # 为图片加上链接，点击图片时跳转到对应的网址，满足课本的关系表。
    errs.extend(checkmodule.findElementByXPath(
        driver, "//a[@href][.//img[@src]]", "图片外无超链接"))

    # img样式为宽100px、高100px、边框0px，
    errs.extend(checkmodule.checkAllImgSize(driver, "100px", "100px"))
    errs.extend(checkmodule.checkBorder(driver, "img", ['0px', '0', 'none']))

    # ul样式为“去除列表项前的符号、内容居中显示”;
    errs.extend(checkmodule.checkCSSWithCondition(
        driver, "ul", "list-style", ["none", "outside none none"], "ul列表项符号未去除"))

    checkAlignResult1 = checkmodule.checkCSSWithCondition(
        driver, "ul", "text-align", ["center"], "ul内容未居中")
    checkAlignResult2 = checkmodule.checkAttributeWithCondition(
        driver, "ul", "align", ["center"], "ul内容未居中")
    if len(checkAlignResult1) == 1 and len(checkAlignResult2) == 1:
        errs.extend(checkAlignResult1)

    # li样式为 显示方式行内显示（display: inline-block）、宽度120px、行高30px
    errs.extend(checkmodule.checkCSSWithCondition(
        driver, "li", "display", ["inline-block", "inline"], "未设置li行内块显示"))
    errs.extend(checkmodule.checkCSSWithCondition(
        driver, "li", "width", ["120px"], "li宽度不正确"))
    errs.extend(checkmodule.checkCSSWithCondition(
        driver, "li", "line-height", ["30px"], "li行高不正确"))

    # 点击图片放大
    try:
        # print("continue")
        a_img_list = driver.find_elements(By.XPATH, "//a[@href][.//img[@src]]")
        # print("xpath:" + str(len(a_img_list)))
        try:
            for a_img in a_img_list:
                img_dom = a_img.find_element(By.TAG_NAME, "img")
                a_link = a_img.get_attribute("href")
                img_link = img_dom.get_attribute("src")
                assert a_link == img_link
        except Exception as e:
            errs.append("链接未导向图片"+str(e))
    except Exception as e:
        errs.append("未匹配到加链接的图片"+str(e))

    driver.quit()
    return errs
