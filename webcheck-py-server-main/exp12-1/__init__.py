from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options

import time
import checkmodule
import exp_similarity

import re

"""
实验12.1 （HUAWEI CONNECT）检查项
1. 页面文字图片正确，中文环境下用中文符号。
2. 需使用article、header、figure、figcaption、footer、hgroup标签
3. 颜色、文字粗细、对齐、阴影等效果细节要注意观察、检查
4. 除上述要求，增加相似度评判。截图默认宽为1024px。 
"""


def get_check_num():
    return 12


def check(html, options=None):
    answer_id = options["answer_id"]
    question_id = options["question_id"]
    content = options["content"]
    user_id = options["user_id"]
    target_similarity = options.get("target_similarity") or 0.9
    screen_width = options.get("screen_width") or 1024

    print("Answer ID: {}".format(answer_id))
    print("Question ID: {}".format(question_id))
    print("Content: {}".format(content))
    print("User ID: {}".format(user_id))
    print("Target Similarity: {}".format(target_similarity))
    print("screen_width: {}".format(screen_width))

    errs = []

    driver = checkmodule.initDriver(html)
    driver.set_window_size(1024, 768)
    # 等待页面渲染完成,检查页面标题
    # errs.extend(checkmodule.checkTitle(driver, "Head Line"))
    time.sleep(0.2)

    # 检查页面文字
    contentArr = ["提前探班：", "HUAWEI", "CONNECT", "2016大透析", "为什么华为要自主办", "CONNECT旗舰大会", "徐文伟在采访中把HC2016大会的举办归结于华为历史的发展",
                  "：", "“", "华为发展的过程，",
                  "我认为可以分为三个阶", "第一个阶段，", "第二个阶段，随着公司的发展，", "HCC（华为云计算大会）", "HNC（华为网络大会）", "HDC（华为开发者大会）",
                  "同时，徐文伟指出：“在这次HUAWEI CONNECT全联接大会上，华为将系统阐述华为", "业务战略方向、关键举措和实践，分享行业最前瞻的洞察，为行业领袖和精英提供一个商业与战略对话平台，全方位构建华为的行业领导力。华为将这次大会打造成一次生态大会，与客户、合作伙伴、产业组织、开发者共同引领并推动产业发展，发布创新领先的ICT产品与解决方案。”",
                  "标签：华为，云计算", "it168网站原创", "2016-08-26"]
    errs.extend(checkmodule.checkContentArr(driver, contentArr))
    # errs.extend(checkmodule.checkImgSrc(
    #     driver, "http://172.31.233.204/resource/img/exp12_1.jpg"))
    errs.extend(checkmodule.checkTagExists(driver, "article"))
    errs.extend(checkmodule.checkTagExists(driver, "header"))
    errs.extend(checkmodule.checkTagExists(driver, "figure"))
    errs.extend(checkmodule.checkTagExists(driver, "figcaption"))
    errs.extend(checkmodule.checkTagExists(driver, "footer"))
    errs.extend(checkmodule.checkTagExists(driver, "hgroup"))

    # 部分文本加粗。
    errs.extend(checkmodule.checkFontWeightByContent(
        driver, "提前探班", 401, "“提前探班...”非加粗或标题"))
    errs.extend(checkmodule.checkFontWeightByContent(
        driver, "为什么华为", 401, "“为什么华为...”非加粗或标题"))

    # 文本阴影
    if "text-shadow" not in driver.page_source:
        errs.append("未设置文本阴影text-shadow")

    # 文本对齐
    errs.extend(checkmodule.checkContent(driver, "justify", "文本未左右对齐justify"))

    # if options is not None:
    #     options["target_similarity"] = 0.85
    # else:
    #     options = {
    #         "target_similarity": 0.89
    #     }

    # 校验相似度
    # errs.extend(exp_similarity.check(html, options))
    # 相似度校验
    errs.extend(exp_similarity.get_similarity_and_score(
        answer_id, question_id, content, user_id, target_similarity, screen_width))

    driver.quit()
    return errs
