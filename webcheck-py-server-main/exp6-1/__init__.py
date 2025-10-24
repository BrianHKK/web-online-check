from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options

import time
import checkmodule

"""
实验6.1（古诗排版）检查项
1. 页面标题为“古诗排版”。
2. 标题使用3号标题、诗人使用5号标题，居中。
3. 诗句一律使用段落p，隶书、居中。
4. p字体大小分别是默认、150%、200%和250%。
"""


def get_check_num():
    return 14


def check(html, options=None):
    errs = []

    driver = checkmodule.initDriver(html)

    # 等待页面渲染完成,检查页面标题
    errs.extend(checkmodule.checkTitle(driver, "古诗排版"))
    time.sleep(0.2)
    # 检查页面文字
    contentArr = ["早发白帝城", "李白", "朝辞白帝彩云间，",
                  "千里江陵一日还。", "两岸猿声啼不住，", "轻舟已过万重山。"]
    errs.extend(checkmodule.checkContentArr(driver, contentArr))

    # 标题使用3号标题、作者使用5号标题，居中。
    h3_checks = checkmodule.checkTagExists(driver, "h3")
    errs.extend(h3_checks)
    errs.extend(checkmodule.checkTextCenterByJs(driver, "早发白帝城"))

    h5_checks = checkmodule.checkTagExists(driver, "h5")
    errs.extend(h5_checks)
    errs.extend(checkmodule.checkTextCenterByJs(driver, "李白"))

    # 诗句一律使用段落p，隶书、居中。
    # 检查字体
    errs.extend(checkmodule.checkCSSWithCondition(
        driver, "p", "font-family", ["隶书"], "存在p字体非隶书"))
    errs.extend(checkmodule.checkTextCenterByJs(driver, "朝辞白帝彩云间"))
    errs.extend(checkmodule.checkTextCenterByJs(driver, "千里江陵一日还"))
    errs.extend(checkmodule.checkTextCenterByJs(driver, "两岸猿声啼不住"))
    errs.extend(checkmodule.checkTextCenterByJs(driver, "轻舟已过万重山"))

    errs.extend(checkmodule.checkCSSWithCondition(
        driver, "p:nth-of-type(2)", "font-size", ["150%", "24px"], "第2个p非150%"))
    errs.extend(checkmodule.checkCSSWithCondition(
        driver, "p:nth-of-type(3)", "font-size", ["200%", "32px"], "第3个p非200%"))
    errs.extend(checkmodule.checkCSSWithCondition(
        driver, "p:nth-of-type(4)", "font-size", ["250%", "40px"], "第4个p非250%"))

    driver.quit()
    return errs
