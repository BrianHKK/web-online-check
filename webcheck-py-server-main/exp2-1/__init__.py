from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options

import time
import checkmodule
"""
实验2.1的检查项
1.页面标题为“自荐信”
2.窗口第一行文字是居中的“自荐信”
3.上方水平分隔线粗细为1px，颜色为#000FFF，下方水平分隔线粗细为1px，颜色为#00FFFF
4.自荐信正文，包括标点符号无差错（全部中文全角标点）：从“尊敬的领导……敬礼！”，
5.自荐信正文中“您好”、“感谢”、“我是”和“此致”4个段首有缩进（1个或多个空格），“敬礼”不能有段首缩进。
6.底部的联系信息内容准确，并且是斜体
"""


def check(html,options=None):
    errs = []
    # 初始化浏览器驱动
    driver = checkmodule.initDriver(html)
    # 等待页面渲染完成,检查页面标题
    errs.extend(checkmodule.checkTitle(driver,"自荐信"))
    time.sleep(0.2)
    answer_content = "尊敬的领导：您好！感谢您在百忙之中启阅我的自荐材料！相信此刻的停留不会让您失望！我是计算机专业的本科毕业生。经过将近四年的大学学习和锻炼，与同龄人一样，我即将走上工作岗位，通过社会来证实自己的知识和能力。为了找到一份符合自己特长和兴趣的工作，更好地发挥自己的才能，实现自己的人生价值，我冒昧地写下这封信，希望能得到您的认可，能为贵公司服务。此致敬礼！联系E-mail:zhang@163.com"
    errs.extend(checkmodule.checkContent(driver,answer_content))


    # 检查水平分隔线
    # 3.上方水平分隔线粗细为1px，颜色为#000FFF，下方水平分隔线粗细为1px，颜色为#00FFFF
    try:
        hr_elements = driver.find_elements(By.TAG_NAME,"hr")
        # print(hr_elements)
        for i in range(len(hr_elements)):
            hr_element = hr_elements[i]
            if i == 0:
                errs.extend(checkmodule.checkHrTagByHr(driver,hr_element,"#000fff","1"))
            else:
                errs.extend(checkmodule.checkHrTagByHr(driver,hr_element,"#00ffff","1"))
    except Exception as e:
        errs.append("找不到对应的<hr>水平分割线")


    try:
        # 检查自荐信居中、底部文字斜体
        check_js_code = '''
      function webcheck() {
        var errs = [];
        let textNodes = getTextNodes();
        let bottomFlag = false;
        for (var i = 0; i < textNodes.length; i++) {
          var node = textNodes[i];
          var parent = node.parentElement;
          var style = getComputedStyle(parent);
          var text = node.textContent;
          // 检查自荐信

          if (text.indexOf("自荐信") != -1) {
            if(!checkCenter(style,parent)){
              errs.push("自荐信未居中")
            }
          }

          // 检查底部文字
          if (text.indexOf("联系E-mail:zhang@163.com") != -1) {
            bottomFlag = true;
            if (style.fontStyle != "italic") {
              errs.push("底部文字非斜体。");
            }
          }
        }
        if (!bottomFlag) {
          errs.push("底部文字不匹配");
        }
        return errs;
      }
      return webcheck();
        '''
        res = driver.execute_script( checkmodule.getJsEnvironment() + check_js_code)
        if res is not None and len(res) > 0:
            errs.extend(res)
    except Exception as e:
        errs.append("校验文字部分失败:" + str(e))
    driver.quit()
    return errs


def get_check_num():
    return 7
