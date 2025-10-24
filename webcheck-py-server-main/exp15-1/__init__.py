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
实验15.1 （产生随机数）检查项
1. 首次单击“随机产生20个整数”按钮能随机产生20个4位整数，从小到大排序正确。
2. 再次单击“随机产生20个整数”能随机产生另外20个符合要求的数并排序输出。
3. 单击“找出能被5整数的整数“按钮能输出符合要求的整数
4. 再次单击“找出能被5整数的整数“按钮能继续输出符合要求的整数
5. 单击“重置”按钮能清空输出
6. 再次单击“找出能被5整数的整数“按钮无输出
7. 再次单击“随机产生20个整数”能随机产生另外20个符合要求的数并排序输出。

"""


def get_check_num():
    return 8


def check(html, options=None):
    errs = []

    script_list = checkJsmodule.get_html_script_list(html)
    # 转义处理
    for i in range(len(script_list)):
        text = script_list[i]

        # 去掉双引号
        pattern = r'"[^"]*"'  # 匹配引号内部的内容的正则表达式模式
        result = re.findall(pattern, text)  # 使用findall方法进行匹配
        # print(result)
        for res in result:
            tmp = res.replace("\n", "\\n")
            text = text.replace(res, tmp)

        # 单引号
        pattern = r"'[^']*'"  # 匹配引号内部的内容的正则表达式模式
        result = re.findall(pattern, text)  # 使用findall方法进行匹配
        # print(result)
        for res in result:
            tmp = res.replace("\n", "\\n")
            text = text.replace(res, tmp)
        print(text)

        script_list[i] = text

    new_html_code = checkJsmodule.filterHtml(html, script_list)
    driver = checkmodule.initDriver(new_html_code)
    driver.set_window_size(1024, 768)

    # 等待页面渲染完成,检查页面标题,不判错了
    checkmodule.checkTitle(driver, "随机产生20个4位整数")
    # errs.extend()

    # 检查页面文字，防止使用HTML
    # if "1105" in driver.page_source:
    #     print("未执行js，仍有数据")
    #     errs.append("需使用JS渲染数据，而非HTML")

    # 执行学生的JS代码
    for script in script_list:
        # script = repr(script)
        # filter_script = script.replace("\n","\\n")
        print(f"执行学生JS代码：{script}")
        driver.execute_script(script)

    print("执行学生JS代码完成")
    # 检查页面内容
    js_err = driver.execute_script("""
      function checkCode() {
            // 数据初始化：DOM获取、函数声明
            var areaDom = document.getElementById("num-area");
            var randomDom = document.getElementById("random-btn");
            var divideDom = document.getElementById("divide-btn");
            var resetDom = document.getElementById("reset-btn");

            let errs = [];
            confirm = (arg) => {
              return true;
            };
    
            if (
              areaDom == null ||
              randomDom == null ||
              divideDom == null ||
              resetDom == null
            ) {
              let str = "缺失如下：";
              if (!areaDom) {
                str += "id=num-area的输入框 ";
              }
              if (!randomDom) {
                str += "id=random-btn的输入框 ";
              }
              if (!divideDom) {
                str += "id=divide-btn的按钮 ";
              }
              if (!resetDom) {
                str += "id=reset-btn的按钮 ";
              }
              errs.push(str);
              return errs;
            }
    
            Object.defineProperty(areaDom, "value", {
              get() {
                return areaDom.innerHTML;
              },
              set(val) {
                areaDom.innerHTML = val;
              },
            });
    
            Object.defineProperty(areaDom, "textContent", {
              get() {
                return areaDom.innerHTML;
              },
              set(val) {
                areaDom.innerHTML = val;
              },
            });
            checkSpecialCode();
            return errs;

        function checkSpecialCode() {
          var areaDom = document.getElementById("num-area");
          var randomDom = document.getElementById("random-btn");
          var divideDom = document.getElementById("divide-btn");
          var resetDom = document.getElementById("reset-btn");

          let matchArr = [];
          let beforeArr = [];
          let countNumber = 0;
          let beforeNumber = 0;
          let pattern = /[0-9]{4}/gm;
          let content = "";
          const getDivide5 = (arr) =>  {
            let res = [];
            for (let i = 0; i < arr.length; i++) {
              if (parseInt(arr[i]) % 5 == 0) {
                res.push(parseInt(arr[i]));
              }
            }
            return res;
          }
          const getContent = (flag = true)=> {
            return areaDom.innerHTML;
          }

          const checkSort40 = (index, matchArr) => {
            let tempArr = [];
            for (let i = 0; i < 20; i++) {
              tempArr.push(parseInt(matchArr[i]));
            }
            tempArr.sort();
            for (let i = 20; i < 40; i++) {
              if (parseInt(matchArr[i]) != tempArr[i - 20]) {
                errs.push(index + ". 排序的数字非递增。");
                break;
              }
            }
            return tempArr;
          }

          // 1. 首次单击“随机产生20个整数”按钮能随机产生20个4位整数（20分），从小到大排序正确
          randomDom.click();
          
          content = getContent();
          matchArr = content.match(pattern);

          if (matchArr.length != 40) {
            errs.push("1. 输出的4位数字个数有误（非40）");
          } else {
            checkSort40(1, matchArr);
          }
          beforeNumber = matchArr.length;

          // 2. 再次单击“随机产生20个整数”能随机产生另外20个符合要求的数并排序输出（20分）。
          randomDom.click();
          
          content = getContent();
          matchArr = content.match(pattern);
          countNumber = matchArr.length;
          if (countNumber == 40 || countNumber == 80) {
            if (countNumber == 40) {
              beforeArr = checkSort40(2, matchArr);
            } else {
              beforeArr = checkSort40(2, matchArr.slice(40, 80));
            }
          } else {
            errs.push("2. 再次单击时随机产生的数量不正确");
          }
          beforeNumber = matchArr.length;

          // 3. 单击“找出能被5整数的整数“按钮能输出符合要求的整数（10分）
          divideDom.click();
          content = getContent();
          matchArr = content.match(pattern);
          countNumber = matchArr.length;
          let divide5Number = getDivide5(beforeArr);
          if (divide5Number.length != countNumber - beforeNumber) {
            errs.push("3. 找到的被5整除数量不正确");
          } else {
            for (let i = 0; i < divide5Number.length; i++) {
              if (divide5Number[i] != parseInt(matchArr[beforeNumber + i])) {
                errs.push("3. 找到的整除数可能无序。");
                break;
              }
            }
          }
          beforeNumber = matchArr.length;

          // 4. 再次单击“找出能被5整数的整数“按钮能继续输出符合要求的整数（10分）
          divideDom.click();
          content = getContent();
          matchArr = content.match(pattern);
          countNumber = matchArr.length;
          divide5Number = getDivide5(beforeArr);
          if (divide5Number && divide5Number.length != countNumber - beforeNumber) {
            if (countNumber - beforeNumber == 0) {
              errs.push("4. 再次点击被5整除无继续输出");
            } else {
              errs.push("4. 找到的被5整除数量不正确");
            }
          } else {
            for (let i = 0; i < divide5Number.length; i++) {
              if (divide5Number[i] != parseInt(matchArr[beforeNumber + i])) {
                errs.push("4. 找到的整除数可能无序。");
                break;
              }
            }
          }

          // 5. 单击“重置”按钮能清空输出（10分）
          resetDom.click();
          beforeNumber = 0;
          if (areaDom.innerHTML != "") {
            errs.push("5. 单击重置未清空");
          }

          // 6. 再次单击“找出能被5整数的整数“按钮无输出（10分）
          divideDom.click();
          if (areaDom.innerHTML != "") {
            errs.push("6. 重置后仍能输出被5整除的数");
          }

          // 7. 再次单击“随机产生20个整数”能随机产生另外20个符合要求的数并排序输出（10分）。
          randomDom.click();
          content = getContent();
          matchArr = content.match(pattern);
          if (matchArr != null && matchArr.length != 40) {
            errs.push("7. 输出的4位数字个数有误（非40）");
          } else {
            checkSort40(1, matchArr);
          }
        
        }
      }
          // console.log(checkCode());
          return checkCode();

    """)
    errs.extend(js_err)

    driver.quit()
    return errs
