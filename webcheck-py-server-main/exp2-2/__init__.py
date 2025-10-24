from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options

import time
import checkmodule

"""
实验2.2的检查项
1.页面标题为“数学方程式”
2.窗口第一行文字是24px红色居中的“数学方程式”
3.宽度为80%，大小为2px，蓝色的水平线
4.方程式1：2x2+3x=9； 方程式2：x1+x2=10；内容准确，上下标准确
"""


def get_check_num():
    return 7


def check(html, options=None):
    errs = []

    # 初始化浏览器驱动
    driver = checkmodule.initDriver(html)

    # 等待页面渲染完成,检查页面标题
    errs.extend(checkmodule.checkTitle(driver, "数学方程式"))
    time.sleep(0.2)

    # 检查水平分隔线
    # 宽度为80%，大小为2px，蓝色的水平线
    try:
        hr_element = driver.find_element(By.TAG_NAME, "hr")
        errs.extend(checkmodule.checkHrTagByHr(
            driver, hr_element, "#0000ff", "2", "627.188px"))
    except Exception as e:
        errs.append("<hr>标签不存在")

    try:
        # 检查数学方程式居中、24px、红色
        check_js_code = '''
      function webcheck() {
        var errs = [];
        function checkCenter(style) {
          if (
            style.textAlign === "center" || style.textAlign === "-webkit-center" ||
            (style.marginLeft === style.marginRight &&
              style.marginLeft === "auto") ||
            (style.display === "flex" && style.justifyContent === "center")
          ) {
            return true;
          } else {
            return false;
          }
        }

        function checkPx(style, px) {
          if (style.fontSize == px) {
            return true;
          }
          return false;
        }

        function checkColor(style, color) {
          if (style.color == color) {
            return true;
          }
          return false;
        }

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

        for (var i = 0; i < textNodes.length; i++) {
          var node = textNodes[i];
          var parent = node.parentElement;
          var style = getComputedStyle(parent);
          var text = node.textContent;
          console.log(text);

          // 找数学方程式
          // 2.窗口第一行文字是24px红色居中的“数学方程式”
          if (text.indexOf("数学方程式") != -1) {
            console.log(parent,style);
            if (
              checkCenter(style) ||
              parent.getAttribute("align") == "center"
            ) {
            } else {
              errs.push("数学方程式不居中");
            }
            
            if ((checkColor(style,"rgb(255, 0, 0)")) || (checkColor(style,"red"))){
            
            }else{
              errs.push("数学方程式非红色")
              console.log("数学方程式非红色");                
            }
            
            if(!checkPx(style,"24px")){
              errs.push("数学方程式大小不匹配")
              console.log("数学方程式大小不匹配");
            }
          }
        }
        return errs;
      }
      return webcheck();
        '''
        res = driver.execute_script(check_js_code)
        # print("check js code : " + str(res))
        if len(res) > 0:
            errs.extend(res)
    except Exception as e:
        errs.append("校验 文字部分 失败")

    errs.extend(checkmodule.checkTagWithContent(driver, "sup", ["2"]))
    errs.extend(checkmodule.checkTagWithContent(
        driver, "sub", ["1", "2"], True))

    driver.quit()
    return errs

    # hr_color = hr_element.value_of_css_property("border-top-color")
    # hr_height = hr_element.value_of_css_property("height")
    # hr_size = hr_element.get_attribute("size")
    # hr_width = hr_element.value_of_css_property("width")
    #
    # print("hr_color：" + hr_color + " -- hr_height: " + str(hr_height) + " -- hr_size: " + str(hr_size) + " -- hr_width: " + str(hr_width))
    # try:
    #     assert hr_color == "rgb(0, 0, 255)" or hr_color == "rgba(0, 0, 255, 1)"
    #     assert hr_height == "2px"  or str(hr_size) == '2px' or str(hr_size) == '2'
    #     assert str(hr_width) == "627.188px" # 80%的宽度 在800px宽度的浏览器下
    # except Exception as e:
    #     errs.append("水平分割线不匹配"+str(e))
    # except Exception as e:
    #     errs.append("<hr>水平分割线标签数量不为2")

    # try:
    #     super_element = driver.find_element(By.TAG_NAME, "sup")
    #     try:
    #         assert "2" in super_element.text
    #     except Exception as e:
    #         errs.append("<sup>标签内容不匹配")
    # except Exception as e:
    #     errs.append("找不到<sup>标签")

    # try:
    #     suber_elements = driver.find_elements(By.TAG_NAME, "sub")
    #     strs = ["1","2"]
    #     try:
    #         for i in range(len(suber_elements)):
    #             assert strs[i] in suber_elements[i].text
    #     except Exception as e:
    #         errs.append("<sub>标签内容不匹配")
    # except Exception as e:
    #     errs.append("找不到<sub>标签")
