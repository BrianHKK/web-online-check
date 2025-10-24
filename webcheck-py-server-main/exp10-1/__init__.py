from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options

import time
import checkmodule

"""
实验10.1 （表格实验）检查项
0. 限定使用标签 <table> <tr> <td>
1. table边框双线8px，颜色#0000FF；td边框solid 1px，黑色，内容文本水平居中对齐；
2. 外表宽300px。居中对齐，单元间距和单元格边距0；
3. 2个嵌套表格背景色分别为#ffffee和#fefefe；宽度80%，居中对齐，边框1px。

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
    # contentArr = ["海纳百川", "有容乃大"]
    # errs.extend(checkmodule.checkContentArr(driver, contentArr))

    # 图片：http://www.yywebsite.cn/webcheck/img/exp8-2.jpg
    # errs.extend(checkmodule.checkAttributeWithCondition(driver,"img","src",["http://www.yywebsite.cn/webcheck/img/exp8_2.jpg"],"图片链接不正确"))

    # table边框双线8px，颜色#0000FF；td边框solid 1px，黑色，内容文本水平居中对齐；
    errs.extend(checkmodule.checkCSSWithConditionWithCompatibility(
        driver, "table", "border-top-width", ["8px"], "table边框宽度非8px"))
    errs.extend(checkmodule.checkCSSWithConditionWithCompatibility(
        driver, "table", "border-bottom-style", ["double"], "table边框非双线"))
    errs.extend(checkmodule.checkColorByCSS(driver, "table",
                "border-bottom-color", "#0000FF", "table边框非蓝色"))

    errs.extend(checkmodule.checkCSSWithConditionWithCompatibility(
        driver, "td", "border-top-width", ["1px", "0.8px"], "td边框宽度非8px"))
    # errs.extend(checkmodule.checkCSSWithConditionWithCompatibility(driver, "td", "border-bottom-style", ["solid"], "table边框非双线"))
    errs.extend(checkmodule.checkColorByCSS(
        driver, "td", "border-bottom-color", "#000000", "td边框非黑色"))

    errs.extend(checkmodule.checkCSSWithConditionWithCompatibility(
        driver, "td", "text-align", "center", "td文本非水平居中"))

    # 2. 外表宽300px。居中对齐，单元间距和单元格边距0；
    # -webkit-border-horizontal-spacing
    errs.extend(checkmodule.checkCSSWithConditionWithCompatibility(
        driver, "table", "width", ["300px"], "table宽度非300px"))
    errs.extend(checkmodule.checkAttributeWithConditionWithCompatibility(
        driver, "table", "cellpadding", ["", "0", "0px"], "table cellpadding非0"))
    errs.extend(checkmodule.checkAttributeWithConditionWithCompatibility(
        driver, "table", "cellspacing", ["", "0", "0px"], "table cellspacing非0"))

    # 2个嵌套表格背景色分别为#ffffee和#fefefe；宽度80%，居中对齐，边框1px。
    # 查找第一个嵌套表格
    inner_tables = driver.find_elements(By.CSS_SELECTOR, 'table table')
    table1 = inner_tables[0]
    table2 = inner_tables[1]
    # 校验背景色和边框
    try:
        print("table1 background-color:" +
              table1.value_of_css_property('background-color'))
        assert table1.value_of_css_property(
            'background-color') == 'rgba(255, 255, 238, 1)'
    except Exception as e:
        errs.append("第一个嵌套表格背景色错误")

    try:
        print("table2 background-color:" +
              table2.value_of_css_property('background-color'))
        assert table2.value_of_css_property(
            'background-color') == 'rgba(254, 254, 254, 1)'
    except Exception as e:
        errs.append("第二个嵌套表格背景色错误")

    try:
        print("size")
        print(table1.size['width'])
        print(driver.execute_script(
            'return arguments[0].parentNode.offsetWidth * 0.8', table1))
        assert abs(int(table1.size['width']) - int(driver.execute_script(
            'return arguments[0].parentNode.offsetWidth * 0.8', table1))) < 10
    except Exception as e:
        errs.append("第一个嵌套表格宽度非80%")

    driver.quit()
    return errs
