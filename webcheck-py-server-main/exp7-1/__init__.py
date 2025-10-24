from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options

import time
import checkmodule

"""
实验7.1（新闻）检查项
1. 页面标题为“新闻”
2. 定义2个图层，外图层（div）包括1个图像（img）和1个子图层（div）
3. 子图层内是4行无序列表文字
4. 红色加粗几个词通过span标签选择器定义样式（下划线+红色+加粗）
5. 联建杯采用如下方式定义：.it{font-style:italic;font-size:24px;font-weight:bold;}
"""


def get_check_num():
    return 10


def check(html, options=None):
    errs = []

    driver = checkmodule.initDriver(html)

    # 等待页面渲染完成,检查页面标题
    errs.extend(checkmodule.checkTitle(driver, "新闻"))
    time.sleep(0.2)
    # 检查页面文字
    contentArr = ["2017央视综艺节目发力 彰显公益大爱", "继北京、上海后，2017年腾讯视频推介会昨又在广州隆重举行",
                  "“跨界融合 开放共赢”移动互联网营销峰会", "首届“联建杯”户外LED显示屏媒体大赛评审圆满落幕"]
    errs.extend(checkmodule.checkContentArr(driver, contentArr))
    # 检查页面结构
    structure_checks = checkmodule.findElementByXPath(
        driver, "//div[img]/div", "图层关系错误")
    errs.extend(structure_checks)

    structure_checks2 = checkmodule.findElementByXPath(
        driver, "//div/ul/li", "子图层未使用无序列表")
    errs.extend(structure_checks2)

    try:
        check_js_code = '''
function webcheck() {
  var errs = [];
  let textNodes = getTextNodes();
  let ljbFlag = false; //联建杯检查tag
  for (var i = 0; i < textNodes.length; i++) {
    var node = textNodes[i];
    var parent = node.parentElement;
    var style = getComputedStyle(parent);
    var text = node.textContent;
    console.log("text:",text);
    if (text.indexOf("央视") != -1 || text.indexOf("腾讯") != -1 || text.indexOf("跨界融合 开放共赢") != -1) {
      console.log("span:", style)
      if (style.color != "rgb(255, 0, 0)") {
        errs.push("span非红色");
      }
      if (parseInt(style.fontWeight) <= parseInt("400")) {
        errs.push("span非加粗");
      }
      if (style.textDecorationLine != "underline") {
        errs.push("span无下划线");
      }
    }
    // font-style:italic;font-size:24px;font-weight:bold
    else if (text.indexOf("“联建杯”") != -1) {
      ljbFlag = true;
      if (parseInt(style.fontWeight) <= parseInt("400")) {
        errs.push("“联建杯”非加粗");
      }
      if (style.fontStyle != "italic") {
        errs.push("“联建杯”非斜体");
      }
      if (style.fontSize != "24px") {
        errs.push("“联建杯”非24px");
      }
    }
  }
  if(!ljbFlag){
    errs.push("“联建杯”不匹配");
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
        errs.append("校验文字部分失败:" + str(e))

    driver.quit()
    return errs
