from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options
import time
import colorsys
import re

import matplotlib
matplotlib.use('Agg')  # 使用Agg后端，而不是TkAgg

# 校验是否有符号


def has_symbol(text):
    pattern = r'[^\u4e00-\u9fa5a-zA-Z0-9\s]'
    result = re.search(pattern, text)
    return result is not None


def hex_to_rgba(hex_code, alpha=1):
    if hex_code in ["red", "blue", "yellow", "black", "green"]:
        return hex_code
    if "r" in hex_code or "g" in hex_code or "b" in hex_code:
        return hex_code

    if len(hex_code) == 4:
        hex_code = "#" + "".join([c * 2 for c in hex_code.lstrip("#")])
    # print("hex_code " + hex_code)

    r = int(hex_code[1:3], 16)
    g = int(hex_code[3:5], 16)
    b = int(hex_code[5:], 16)
    rgba = (r, g, b, alpha)
    return "rgba" + str(rgba)


def hex_to_rgb(hex_code):
    if hex_code in ["red", "blue", "yellow", "black", "green"]:
        return hex_code
    if "r" in hex_code or "g" in hex_code or "b" in hex_code:
        return hex_code

    if len(hex_code) == 4:
        hex_code = "#" + "".join([c * 2 for c in hex_code.lstrip("#")])

    # print("hex_code " + hex_code)

    r = int(hex_code[1:3], 16)
    g = int(hex_code[3:5], 16)
    b = int(hex_code[5:], 16)
    rgb = (r, g, b)
    return "rgb" + str(rgb)


def initDriver(html=None):
    options = Options()
    options.add_argument('--headless')
    options.add_argument('--disable-gpu')
    options.add_argument("--disable-site-isolation-trials")
    # 添加 --disable-web-security 参数
    options.add_argument('--disable-web-security')
    options.add_argument('--log-level=3')

    driver = webdriver.Chrome(options=options)

    # 加载html
    driver.get("about:blank")
    if html is not None:
        driver.execute_script(f"""
        document.write(`{html}`);
        document.write(`<meta name="referrer" content="no-referrer">`);
    """)

    return driver


# 检测A是否是B的子集
def is_subsequence(A, B):
    # 移除A和B中的空格
    A = A.replace(' ', '')
    B = B.replace(' ', '')

    i, j = 0, 0
    while i < len(A) and j < len(B):
        if A[i] == B[j]:
            i += 1
        j += 1
    return i == len(A)


# 检查页面文字
def checkContent(driver, answer_text, message=None):
    errs = []
    try:
        # assert content in driver.page_source
        page_text = driver.page_source
        assert is_subsequence(answer_text, page_text) == True
    except Exception as e:
        if message is None:
            errs.append("页面文字不匹配" + str(e))
        else:
            errs.append(message)
    return errs


def checkContentArr(driver, contents):
    errs = []
    symbols = False
    try:
        page_text = driver.page_source
        for content in contents:
            if is_subsequence(content, page_text) == False:
                if has_symbol(content):
                    symbols = True
                print("文字不匹配：" + str(content))
            assert is_subsequence(content, page_text) == True
    except Exception as e:
        if symbols:
            errs.append("页面文字（符号）不匹配" + str(e))
        else:
            errs.append("页面文字不匹配" + str(e))

    return errs


def checkContentArrByOrder(driver, contents):
    errs = []
    symbols = False
    try:
        page_text = driver.page_source
        print(page_text)
        nowIndex = 0
        for content in contents:
            if is_subsequence(content, page_text) == False:
                if has_symbol(content):
                    symbols = True
                print("文字不匹配：" + str(content))
            assert is_subsequence(content, page_text) == True
    except Exception as e:
        if symbols:
            errs.append("页面文字（符号）不匹配" + str(e))
        else:
            errs.append("页面文字不匹配" + str(e))

    return errs


# 检查是否包含文字，多选一
def checkContentArrWithChoice(driver, contentArr):
    errs = []
    try:
        page_text = driver.page_source
        flag = False
        for content in contentArr:
            if is_subsequence(content, page_text) == True:
                flag = True
                break
        assert flag == True
    except Exception as e:
        errs.append("页面文字不匹配" + str(e))
    return errs


