from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options

import time
import checkmodule

"""
实验8.1 （木兰花令）检查项
- `div`：文本居中对齐
- `#wrap`：宽900px、边界0 auto、边框红色2px实线、上边界5px。
- `#pic`：宽420px，高300px，背图不重复居中、左浮、背景色#77A
- `#text`：宽420px、高500px、背图右浮、背景色#77A、填充10px、bold
- `#title`：华文彩云、32px
- `#author`：12px、黑体、右对齐、下边界24px
- `p`：隶书、24px、边界2px、字符间距0.5em、行高1.5em、居中
"""


def get_check_num():
    return 30


def check(html, options=None):
    errs = []

    driver = checkmodule.initDriver(html)
    driver.set_window_size(1024, 768)
    # 等待页面渲染完成,检查页面标题
    # errs.extend(checkmodule.checkTitle(driver, "木兰花令"))
    time.sleep(0.2)

    # - `div`：文本居中对齐
    errs.extend(checkmodule.checkCSSWithConditionWithCompatibility(
        driver, "div", "text-align", ["center"], "div文本不居中"))

    # - `#wrap`：宽900px、外边距0 auto、边框红色2px实线、上边距5px。
    errs.extend(checkmodule.checkCSSWithConditionWithCompatibility(
        driver, "#wrap", "width", ["900px"], "wrap宽度非900px"))
    errs.extend(checkmodule.checkMarginAuto(driver, "#wrap", "#wrap外边距错误"))
    errs.extend(checkmodule.checkColorByCSS(driver, "#wrap",
                "border-left-color", "#ff0000", "#wrap边框颜色错误"))
    errs.extend(checkmodule.checkCSSWithConditionWithCompatibility(
        driver, "#wrap", "border-left-style", ["solid"], "#wrap边框非实线"))
    errs.extend(checkmodule.checkCSSWithConditionWithCompatibility(
        driver, "#wrap", "border-left-width", ["2px"], "#wrap边框非2px"))
    errs.extend(checkmodule.checkCSSWithConditionWithCompatibility(
        driver, "#wrap", "margin-top", ["5px"], "#wrap 上边距非5px"))

    #  `#pic`：宽420px，高300px，背图不重复居中、左浮、背景色#77A
    errs.extend(checkmodule.checkCSSWithConditionWithCompatibility(
        driver, "#pic", "width", ["420px"], "#pic宽度非420px"))
    errs.extend(checkmodule.checkCSSWithConditionWithCompatibility(
        driver, "#pic", "height", ["300px"], "#pic高度非300px"))
    errs.extend(checkmodule.checkCSSWithConditionWithCompatibility(
        driver, "#pic", "background-repeat-x", ["no-repeat", ""], "#pic背景图未设置不重复"))
    errs.extend(checkmodule.checkCSSWithConditionWithCompatibility(
        driver, "#pic", "background-position-x", ["50%", "center"], "#pic背景图未设置居中"))
    errs.extend(checkmodule.checkCSSWithConditionWithCompatibility(
        driver, "#pic", "float", ["left"], "#pic未左浮"))
    errs.extend(checkmodule.checkColorByCSS(
        driver, "#pic", "background-color", "#77A", "#pic背景色错误"))

    # `#text`：宽420px、高500px、背图右浮、背景色#77A、填充10px、bold
    errs.extend(checkmodule.checkCSSWithConditionWithCompatibility(
        driver, "#text", "float", ["right"], "#text未右浮"))
    errs.extend(checkmodule.checkColorByCSS(driver, "#text",
                "background-color", "#77A", "#text背景色错误"))
    errs.extend(checkmodule.checkCSSWithConditionWithCompatibility(
        driver, "#text", "padding-left", ["10px"], "#text填充非10px"))
    errs.extend(checkmodule.checkCSSWithConditionWithCompatibility(
        driver, "#text", "font-weight", ["700", "bold"], "#text非bold"))

    # `#title`：华文彩云、32px
    errs.extend(checkmodule.checkCSSWithConditionWithCompatibility(
        driver, "#title", "font-family", ["华文彩云"], "#title字体错误"))
    errs.extend(checkmodule.checkCSSWithConditionWithCompatibility(
        driver, "#title", "font-size", ["32px"], "#title非32px"))

    # `#author`：12px、黑体、右对齐、下边界24px
    errs.extend(checkmodule.checkCSSWithConditionWithCompatibility(
        driver, "#author", "font-family", ["黑体"], "#author字体错误"))
    errs.extend(checkmodule.checkCSSWithConditionWithCompatibility(
        driver, "#author", "font-size", ["12px"], "#author非12px"))
    errs.extend(checkmodule.checkCSSWithConditionWithCompatibility(
        driver, "#author", "text-align", ["right"], "#author非右对齐"))
    errs.extend(checkmodule.checkCSSWithConditionWithCompatibility(
        driver, "#author", "margin-bottom", ["24px"], "#author下边界非24px"))

    # `p`：隶书、24px、边界2px、字符间距0.5em、行高1.5em、居中
    errs.extend(checkmodule.checkCSSWithConditionWithCompatibility(
        driver, "p", "font-family", ["隶书"], "p字体错误"))
    errs.extend(checkmodule.checkCSSWithConditionWithCompatibility(
        driver, "p", "font-size", ["24px"], "p非24px"))
    errs.extend(checkmodule.checkCSSWithConditionWithCompatibility(
        driver, "p", "margin-right", ["2px"], "p边界非2px"))
    errs.extend(checkmodule.checkCSSWithConditionWithCompatibility(
        driver, "p", "letter-spacing", ["0.5em", "12px"], "p字符间距非0.5em"))
    errs.extend(checkmodule.checkCSSWithConditionWithCompatibility(
        driver, "p", "line-height", ["1.5em", "36px"], "p行高非1.5em"))
    errs.extend(checkmodule.checkCSSWithConditionWithCompatibility(
        driver, "p", "text-align", ["center"], "p文本未设居中"))

    if "clear" not in driver.page_source and "overflow" not in driver.page_source:
        errs.append("未清除浮动")

    # print()

    #
    # # 检查页面文字
    # contentArr = ["海纳百川", "有容乃大"]
    # errs.extend(checkmodule.checkContentArr(driver, contentArr))
    #
    # # 检查页面结构
    # structure_checks = checkmodule.findElementByXPath(driver, "//div/p", "图层关系错误")
    # errs.extend(structure_checks)
    #
    #
    # # p样式：斜体、特粗（比加粗还粗）、70px、1.5行高、隶书，颜色#efedee，wpm自设
    # errs.extend(checkmodule.checkCSSWithConditionWithCompatibility(driver, "p", "font-style", ["italic"], "p非斜体"))
    # errs.extend(checkmodule.checkFontWeightWithCompatibility(driver, "p", True, 700, "p非特粗"))
    # errs.extend(checkmodule.checkCSSWithConditionWithCompatibility(driver, "p", "font-size", ["70px"], "p非70px"))
    # errs.extend(checkmodule.checkCSSWithConditionWithCompatibility(driver, "p", "line-height", ["105px", "1.5"], "p非1.5行高"))
    # errs.extend(checkmodule.checkCSSWithConditionWithCompatibility(driver, "p", "font-family", ["隶书"], "p非隶书"))
    # # errs.extend(checkmodule.checkCSSWithConditionWithCompatibility(driver, "p", "background-color", ["隶书"], "p非隶书"))
    # errs.extend(checkmodule.checkBackgroundColor(driver,"p","#efedee"))
    #
    #
    # # 检查div 宽800px；高100px；边框20px；线型outset、颜色#ff0000；内边距20px，外边距100px
    # errs.extend(checkmodule.checkCSSWithConditionWithCompatibility(driver, "div", "width", ["800px"], "div宽度不匹配"))
    # errs.extend(checkmodule.checkCSSWithConditionWithCompatibility(driver, "div", "height", ["100px"], "div高度不匹配"))
    #
    # errs.extend(checkmodule.checkCSSWithConditionWithCompatibility(driver, "div", "border-left-width", ["20px"], "边框宽度不匹配"))
    # errs.extend(checkmodule.checkCSSWithConditionWithCompatibility(driver, "div", "border-left-style", ["outset"], "边框线型不匹配"))
    # errs.extend(checkmodule.checkCSSWithConditionWithCompatibility(driver, "div", "border-left-color", ["rhb(255, 0, 0)","rgba(255, 0, 0, 1)","#ff0000","red"], "边框颜色不匹配"))
    #
    # errs.extend(checkmodule.checkCSSWithConditionWithCompatibility(driver, "div", "padding-left", ["20px"], "div内边距非20px"))
    # errs.extend(checkmodule.checkCSSWithConditionWithCompatibility(driver, "div", "margin-top", ["100px"], "div外边距非100px"))
    #

    driver.quit()
    return errs
