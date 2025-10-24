from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options

import time
import checkmodule

"""
实验7.2（匾牌设计）检查项
1. 页面标题为“匾牌设计”
2. 页面结构：单个图层（div）嵌入单个p
3. #p样式：斜体、特粗（比加粗还粗）、70px、1.5行高、隶书，颜色#efedee，wpm自设
3. #div样式：宽800px；高100px；边框20px；线型outset、颜色#ff0000；内边距20px，外边距100px
4. body样式：设置所有文本内容居中
"""


def get_check_num():
    return 18


def check(html, options=None):
    errs = []

    driver = checkmodule.initDriver(html)

    # 等待页面渲染完成,检查页面标题
    errs.extend(checkmodule.checkTitle(driver, "匾牌设计"))
    time.sleep(0.2)

    # 检查页面文字
    contentArr = ["海纳百川", "有容乃大"]
    errs.extend(checkmodule.checkContentArr(driver, contentArr))

    # 检查页面结构
    try:
        structure_checks = checkmodule.findElementByXPath(
            driver, "//div/p", "图层关系错误")
        errs.extend(structure_checks)

    except Exception as e:
        print("err: ", e)
        errs.append("无//div/p标签。")
    try:
        # p样式：斜体、特粗（比加粗还粗）、70px、1.5行高、隶书，颜色#efedee，wpm自设
        errs.extend(checkmodule.checkCSSWithConditionWithCompatibility(
            driver, "p", "font-style", ["italic"], "p非斜体"))
        errs.extend(checkmodule.checkFontWeightWithCompatibility(
            driver, "p", True, 700, "p非特粗"))
        errs.extend(checkmodule.checkCSSWithConditionWithCompatibility(
            driver, "p", "font-size", ["70px"], "p非70px"))
        errs.extend(checkmodule.checkCSSWithConditionWithCompatibility(
            driver, "p", "line-height", ["105px", "1.5"], "p非1.5行高"))
        errs.extend(checkmodule.checkCSSWithConditionWithCompatibility(
            driver, "p", "font-family", ["隶书"], "p非隶书"))
        # errs.extend(checkmodule.checkCSSWithConditionWithCompatibility(driver, "p", "background-color", ["隶书"], "p非隶书"))
        errs.extend(checkmodule.checkBackgroundColor(driver, "p", "#efedee"))
    except Exception as e:
        print("err:", e)
        errs.append("不存在p标签")

    # wpm
    try:
        pDom = driver.find_element(By.CSS_SELECTOR, "p")
        mtop = pDom.value_of_css_property("margin-top")
        mtop = mtop.replace("px", "")
        print("p margin-top:" + mtop)
        print(float(mtop))
        if float(mtop) >= 70:
            errs.append("p标签margin未改动，溢出")
    except Exception as e:
        print(e)
        errs.append("p标签margin-top获取失败")

    # 检查div 宽800px；高100px；边框20px；线型outset、颜色#ff0000；内边距20px，外边距100px
    errs.extend(checkmodule.checkCSSWithConditionWithCompatibility(
        driver, "div", "width", ["800px"], "div宽度不匹配"))
    errs.extend(checkmodule.checkCSSWithConditionWithCompatibility(
        driver, "div", "height", ["100px"], "div高度不匹配"))

    errs.extend(checkmodule.checkCSSWithConditionWithCompatibility(
        driver, "div", "border-left-width", ["20px"], "边框宽度不匹配"))
    errs.extend(checkmodule.checkCSSWithConditionWithCompatibility(
        driver, "div", "border-left-style", ["outset"], "边框线型不匹配"))
    errs.extend(checkmodule.checkCSSWithConditionWithCompatibility(
        driver, "div", "border-left-color", ["rhb(255, 0, 0)", "rgba(255, 0, 0, 1)", "#ff0000", "red"], "边框颜色不匹配"))

    errs.extend(checkmodule.checkCSSWithConditionWithCompatibility(
        driver, "div", "padding-left", ["20px"], "div内边距非20px"))
    errs.extend(checkmodule.checkCSSWithConditionWithCompatibility(
        driver, "div", "margin-top", ["100px"], "div外边距非100px"))

    errs.extend(checkmodule.checkCSSWithConditionWithCompatibility(
        driver, "body", "text-align", ["center"], "body文本不居中"))

    driver.quit()
    return errs
