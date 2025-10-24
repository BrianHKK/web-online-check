from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options

import time
import checkmodule

"""
实验6.2（Web前端开发工程师工作内容）检查项
1. 页面标题为“Web前端开发工程师工作内容”
2. 需使用h1+h3+ul，全局样式设为：楷体、蓝色(blue)
3. ul列表下每一项li均有不同的样式
    3.1 斜体、加粗、24px、黑体
    3.2 背景色#9999cc，字符间距1px
    3.3 红色，18px
    3.4 颜色#0000cc、背景色#c0c0c0、隶书

"""


def get_check_num():
    return 21


def check(html, options=None):
    errs = []

    driver = checkmodule.initDriver(html)

    # 等待页面渲染完成,检查页面标题
    errs.extend(checkmodule.checkTitle(driver, "Web前端开发工程师工作内容"))
    time.sleep(0.2)
    # 检查页面文字
    contentArr = ["Web前端开发工程师工作内容", "web前端工程师在不同的公司，会有不同的职能，但称呼都是类似的。", "做网站设计、网页界面开发",
                  "做网页界面开发", "做网页界面开发、前台数据绑定和前台逻辑的处理", "设计、开发、数据处理"]
    errs.extend(checkmodule.checkContentArr(driver, contentArr))

    # 需使用h1 + h3 + ul，
    h1_checks = checkmodule.checkTagExists(driver, "h1")
    errs.extend(h1_checks)
    h3_checks = checkmodule.checkTagExists(driver, "h3")
    errs.extend(h3_checks)

    # 全局样式设为：楷体、蓝色(blue)
    # 检查字体
    errs.extend(checkmodule.checkCSSWithCondition(
        driver, "h1", "font-family", ["楷体"], "h1字体非楷体"))
    errs.extend(checkmodule.checkCSSWithCondition(
        driver, "h3", "font-family", ["楷体"], "h3字体非楷体"))
    errs.extend(checkmodule.checkCSSWithCondition(
        driver, "ul", "font-family", ["楷体"], "ul字体非楷体"))

    errs.extend(checkmodule.checkTextColor(driver, "h1", "#0000ff", "h1颜色非蓝色"))
    errs.extend(checkmodule.checkTextColor(driver, "h3", "#0000ff", "h3颜色非蓝色"))
    errs.extend(checkmodule.checkTextColor(driver, "ul", "#0000ff", "ul颜色非蓝色"))

    # # 3.1 斜体、加粗、24px、黑体
    # errs.extend(checkmodule.checkCSSWithCondition(driver,"li:nth-of-type(1)","font-style",["italic"],"li(1)非24px"))
    # errs.extend(checkmodule.checkCSSWithCondition(driver,"li:nth-of-type(1)","font-weight",["700","bold"],"li(1)非加粗"))
    # errs.extend(checkmodule.checkCSSWithCondition(driver,"li:nth-of-type(1)","font-size",["150%","24px"],"li(1)非24px"))
    # errs.extend(checkmodule.checkCSSWithCondition(driver,"li:nth-of-type(1)","font-family",["黑体"],"li(1)非黑体"))
    #
    # # 3.2 背景色#9999cc，字符间距1px
    # errs.extend(checkmodule.checkCSSWithCondition(driver,"li:nth-of-type(3)","font-size",["200%","32px"],"第3个p非200%"))
    #
    # # 3.3 红色，18px
    # errs.extend(checkmodule.checkCSSWithCondition(driver,"li:nth-of-type(3)","font-size",["200%","32px"],"第3个p非200%"))
    #
    # # 3.4 颜色#0000cc、背景色#c0c0c0、隶书
    # errs.extend(checkmodule.checkCSSWithCondition(driver,"li:nth-of-type(4)","font-size",["250%","40px"],"第4个p非250%"))

    try:
        # 检查自荐信居中、底部文字斜体
        check_js_code = '''
function webcheck() {
  var errs = [];
  let textNodes = getTextNodes();
  for (var i = 0; i < textNodes.length; i++) {
    var node = textNodes[i];
    var parent = node.parentElement;
    var style = getComputedStyle(parent);
    var text = node.textContent;

    if (text.indexOf("做网站设计、网页界面开发") != -1) {
      console.log("li 1:", style)
      if (style.fontStyle != "italic") {
        errs.push("li(1)非斜体");
      }
      if (parseInt(style.fontWeight) <= parseInt("400")) {
        errs.push("li(1)非加粗");
      }
      if (style.fontSize != "24px") {
        errs.push("li(1)非24px");
      }
      if (style.fontFamily != "黑体") {
        errs.push("li(1)非黑体");
      }
    }
    else if (text.indexOf("做网页界面开发、前台数据绑定和前台逻辑的处理") != -1) {
      console.log("li 3:", style)
      if (style.color != "rgb(255, 0, 0)") {
        errs.push("li(3)非红色");
      }
      if (style.fontSize != "18px") {
        errs.push("li(3)非18px");
      }
    }
    else if (text.indexOf("做网页界面开发") != -1) {
      console.log("li 2:", style)
      if (style.backgroundColor != "rgb(153, 153, 204)") {
        errs.push("li(2)背景色不正确");
      }
      if (style.letterSpacing != "1px") {
        errs.push("li(2)字符间距非1px");
      }
    }
    else if (text.indexOf("设计、开发、数据处理") != -1) {
      console.log("li 4:", style)

      if (style.color != "rgb(0, 0, 204)") {
        errs.push("li(4)颜色错误");
      }
      if (style.backgroundColor != "rgb(192, 192, 192)") {
        errs.push("li(4)背景颜色错误");
      }
      if (style.fontFamily != "隶书") {
        errs.push("li(4)非隶书");
      }
    }
  }
  return errs;
}
return webcheck();
        '''
        res = driver.execute_script(
            checkmodule.getJsEnvironment() + check_js_code)
        if res is not None and len(res) > 0:
            errs.extend(res)
    except Exception as e:
        errs.append("校验li部分失败:" + str(e))

    driver.quit()
    return errs
