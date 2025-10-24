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
实验12.2 （CSS3动画-沿矩阵边框运动）检查项
1. 页面文字内容及颜色正确
2. 页面内容为3号标题+水平分隔符+移动元素div
3. 为方便检测：移动元素的class需设为`box`，设置定位类型为相对定位。
4. 通过keyframes定义动画`move`，动画帧设5帧（0%，25%，50%，75%，100%）：需要修改背景色（background-color）以及相对坐标（left | top | right | bottom 均可）
5. 通过CSS设置移动元素的动画名为`move`，动画周期持续时间为5秒，速度先快后慢ease-out，循环无数次。
(建议)
6. 移动元素宽高均为100px，每次移动200px，逆时针旋转，初始位置在右上角。
"""


def get_check_num():
    return 8


def check(html, options=None):
    errs = []

    driver = checkmodule.initDriver(html)
    driver.set_window_size(1024, 768)
    # 等待页面渲染完成,检查页面标题
    # errs.extend(checkmodule.checkTitle(driver, "Head Line"))
    time.sleep(0.2)

    # 检查页面文字
    contentArr = ["CSS3动画", "沿矩形边框运动", "我在运动！"]
    errs.extend(checkmodule.checkContentArr(driver, contentArr))

    errs.extend(checkmodule.checkTagExists(driver, "h3"))
    errs.extend(checkmodule.checkTagExists(driver, "hr"))
    errs.extend(checkmodule.checkTagExists(driver, "div"))

    # 相对类型定位
    errs.extend(checkmodule.checkCSSWithConditionWithCompatibility(
        driver, ".box", "position", ["relative"], ".box非相对定位"))

    # 获取keyframes
    try:
        keyframes = driver.execute_script("""
              var keyframes = [];
          var box = document.querySelector(".box");
          var animation = window.getComputedStyle(box).getPropertyValue("animation");
          var animationName = window.getComputedStyle(box).getPropertyValue("animation-name")
          console.log(animation)
          var styleSheets = document.styleSheets;
          for (var i = 0; i < styleSheets.length; i++) {
            var rules = styleSheets[i].rules || styleSheets[i].cssRules;
            for (var j = 0; j < rules.length; j++) {
                // console.log("compare")
                // console.log(rules[j].type,rules[j].name)
                // console.log(window.CSSRule.KEYFRAMES_RULE,animationName)
    
              if (
                rules[j].type === window.CSSRule.KEYFRAMES_RULE &&
                rules[j].name === animationName
              ) {
                // console.log("enter")
                var keyframeRules = rules[j].cssRules;
                for (var k = 0; k < keyframeRules.length; k++) {
                  keyframes.push(keyframeRules[k].cssText);
                }
              }
            }
          }
          return keyframes;
        """)

        # 部分文本加粗。
        # 提取关键帧中的移动、变色效果
        move_effect = False
        color_effect = False

        if len(keyframes) < 4:
            errs.append("动画帧定义过少")

        for keyframe in keyframes:
            print(keyframe)
            if "background-color" in keyframe or "background" in keyframe:
                color_effect = True
            if "left:" in keyframe or "top:" in keyframe or "right:" in keyframe or "bottom:" in keyframe:
                move_effect = True

        # 判断是否具有指定的动画效果
        if move_effect is False:
            errs.append("无移动的动画效果")
        if color_effect is False:
            errs.append("无变色的动画效果")

    except Exception as e:
        print("执行JS错误:" + '请检查是否具有类名为box的元素')
        errs.append("执行JS错误:" + '请检查是否具有类名为box的元素')

    driver.quit()
    return errs