# 检查页面标题
def checkTitle(driver, title):
    errs = []
    # 等待页面渲染完成,检查页面标题
    try:
        wait = WebDriverWait(driver, 5)
        wait.until(EC.title_contains(title))
    except Exception as e:
        errs.append("页面标题错误")
    return errs


# 检查标签内文字
def checkTagWithContent(driver, tag_name, content, isSorted=False):
    errs = []
    if content == "":
        content = []
    try:
        tag_elements = driver.find_elements(By.TAG_NAME, tag_name)
        if isSorted == True:
            try:
                for i in range(len(tag_elements)):
                    assert content[i] in tag_elements[i].text
            except Exception as e:
                errs.append(f"{tag_name}标签内容不匹配")
        else:
            try:
                if len(content) > 0 and len(tag_elements) == 0:
                    errs.append(f"找不到{tag_name}标签")
                    return errs
                for i in range(len(content)):
                    isExist = False
                    for j in range(len(tag_elements)):
                        if content[i] in tag_elements[j].text:
                            isExist = True
                    assert isExist == True
            except Exception as e:
                errs.append(f"{tag_name}标签内容不匹配")
    except Exception as e:
        errs.append(f"找不到{tag_name}标签")
    return errs


# 检查是否使用标签
def checkTagExists(driver, tag_name):
    errs = []
    try:
        tag_elements = driver.find_elements(By.TAG_NAME, tag_name)
        assert len(tag_elements) > 0
    except Exception as e:
        errs.append(f"未使用{tag_name}标签")
    return errs


# 检查id是否存在
def checkIdExists(driver, id_name):
    errs = []
    try:
        id_elements = driver.find_elements(By.ID, id_name)
        assert len(id_elements) > 0
    except Exception as e:
        errs.append(f"未使用名字为{id_name}的id")
    return errs


# def checkElementWithAttribute(element,attribute,targets):
#     errs = []
#     try:
#         now = element.get_attribute(attribute)
#         assert now == target
#     except Exception as e:
#         errs.append(f"")


# color == "blue" or color == "rgb(0, 0, 255)" or color == "rgba(0, 0, 255, 1)":
def checkTextColor(driver, css_selector, target_color, message=""):
    errs = []
    # 检查文本颜色
    try:
        text_flag = False
        elements = driver.find_elements(By.CSS_SELECTOR, css_selector)
        colors = [target_color, hex_to_rgba(
            target_color), hex_to_rgb(target_color)]
        for element in elements:
            color = element.value_of_css_property("color")
            if color in colors:
                text_flag = True
            # if color == "blue" or color == "rgb(0, 0, 255)" or color == "rgba(0, 0, 255, 1)":
            #     text_flag = True
        try:
            assert text_flag == True
        except Exception as e:
            if message == "":
                errs.append("文本颜色不匹配" + str(e))
            else:
                errs.append(message + str(e))
    except Exception as e:
        errs.append("选择器找不到对应元素：" + str(css_selector))
    return errs


# 检查CSS属性的颜色
def checkColorByCSS(driver, css_selector, property, target_color, err_message=""):
    errs = []
    # 检查颜色
    try:
        color_flag = False
        elements = driver.find_elements(By.CSS_SELECTOR, css_selector)
        colors = [target_color, hex_to_rgba(
            target_color), hex_to_rgb(target_color)]
        for element in elements:
            color = element.value_of_css_property(property)
            if color in colors:
                color_flag = True
        try:
            assert color_flag == True
        except Exception as e:
            if err_message == "":
                errs.append(css_selector + "颜色不匹配" + str(e))
            else:
                errs.append(err_message + str(e))
    except Exception as e:
        errs.append("选择器找不到对应元素：" + str(css_selector))
    return errs


# 检查背景颜色
def checkBackgroundColor(driver, tag_name, target_color):
    errs = []
    try:
        tag = driver.find_element(By.TAG_NAME, tag_name)
        background_color = tag.value_of_css_property("background-color")
        background = tag.value_of_css_property("background")
        colors = [target_color, hex_to_rgba(
            target_color), hex_to_rgb(target_color)]
        try:
            # print("bgc：" + background_color)
            # print("bg：" + background)
            assert background_color in colors or target_color in background
            # assert background_color == "#99ffff" or background_color == "rgb(153, 255, 255)" or background_color == "rgba(153, 255, 255, 1)"
        except Exception as e:
            errs.append(f"{tag_name}背景颜色不匹配" + str(e))
    except Exception as e:
        errs.append(f"找不到{tag_name}标签" + str(e))
    return errs


