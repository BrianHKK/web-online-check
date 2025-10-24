from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options

import time
import checkmodule

"""
实验5.1（图像对齐方式应用）检查项
1. 页面标题为“图像对齐方式应用”。
2. 窗口第一行文字是居中的2号标题“图像对齐方式应用”。
3. 水平分隔线颜色为#FF6B84，粗细为3。
4. 次标题为3号标题，4段文字均使用p标签，页面文字正确。
5. img标签的对齐方式设置正确。
"""


def get_check_num():
    return 10


def check(html, options=None):
    errs = []

    driver = checkmodule.initDriver(html)

    # 等待页面渲染完成,检查页面标题
    errs.extend(checkmodule.checkTitle(driver, "图像对齐方式应用"))
    time.sleep(0.2)
    # 检查页面文字
    contentArr = ["图像对齐方式应用", "未设置对齐方式的图像：", "PNG，图像文件存储格式，其目的是试图（原来此处使用了“企图”）替代GIF和TIFF文件格式，同时增加一些GIF文件格式所不具备",
                  "的特性。", "已设置对齐方式的图像：", "PNG使用了从LZ77派生的一个非专利无失真式压缩算法（名为deflation）。", "这个算法对图像里的直线进行预测然后存储颜色差",
                  "这使得PNG经常能获得比原始图像甚至比GIF更大的压缩率。", "但也有一些软件不能使用适合的预测而造成过分臃肿的PNG", "文件"]
    errs.extend(checkmodule.checkContentArr(driver, contentArr))

    # 窗口第一行文字是居中的2号标题“图像对齐方式应用”。
    h2_checks = checkmodule.checkTagExists(driver, "h2")
    errs.extend(h2_checks)
    errs.extend(checkmodule.checkTextCenterByJs(driver, "图像对齐方式应用"))

    # 检查水平分隔线
    # 水平分隔线颜色为#FF6B84，粗细为3。
    try:
        hr_element = driver.find_element(By.TAG_NAME, "hr")
        errs.extend(checkmodule.checkHrTagByHr(
            driver, hr_element, "#FF6B84", "3"))
    except Exception as e:
        errs.append("找不到水平分隔线hr")

    # 检查所有图片的对齐方式
    try:
        img_elements = driver.find_elements(By.TAG_NAME, "img")
        assert len(img_elements) == 4

        check_attr_arr = ["", "bottom", "middle", "left"]
        check_css_arr = ["baseline", "baseline",
                         "-webkit-baseline-middle", "top"]
        for i in range(len(img_elements)):
            print(f"check {i} img:")
            errs.extend(checkmodule.checkAttributeAndCSSWithElement(driver, [img_elements[i]], "align", [
                        check_attr_arr[i]], "vertical-align", [check_css_arr[i]], "img对齐方式不正确"))
    except Exception as e:
        errs.append("不存在img标签或数量不正确")

    h3_checks = checkmodule.checkTagExists(driver, "h3")
    errs.extend(h3_checks)

    driver.quit()
    return errs
