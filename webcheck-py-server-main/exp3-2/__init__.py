from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options

import time
import checkmodule
"""
实验3.2的检查项
1.页面标题为“第四届中国大学出版社图书奖公示”
2.窗口第一行文字是2号标题的“第四届中国大学出版社图书奖公示”
3.页面背景色是”#ccffcc”
4.文字内容展示正确，全部标点符号展示正确，包括全角的标点符号，特别是中文的方括号［美]
5.中文数字的一、二、三等和阿拉伯数字的1、2、3等互不通用
6.繁体的音韻學不可写为中文的音韵学
7.两个一半省略号…不能遗漏
"""


def get_check_num():
    return 5


def check(html, options=None):
    errs = []

    driver = checkmodule.initDriver(html)

    # 等待页面渲染完成,检查页面标题
    errs.extend(checkmodule.checkTitle(driver, "第四届中国大学出版社图书奖公示"))
    time.sleep(0.2)
    # 检查页面文字
    contentArr = ["第四届中国大学出版社图书奖公示", "优秀教材一等奖（68种）", "刑事诉讼法（第五版），陈光中主编，北京大学出版社", "化学原理（第4版）", "华彤文，王颖霞，卞江，陈景祖",
                  "北京大学出版社", "音韻學教程（第四版），唐作藩著，北京大学出版社", "孙祁祥著", "优秀教材二等奖（119种）", "艺术欣赏教程（第2版）", "杨辛、谢孟", "经济学基础（第6版）"
                  "曼昆著", "创新管理：赢得持续竞争优势（第2版）", "陈劲著", "医学遗传学（第3版）", "傅松滨主编", "北京大学医学出版", "，", "保险学（第5版）"]
    errs.extend(checkmodule.checkContentArr(driver, contentArr))

    errs.extend(checkmodule.checkTagExists(driver, "h2"))
    # errs.extend(checkmodule.checkContent(driver,"","保险学（第5版）错误"))
    errs.extend(checkmodule.checkContent(driver, "［美］", "方括号不正确"))
    # errs.extend(checkmodule.checkContent(driver,"...","检测不到..."))

    errs.extend(checkmodule.checkContentArrWithChoice(
        driver, ["...", "…", "…"]))

    # 检查背景颜色
    errs.extend(checkmodule.checkBackgroundColor(driver, "body", "#ccffcc"))

    driver.quit()
    return errs