# 检查背景颜色
def checkBackgroundColorByCSS(driver, css_selector, target_color):
    errs = []
    try:
        tag = driver.find_element(By.CSS_SELECTOR, css_selector)
        background_color = tag.value_of_css_property("background-color")
        background = tag.value_of_css_property("background")
        colors = [target_color, hex_to_rgba(
            target_color), hex_to_rgb(target_color)]
        try:
            # print("bgc：" + background_color)
            # print("bg：" + background)
            assert background_color in colors or target_color in background
            # assert background_color == "#99ffff" or background_color == "rgb(153, 255, 255)" or background_color == "rgba(153, 255, 255, 1)"
        except Exception as e:
            errs.append(f"{css_selector}背景颜色不匹配" + str(e))
    except Exception as e:
        errs.append(f"找不到{css_selector}标签" + str(e))
    return errs


# 水平分割线的height 和 size 等
def checkOneHrTag(driver, color=None, size=None):
    errs = []
    try:
        hr_element = driver.find_element(By.TAG_NAME, "hr")
        hr_color = hr_element.value_of_css_property("border-top-color")
        hr_bg_color = hr_element.value_of_css_property("background-color")
        hr_height = hr_element.value_of_css_property("height")
        hr_size = hr_element.get_attribute("size")
        try:
            # print("hr_color：" + hr_color + " -- hr_height: " + str(hr_height) + " -- hr_size: " + str(hr_size))
            if color is not None:
                colors = [color, hex_to_rgb(color), hex_to_rgba(color)]
                assert hr_color in colors or hr_bg_color in colors
            if size is not None:
                assert hr_height == f"{size}px" or hr_height == f"{size}" or hr_size == size or hr_size == f"{size}px"
        except Exception as e:
            errs.append("<hr>标签不匹配" + str(e))
    except Exception as e:
        errs.append("找不到<hr>标签")
    return errs


# 判断水平分隔线的height 和 size 等
def checkHrTagByHr(driver, hr_element, color=None, size=None, width=None):
    errs = []
    try:
        hr_color = hr_element.value_of_css_property("border-top-color")
        hr_bg_color = hr_element.value_of_css_property("background-color")
        hr_height = hr_element.value_of_css_property("height")
        hr_size = hr_element.get_attribute("size")
        hr_width = hr_element.value_of_css_property("width")
        try:
            if color is not None:
                colors = [color, hex_to_rgb(color), hex_to_rgba(color)]
                bg_colors = [hr_bg_color, hex_to_rgba(
                    hr_bg_color), hex_to_rgb(hr_bg_color)]
                print(f"hr_color :{hr_color}")
                print(f"colors :{colors}")

                assert hr_color in colors or hr_bg_color in bg_colors
        except Exception as e:
            errs.append("水平分隔线颜色不匹配" + str(e).replace("'", ""))
        try:
            if size is not None:
                assert hr_height == f"{size}px" or hr_height == f"{size}" or hr_size == size or hr_size == f"{size}px"
        except Exception as e:
            errs.append("水平分隔线粗细不匹配")
        try:
            if width is not None:
                assert str(hr_width) == width or str(hr_width) == f"{width}px"
        except Exception as e:
            errs.append("水平分隔线宽度不匹配" + str(e))
    except Exception as e:
        errs.append("找不到<hr>水平分隔线标签。")
    return errs


# 检查单张图片的链接
def checkImgSrc(driver, target_src):
    errs = []
    try:
        img_flag = False
        time.sleep(2)
        elements = driver.find_elements(By.CSS_SELECTOR, "img")
        for element in elements:
            src = element.get_attribute("src")
            # print("img src :" + str(src))
            if src == target_src:
                img_flag = True
        try:
            assert img_flag == True
        except Exception as e:
            errs.append("图片链接不正确" + str(e))
    except Exception as e:
        errs.append("找不到<img>标签" + str(e))
    return errs


