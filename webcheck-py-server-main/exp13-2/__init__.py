from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options

import time
import checkmodule
import exp_similarity
import checkJsmodule
import re

"""
（所有JS实验需使用HTML模板）
实验13.2 （找出符合条件的数）检查项
1. 页面标题为:“找出符合条件的数”;
2. 页面内容: 3号标题标记显示“找出1000-9999之间能够被17和13同时整除的整数的个数及累加和”，
要求输出区间累计有多少个符合条件的整数,并计算符合条件的整数的累加和，同时输出符合条件的整数，输出格式:每行10个整数。
3. 中文环境下用中文符号
"""


def get_check_num():
    return 9


def check(html, options=None):
    errs = []

    script_list = checkJsmodule.get_html_script_list(html)
    new_html_code = checkJsmodule.filterHtml(html, script_list)
    driver = checkmodule.initDriver(new_html_code)
    driver.set_window_size(1024, 768)

    # 等待页面渲染完成,检查页面标题
    errs.extend(checkmodule.checkTitle(driver, "找出符合条件的数"))

    # 检查页面文字，防止使用HTML
    if "1105" in driver.page_source:
        print("未执行js，仍有数据")
        errs.append("需使用JS渲染数据，而非HTML")

    # 执行学生的JS代码
    for script in script_list:
        driver.execute_script(script)

    # 检查页面内容
    js_err = driver.execute_script("""
        var errs = [];
        // 0. 计算题目待校对数据
        var questionStrArr = [
            '区间中符合条件的数有（输出格式：10个1行）：'
        ];
        var numberArr = [];
        var arr = new Array();
        var count = 0;
        var sum = 0;
        for (let i = 1000; i < 10000; i++) {
            if (i % 17 == 0 && i % 13 == 0) {
                arr.push(i);
                count++;
                sum += i;
                // 记录整除数据
                numberArr.push(i);
                if (count % 10 == 0) {

                }
            }
        } 

        questionStrArr.push('区间中符合条件的数共有');
        questionStrArr.push(count.toString());
        questionStrArr.push('区间中符合条件的数的累加和为');
        questionStrArr.push(sum.toString());

        // 1. 检查文本
        let nowIndex = 0;
        let nowIndex1 = document.body.innerText.indexOf('找出1000-9999之间能够被17和13同时整除的整数的个数及累加和')
        let nowIndex2 = document.body.innerText.indexOf('找出1000～9999之间能够被17和13同时整除的整数的个数及累加和')
        if (nowIndex1 == -1 && nowIndex2 == -1) {
            errs.push('错误：首行文字');
        }
                                   
        for (let i = 0; i < questionStrArr.length; i++) {
            nowIndex = document.body.innerText.indexOf(questionStrArr[i], nowIndex);
            if (nowIndex == -1) {
                errs.push('错误：' + questionStrArr[i] );
            }
        }    
        nowIndex = 0;
        for (let i = 0; i < numberArr.length; i++) {
            nowIndex = document.body.innerText.indexOf(numberArr[i], nowIndex);
            if (nowIndex == -1) {
                errs.push('数字错误：' + numberArr[i] );
                break;
            }
        }    
        
        return errs;
    """)
    errs.extend(js_err)

    driver.quit()
    return errs
