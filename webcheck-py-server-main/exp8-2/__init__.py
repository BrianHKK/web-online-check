from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options

import time
import checkmodule

"""
实验8.2 （Head Line）检查项
0. 图片链接正确，文本正确.
1. 图像左浮，边框1px灰色虚线，边界10px、10px、10px、0，填充5px
2. Mobile首字母3em左浮
3. h1为居中、白色、背景色#678
4. 文本正确
"""


def get_check_num():
    return 13


def check(html, options=None):
    errs = []

    driver = checkmodule.initDriver(html)
    driver.set_window_size(1024, 768)
    # 等待页面渲染完成,检查页面标题
    # errs.extend(checkmodule.checkTitle(driver, "Head Line"))
    time.sleep(0.2)

    # 检查页面文字
    contentArr = ["使用的标准的Web技术", "各个工作组制定并推进", "作为开发Widget之前的知识准备"]
    errs.extend(checkmodule.checkContentArr(driver, contentArr))

    # 图片：http://www.yywebsite.cn/webcheck/img/exp8-2.jpg
    errs.extend(checkmodule.checkAttributeWithCondition(driver, "img", "src", [
                "http://172.31.233.204/resource/img/exp8_2.jpg"], "图片链接不正确"))

    # 图像左浮，边框1px灰色虚线，边界10px、10px、10px、0，填充5px
    errs.extend(checkmodule.checkCSSWithConditionWithCompatibility(
        driver, "img", "float", ["left"], "img非左浮"))
    errs.extend(checkmodule.checkCSSWithConditionWithCompatibility(
        driver, "img", "border-bottom-style", ["dashed"], "img边框非虚线"))
    errs.extend(checkmodule.checkCSSWithConditionWithCompatibility(
        driver, "img", "border-bottom-width", ["0.8px", "1px"], "img边框非1px"))
    errs.extend(checkmodule.checkColorByCSS(driver, "img",
                "border-bottom-color", "#808080", "img边框非灰色"))

    errs.extend(checkmodule.checkCSSWithConditionWithCompatibility(
        driver, "img", "margin", ["10px 10px 10px 0", "10px 10px 10px 0px"], "img边界错误"))
    errs.extend(checkmodule.checkCSSWithConditionWithCompatibility(
        driver, "img", "padding", ["5px"], "img填充非5px"))

    # h1为居中、白色、背景色#678
    errs.extend(checkmodule.checkCSSWithConditionWithCompatibility(
        driver, "h1", "text-align", ["center"], "h1文本非居中"))
    errs.extend(checkmodule.checkColorByCSS(
        driver, "h1", "color", "#ffffff", "h1非白色"))
    errs.extend(checkmodule.checkColorByCSS(
        driver, "h1", "background-color", "#678", "h1背景非#678"))

    if "float" not in driver.page_source:
        errs.append("未设置浮动属性")

    # Mobile首字母3em左浮
    try:
        # 检查自荐信居中、底部文字斜体
        check_js_code = '''
function webcheck() {
  var errs = [];
  let textNodes = getTextNodes();
  let flag = false;

  for (var i = 0; i < textNodes.length; i++) {
    var node = textNodes[i];
    var parent = node.parentElement;
    var style = getComputedStyle(parent);
    var text = node.textContent;
    if (text.indexOf("M") != -1) {
      let firstStyle = window.getComputedStyle(parent, ":first-letter");
      console.log(firstStyle)
      // console.log(firstStyle.float);

      if (
        style.fontSize == "48px" ||
        firstStyle.fontSize == "48px" ||
        parseInt(firstStyle.fontSize) == 3 * parseInt(style.fontSize)
      ) {
        flag = true;
        // yes
      } else {
      }

    }

  }

  if (flag == false){
    errs.push("Mobile 首字母非3em");
  }
  return errs;
}
return webcheck();
// webcheck();


            '''
        res = driver.execute_script(
            checkmodule.getJsEnvironment() + check_js_code)
        if res is not None and len(res) > 0:
            errs.extend(res)
    except Exception as e:
        errs.append("校验Mobile失败:" + str(e))

    # 找到包含特定文本的元素
    # text = "Mobile"
    # elements = driver.find_elements(By.XPATH,"//*[contains(text(), '{}')]".format(text))
    #
    # # 输出元素的文本内容
    # flag =
    # for element in elements:
    #     print(element.text)
    #     # 获取伪元素的样式
    #     first_letter_style = driver.execute_script("return window.getComputedStyle(document.querySelector('p:first-letter'))")
    #
    #     # 获取p元素的第一个字母的字体大小和浮动属性
    #     font_size = first_letter_style["font-size"]
    #     float_value = first_letter_style["float"]
    #     print(font_size)
    #     print(float_value)

    # #  `#pic`：宽420px，高300px，背图不重复居中、左浮、背景色#77A
    # errs.extend(checkmodule.checkCSSWithConditionWithCompatibility(driver, "#pic", "width", ["420px"], "#pic宽度非420px"))
    # errs.extend(checkmodule.checkCSSWithConditionWithCompatibility(driver, "#pic", "height", ["300px"], "#pic高度非300px"))
    # errs.extend(checkmodule.checkCSSWithConditionWithCompatibility(driver, "#pic", "background-repeat-x", ["no-repeat",""], "#pic背景图未设置不重复"))
    # errs.extend(checkmodule.checkCSSWithConditionWithCompatibility(driver, "#pic", "background-position-x", ["50%","center"], "#pic背景图未设置居中"))
    # errs.extend(checkmodule.checkCSSWithConditionWithCompatibility(driver, "#pic", "float", ["left"], "#pic未左浮"))
    # errs.extend(checkmodule.checkColorByCSS(driver, "#pic", "background-color", "#77A", "#pic背景色错误"))
    #
    # # `#text`：宽420px、高500px、背图右浮、背景色#77A、填充10px、bold
    # errs.extend(checkmodule.checkCSSWithConditionWithCompatibility(driver, "#text", "float", ["right"], "#text未右浮"))
    # errs.extend(checkmodule.checkColorByCSS(driver, "#text", "background-color", "#77A", "#text背景色错误"))
    # errs.extend(checkmodule.checkCSSWithConditionWithCompatibility(driver, "#text", "padding-left", ["10px"], "#text填充非10px"))
    # errs.extend(checkmodule.checkCSSWithConditionWithCompatibility(driver, "#text", "font-weight", ["700","bold"], "#text非bold"))
    #
    # # `#title`：华文彩云、32px
    # errs.extend(checkmodule.checkCSSWithConditionWithCompatibility(driver, "#title", "font-family", ["华文彩云"], "#title字体错误"))
    # errs.extend(checkmodule.checkCSSWithConditionWithCompatibility(driver, "#title", "font-size", ["32px"], "#title非32px"))
    #
    # # `#author`：12px、黑体、右对齐、下边界24px
    # errs.extend(checkmodule.checkCSSWithConditionWithCompatibility(driver, "#author", "font-family", ["黑体"], "#author字体错误"))
    # errs.extend(checkmodule.checkCSSWithConditionWithCompatibility(driver, "#author", "font-size", ["12px"], "#author非12px"))
    # errs.extend(checkmodule.checkCSSWithConditionWithCompatibility(driver, "#author", "text-align", ["right"], "#author非右对齐"))
    # errs.extend(checkmodule.checkCSSWithConditionWithCompatibility(driver, "#author", "margin-bottom", ["24px"], "#author下边界非24px"))

    # # `p`：隶书、24px、边界2px、字符间距0.5em、行高1.5em、居中
    # errs.extend(checkmodule.checkCSSWithConditionWithCompatibility(driver, "p", "font-family", ["隶书"], "p字体错误"))
    # errs.extend(checkmodule.checkCSSWithConditionWithCompatibility(driver, "p", "font-size", ["24px"], "p非24px"))
    # errs.extend(checkmodule.checkCSSWithConditionWithCompatibility(driver, "p", "margin-right", ["2px"], "p边界非2px"))
    # errs.extend(checkmodule.checkCSSWithConditionWithCompatibility(driver, "p", "letter-spacing", ["0.5em","12px"], "p字符间距非0.5em"))
    # errs.extend(checkmodule.checkCSSWithConditionWithCompatibility(driver, "p", "line-height", ["1.5em","36px"], "p行高非1.5em"))
    # errs.extend(checkmodule.checkCSSWithConditionWithCompatibility(driver, "p", "text-align", ["center"], "p文本未设居中"))

    # if "clear" not in driver.page_source:
    #     errs.append("未清除浮动")

    # print()

    driver.quit()
    return errs