# 检查图片的尺寸
def checkAllImgSize(driver, target_width="", target_height=""):
    errs = []
    try:
        elements = driver.find_elements(By.CSS_SELECTOR, "img")
        try:
            for element in elements:
                w1 = element.get_attribute("width")
                w2 = element.value_of_css_property("width")
                h1 = element.get_attribute("height")
                h2 = element.value_of_css_property("height")
                print(w1 + " -- " + w2 + " --- " + h1 + " -- " + h2)
                if target_width != "":
                    assert w1 == target_width or w2 == target_width
                if target_height != "":
                    assert h1 == target_height or h2 == target_height
        except Exception as e:
            errs.append("图片尺寸不正确" + str(e))
    except Exception as e:
        errs.append("找不到<img>标签" + str(e))
    return errs


# 检查DOM的边框
def checkBorder(driver, css_selector, border_arr):
    errs = []
    try:
        elements = driver.find_elements(By.CSS_SELECTOR, css_selector)
        try:
            for element in elements:
                b1 = element.value_of_css_property("border")
                b2 = element.value_of_css_property("border-width")
                assert b1 in border_arr or b2 in border_arr
        except Exception as e:
            errs.append(f"{css_selector}边框不正确" + str(e))
    except Exception as e:
        errs.append(f"找不到{css_selector}标签" + str(e))
    return errs


# 检查DOM的边框颜色
def checkBorderColor(driver, css_selector, border_arr):
    errs = []
    try:
        elements = driver.find_elements(By.CSS_SELECTOR, css_selector)
        try:
            for element in elements:
                b1 = element.value_of_css_property("border")
                b2 = element.value_of_css_property("border-color")
                assert b1 in border_arr or b2 in border_arr
        except Exception as e:
            errs.append(f"{css_selector}边框不正确" + str(e))
    except Exception as e:
        errs.append(f"找不到{css_selector}标签" + str(e))
    return errs


# 万能函数，用CSS检查所有（任意性检查）
def checkCSSWithCondition(driver, css_selector, property, conditions, err_message=""):
    errs = []
    try:
        elements = driver.find_elements(By.CSS_SELECTOR, css_selector)
        try:
            for element in elements:
                value = element.value_of_css_property(property)
                print(
                    f"check {css_selector} CSS property {property} : {value}")
                assert value in conditions
        except Exception as e:
            if err_message != "":
                errs.append(err_message)
            else:
                errs.append(f"{css_selector}的{property}不正确" + str(e))
    except Exception as e:
        errs.append(f"找不到{css_selector}标签" + str(e))
    return errs


# 万能函数，用CSS检查所有(存在性检查)
def checkCSSWithConditionWithCompatibility(driver, css_selector, property, conditions, err_message=""):
    errs = []
    try:
        elements = driver.find_elements(By.CSS_SELECTOR, css_selector)
        try:
            flag = False
            for element in elements:
                value = element.value_of_css_property(property)
                print(
                    f"check {css_selector} CSS property {property} : {value}")
                if value in conditions:
                    flag = True
            assert flag == True
        except Exception as e:
            if err_message != "":
                errs.append(err_message)
            else:
                errs.append(f"{css_selector}的{property}不正确" + str(e))
    except Exception as e:
        errs.append(f"找不到{css_selector}标签" + str(e))
    return errs


# 更兼容函数，多项CSS存在性检查
def checkCSSWithConditionWithCompatibility(driver, css_selector, property, conditions, err_message=""):
    errs = []
    try:
        elements = driver.find_elements(By.CSS_SELECTOR, css_selector)
        try:
            flag = False
            for element in elements:
                value = element.value_of_css_property(property)
                print(
                    f"check {css_selector} CSS property {property} : {value}")
                if value in conditions:
                    flag = True
            assert flag == True
        except Exception as e:
            if err_message != "":
                errs.append(err_message)
            else:
                errs.append(f"{css_selector}的{property}不正确" + str(e))
    except Exception as e:
        errs.append(f"找不到{css_selector}标签" + str(e))
    return errs


# 万能函数，用Attribute检查所有属性
def checkAttributeWithCondition(driver, css_selector, attribute, conditions, err_message=""):
    errs = []
    try:
        elements = driver.find_elements(By.CSS_SELECTOR, css_selector)
        try:
            for element in elements:
                value = element.get_attribute(attribute)
                print(f" {css_selector} check {attribute} : {value}")
                assert value in conditions
        except Exception as e:
            if err_message != "":
                errs.append(err_message)
            else:
                errs.append(f"{css_selector}的{attribute}不正确" + str(e))
    except Exception as e:
        errs.append(f"找不到{css_selector}标签" + str(e))
    return errs


# 万能函数，用Attribute检查所有属性
def checkAttributeWithConditionWithCompatibility(driver, css_selector, attribute, conditions, err_message=""):
    errs = []
    try:
        elements = driver.find_elements(By.CSS_SELECTOR, css_selector)
        try:
            flag = False
            for element in elements:
                value = element.get_attribute(attribute)
                print(f" {css_selector} check {attribute} : {value}")
                if value in conditions:
                    flag = True
            assert flag is True
        except Exception as e:
            if err_message != "":
                errs.append(err_message)
            else:
                errs.append(f"{css_selector}的{attribute}不正确" + str(e))
    except Exception as e:
        errs.append(f"找不到{css_selector}标签" + str(e))
    return errs


# 万能函数，用Attribute检查所有属性
def checkAttributeWithElement(driver, elements, attribute, conditions, err_message):
    errs = []
    try:
        for element in elements:
            value = element.get_attribute(attribute)
            print(f"check attribute {attribute} : {value}")
            assert value in conditions
    except Exception as e:
        errs.append(err_message + str(e))
    return errs


def checkMarginAuto(driver, css_selector, err_message):
    errs = []
    try:
        elements = driver.find_elements(By.CSS_SELECTOR, css_selector)
        for element in elements:
            margin_left = element.value_of_css_property("margin-left")
            margin_right = element.value_of_css_property("margin-right")

            margin = element.value_of_css_property("margin")
            print(margin)
            print(
                f"check margin left right : {margin_left}  --  {margin_right}")
            assert margin_left == margin_right
    except Exception as e:
        errs.append(err_message + str(e))
    return errs


# 万能函数，用Attribute和CSS 兼容地检查属性
def checkAttributeAndCSSWithElement(driver, elements, attribute, conditions, css_property, css_conditions, err_message):
    errs = []
    try:
        for element in elements:
            value1 = element.get_attribute(attribute)
            print(f"check attribute {attribute} : {value1}")
            value2 = element.value_of_css_property(css_property)
            print(f"check CSS property {css_property} : {value2}")
            assert value1 in conditions or value2 in css_conditions
    except Exception as e:
        errs.append(err_message + str(e))
    return errs


# "//a[@href]//img[@src]"
def findElementByXPath(driver, xpath, message):
    errs = []
    try:
        wait = WebDriverWait(driver, 3)
        link_with_image = wait.until(
            EC.presence_of_element_located((By.XPATH, xpath)))
    except Exception as e:
        errs.append(message)
    return errs


# "//a[.//img]"
def checkElementNumberByXPath(driver, xpath, number, message):
    errs = []
    try:
        a_img_list = driver.find_elements(By.XPATH, xpath)
        print("xpath:" + len(a_img_list))
        assert len(a_img_list) == number
    except Exception as e:
        errs.append(message)
    return errs


# 万能函数，用CSS检查所有(存在性检查)
def checkFontWeightWithCompatibility(driver, css_selector, is_larger, target_value, err_message=""):
    errs = []
    try:
        elements = driver.find_elements(By.CSS_SELECTOR, css_selector)
        try:
            flag = False
            for element in elements:
                value = element.value_of_css_property("font-weight")
                print(f"check {css_selector} CSS font-weight : {value}")
                if is_larger:
                    if int(value) >= int(target_value):
                        flag = True
                else:
                    if int(value) <= int(target_value):
                        flag = True
            assert flag == True
        except Exception as e:
            if err_message != "":
                errs.append(err_message)
            else:
                errs.append(f"{css_selector}的 fontWeight不正确" + str(e))
    except Exception as e:
        errs.append(f"找不到{css_selector}标签" + str(e))
    return errs


def getDomByContent(driver, text):
    doms = driver.find_elements(
        By.XPATH, "//*[contains(text(), '" + text.replace("*", "") + "')]")
    return doms
    # # 等待特定文本元素出现并获取其样式属性
    # text_element = WebDriverWait(driver, 10).until(
    #     EC.presence_of_element_located((By.XPATH, "//*[contains(text(), 'Hello World')]"))
    # )
    # font_weight = text_element.value_of_css_property("font-weight")
    #
    # # 判断样式属性是否为加粗
    # if font_weight == "bold" or int(font_weight) >= 700:
    #     print("文本加粗")
    # else:
    #     print("文本未加粗")


def checkFontWeightByContent(driver, text, target_weight, message):
    errs = []
    doms = []
    try:
        doms = getDomByContent(driver, text)
        assert len(doms) > 0
    except Exception as e:
        errs.append(f"找不到{text}文本对应节点")
        return errs
    try:
        flag = False
        for dom in doms:
            print("check font-weight：" +
                  str(dom.value_of_css_property("font-weight")))
            if int(dom.value_of_css_property("font-weight")) >= target_weight:
                flag = True
        assert flag is True
    except Exception as e:
        errs.append(message)
    return errs

# 给出js的运行环境（函数铺垫）


def getJsEnvironment():
    return """
function checkCenter(style, parent = null) {
  if (
    style.textAlign === "center" || style.textAlign == "-webkit-center" || 
    (style.marginLeft === style.marginRight &&
      style.marginLeft === "auto") ||
    (style.display === "flex" && style.justifyContent === "center")
  ) {
    return true;
  } else {
    if (parent && parent.getAttribute("align") == "center") {
      return true;
    }
    return false;
  }
}
function getTextNodes() {
  var walker = document.createTreeWalker(
    document.body,
    NodeFilter.SHOW_TEXT,
    null,
    false
  );
  var textNodes = [];
  while (walker.nextNode()) {
    textNodes.push(walker.currentNode);
  }
  return textNodes;
}
    """


# 给出判断文本是否居中的JS函数
def checkTextCenterByJs(driver, text, other_js_code=""):
    errs = []
    check_js_code = getJsEnvironment() + """
function webcheck() {
    var errs = [];
    let textNodes = getTextNodes();
    for (var i = 0; i < textNodes.length; i++) {
      var node = textNodes[i];
      var parent = node.parentElement;
      var style = getComputedStyle(parent);
      var text = node.textContent;

      // 检查文本是否居中
      if (text.indexOf("${text}") != -1) {
        if(!checkCenter(style,parent)){
          errs.push("${text}未居中")
        }
      }
      ${other_js_code}
    }
    return errs;
}
return webcheck();
    """
    check_js_code = check_js_code.replace("${text}", text)
    check_js_code = check_js_code.replace("${other_js_code}", other_js_code)

# check_js_code = """
#     let a = document.querySelector("span");
#     return a;
# """
# res = driver.execute_script(check_js_code)

    # print(check_js_code)
    try:
        res = driver.execute_script(check_js_code)
        if len(res) > 0:
            errs.extend(res)
    except Exception as e:
        if other_js_code == "":
            errs.append(text + "不居中")
        else:
            errs.append(text + "样式错误")
    return errs


# 检查页面标题
def checkLogin(driver, username, password):
    errs = []
    try:
        # 等待用户名输入框加载完成
        username_input = WebDriverWait(driver, 5).until(
            EC.presence_of_element_located((By.ID, "username_input"))
        )

        # 填写用户名和密码
        username_input.send_keys(username)

        password_input = WebDriverWait(driver, 5).until(
            EC.presence_of_element_located((By.ID, "password_input"))
        )
        password_input.send_keys(password)

        # 提交表单
        submit_button = WebDriverWait(driver, 5).until(
            EC.element_to_be_clickable((By.ID, "login_submit_button"))
        )
        submit_button.click()
    except Exception as e:
        errs.append("登陆过程发生错误")
    return errs


# 检查页面标题
def checkLogout(driver):
    errs = []
    try:
        # 提交表单
        logout_button = WebDriverWait(driver, 5).until(
            EC.element_to_be_clickable((By.ID, "logout_button"))
        )
        logout_button.click()
    except Exception as e:
        errs.append("登出过程发生错误")
    return errs


# 检查页面标题
def checkPost(driver, title, content):
    errs = []
    try:
        # 等待用户名输入框加载完成
        username_input = WebDriverWait(driver, 5).until(
            EC.presence_of_element_located((By.ID, "title_input"))
        )

        # 填写用户名和密码
        username_input.send_keys(title)

        password_input = WebDriverWait(driver, 5).until(
            EC.presence_of_element_located((By.ID, "content_input"))
        )
        password_input.send_keys(content)

        # 提交表单
        submit_button = WebDriverWait(driver, 5).until(
            EC.element_to_be_clickable((By.ID, "post_submit_button"))
        )
        submit_button.click()
    except Exception as e:
        errs.append("发帖过程发生错误")
    return errs