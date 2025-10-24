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
实验14.1 （用户登录）检查项
1. 用户名、密码均未填写，提交
2. 用户名为空，密码“123”，提交
3. 用户名为空，密码“123123123”，提交
4. 用户名为空，密码长度大于20，提交。
5. 用户名“abc”，密码为空，提交；
6. 用户名“abc”，密码“123123123”,提交
7. 用户名“abcabcabc”，密码为“123”，提交
8. 用户名“abcabcabc”，密码“123123123”，提交
9. 用户名“abcabcabc”，密码长度大于20，提交
10. 用户名“abcabcabc”，密码“123123123”，重置
"""


def get_check_num():
    return 10


def check(html, options=None):
    errs = []
    # 获取学生JS代码并过滤
    script_list = checkJsmodule.get_html_script_list(html)
    new_html_code = checkJsmodule.filterHtml(html, script_list)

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
        # print(text)
        script_list[i] = text

    # 初始化浏览器
    driver = checkmodule.initDriver(new_html_code)
    driver.set_window_size(1024, 768)

    # 等待页面渲染完成,检查页面标题
    # errs.extend(checkmodule.checkTitle(driver, "用户登录"))
    checkmodule.checkTitle(driver, "用户登录")

    # 执行学生的JS代码
    for script in script_list:
        driver.execute_script(script)

    wait = WebDriverWait(driver, 32)

    # 检查页面内容
    js_err = driver.execute_script("""
      var confirmFlag = false;
      var alertFlag = {
        isAlert: false,
        userFlag: false,
        userLengthFlag: false,
        pwdFlag: false,
        pwdLengthFlag: false,
      };
      // 替换 原生API alert()
      window.alert = (argment) => {
        console.log("alert:", argment);
        let lengthSymbols = ["8", "20", "长", "短"];
        alertFlag.isAlert = true; // 如果调用了该方法
        if (argment.indexOf("用户名") != -1) {
          alertFlag.userFlag = true;
          lengthSymbols.forEach((value) => {
            if (argment.indexOf(value) != -1) {
              alertFlag.userLengthFlag = true;
            }
          });
        }
        if (argment.indexOf("密码") != -1) {
          alertFlag.pwdFlag = true;
          lengthSymbols.forEach((value) => {
            if (argment.indexOf(value) != -1) {
              alertFlag.pwdLengthFlag = true;
            }
          });
        }
      };

      // 替换confirm()
      confirm = (argment) => {
        confirmFlag = true;
        console.log("confirm:", argment);
        return true;
      };

      
      function checkCode() {
        let errs = [];
        // 数据初始化：DOM获取、函数声明
        var userDom = document.getElementById("username");
        var pwdDom = document.getElementById("password");
        var submitDom = document.getElementById("submit");
        var resetDom = document.getElementById("reset");
        var focusDom = document.querySelector(":focus");

        function webResetFlag() {
          alertFlag.isAlert = false;
          alertFlag.userFlag = false;
          alertFlag.userLengthFlag = false;
          alertFlag.pwdFlag = false;
          alertFlag.pwdLengthFlag = false;
          confirmFlag = false;
        }

        //   缺失判定
        if (
          userDom == null ||
          pwdDom == null ||
          submitDom == null ||
          resetDom == null
        ) {
          //使用Reject则直接跳过后续校验
          let str = "缺失如下：";
          if (!userDom) {
            str += "id=username的输入框 ";
          }
          if (!pwdDom) {
            str += "id=password的输入框 ";
          }
          if (!submitDom) {
            str += "id=submit的按钮 ";
          }
          if (!resetDom) {
            str += "id=reset的按钮 ";
          }
          errs.push(str);
        }
        checkSpecialCode();
        return errs;
        function checkSpecialCode() {
          let userDom = document.getElementById("username");
          let pwdDom = document.getElementById("password");
          let submitDom = document.getElementById("submit");
          let resetDom = document.getElementById("reset");

          // 1. 检测用户名、密码均未填写
          webResetFlag();
          userDom.value = "";
          pwdDom.value = "";
          submitDom.click();
          focusDom = document.querySelector(":focus");
          if (alertFlag.userFlag && alertFlag.pwdFlag && focusDom) {
            // 检测成功
          } else if (!alertFlag.isAlert) {
            errs.push("1. 未alert提示");
          } else {
            let res = "1. ";
            if (!alertFlag.userFlag) {
              res += "用户名× ";
            } else {
              res += "用户名√ ";
            }
            if (!alertFlag.pwdFlag) {
              res += "密码× ";
            } else {
              res += "密码√ ";
            }
            if (!focusDom) {
              res += "聚焦×";
            } else {
              res += "聚焦√";
            }
            errs.push(res);
          }

          // 2. 检测用户名为空、密码为"123"
          webResetFlag();
          userDom.value = "";
          pwdDom.value = "123";
          submitDom.click();
          focusDom = document.querySelector(":focus");
          if (
            alertFlag.userFlag &&
            alertFlag.pwdFlag &&
            alertFlag.pwdLengthFlag &&
            focusDom
          ) {
            // 检测成功
          } else if (!alertFlag.isAlert) {
            errs.push("2. 未alert提示");
          } else {
            let res = "2. ";
            if (!alertFlag.userFlag) {
              res += "用户名× ";
            } else {
              res += "用户名√ ";
            }
            if (!alertFlag.pwdFlag) {
              res += "密码× ";
            } else {
              res += "密码√ ";
            }
            if (!focusDom) {
              res += "聚焦×";
            } else {
              res += "聚焦√";
            }
            errs.push(res);
          }

          // 3. 检测用户名为空、密码为"123123123"
          webResetFlag();
          userDom.value = "";
          pwdDom.value = "123123123";
          submitDom.click();
          focusDom = document.querySelector(":focus");
          if (
            alertFlag.userFlag &&
            !alertFlag.pwdFlag &&
            focusDom == userDom
          ) {
            // 检测成功
          } else if (alertFlag.isAlert == false) {
            errs.push("3. 未alert提示");
          } else {
            let res = "3. ";
            if (!alertFlag.userFlag) {
              res += "用户名× ";
            } else {
              res += "用户名√ ";
            }
            if (!focusDom || focusDom != userDom) {
              res += "聚焦×";
            } else {
              res += "聚焦√";
            }
            if (alertFlag.pwdFlag) {
              res += "密码×(多余)";
            }
            errs.push(res);
          }

          // 4. 检测用户名为空、密码长度大于20
          webResetFlag();
          userDom.value = "";
          pwdDom.value = "012345678901234567891";
          submitDom.click();
          focusDom = document.querySelector(":focus");
          if (
            alertFlag.userFlag &&
            alertFlag.pwdFlag &&
            alertFlag.pwdLengthFlag &&
            focusDom
          ) {
            // 检测成功
          } else if (alertFlag.isAlert == false) {
            errs.push("4. 未alert提示");
          } else {
            let res = "4. ";
            if (!alertFlag.userFlag) {
              res += "用户名× ";
            } else {
              res += "用户名√ ";
            }
            if (!alertFlag.pwdLengthFlag) {
              res += "密码长度× ";
            } else {
              res += "密码长度√ ";
            }
            if (!focusDom) {
              res += "聚焦×";
            } else {
              res += "聚焦√";
            }
            errs.push(res);
          }

          // 5. 检测用户名为abc、密码为空
          webResetFlag();
          userDom.value = "abc";
          pwdDom.value = "";
          submitDom.click();
          focusDom = document.querySelector(":focus");
          if (alertFlag.userLengthFlag && alertFlag.pwdFlag && focusDom) {
            // 检测成功
          } else if (alertFlag.isAlert == false) {
            errs.push("5. 未alert提示");
          } else {
            let res = "5. ";
            if (!alertFlag.userLengthFlag) {
              res += "用户名长度× ";
            } else {
              res += "用户名长度√ ";
            }
            if (!alertFlag.pwdFlag) {
              res += "密码× ";
            } else {
              res += "密码√ ";
            }
            if (!focusDom) {
              res += "聚焦×";
            } else {
              res += "聚焦√";
            }
            errs.push(res);
          }

          // 6. 检测用户名为abc、密码为“123123123”
          webResetFlag();
          userDom.value = "abc";
          pwdDom.value = "123123123";
          submitDom.click();
          focusDom = document.querySelector(":focus");
          if (
            alertFlag.userLengthFlag &&
            !alertFlag.pwdFlag &&
            focusDom == userDom
          ) {
            // 检测成功
          } else if (alertFlag.isAlert == false) {
            errs.push("6. 未alert提示");
          } else {
            let res = "6. ";
            if (!alertFlag.userLengthFlag) {
              res += "用户名长度× ";
            } else {
              res += "用户名长度√ ";
            }
            if (!focusDom || focusDom != userDom) {
              res += "聚焦×";
            } else {
              res += "聚焦√";
            }
            if (alertFlag.pwdFlag) {
              res += "密码×(多余)";
            }
                                   
            errs.push(res);
          }

          // 7. 检测用户名为abcabcabc、密码为“123”
          webResetFlag();
          userDom.value = "abcabcabc";
          pwdDom.value = "123";
          submitDom.click();
          focusDom = document.querySelector(":focus");
          if (
            alertFlag.pwdLengthFlag &&
            !alertFlag.userFlag &&
            focusDom == pwdDom
          ) {
            // 检测成功
          } else if (alertFlag.isAlert == false) {
            errs.push("7. 未alert提示");
          } else {
            let res = "7. ";
            if (!alertFlag.pwdLengthFlag) {
              res += "密码长度× ";
            } else {
              res += "密码长度√ ";
            }
            if (!focusDom || focusDom != pwdDom) {
              res += "聚焦×";
            } else {
              res += "聚焦√";
            }
            if (alertFlag.userFlag) {
              res += "用户名×(多余)";
            }
            errs.push(res);
          }

          // 8. 检测用户名为abcabcabc、密码为“123123123”
          webResetFlag();
          userDom.value = "abcabcabc";
          pwdDom.value = "123123123";
          submitDom.click();
          if (
            alertFlag.isAlert &&
            !alertFlag.userFlag &&
            !alertFlag.pwdFlag
          ) {
            // 检测成功
          } else if (alertFlag.isAlert == false) {
            // 检测失败
          } else {
            errs.push("8. 该成功测试 提示多余");
          }

          // 9. 检测用户名为abcabcabc、密码长度大于20
          webResetFlag();
          userDom.value = "abcabcabc";
          pwdDom.value = "012345678901234567891";
          submitDom.click();
          focusDom = document.querySelector(":focus");
          if (
            alertFlag.pwdFlag &&
            alertFlag.pwdLengthFlag &&
            focusDom == pwdDom
          ) {
            // 检测成功
          } else if (alertFlag.isAlert == false) {
            errs.push("9. 未alert提示");
          } else {
            let res = "9. ";
            if (!alertFlag.pwdLengthFlag) {
              res += "密码长度× ";
            } else {
              res += "密码长度√ ";
            }
            if (!focusDom || focusDom != pwdDom) {
              res += "聚焦×";
            } else {
              res += "聚焦√";
            }
            errs.push(res);
          }

          // 10. 检测用户名为abcabcabc、密码为“123123123”、重置
          webResetFlag();
          userDom.value = "abcabcabc";
          pwdDom.value = "123123123";
          resetDom.click();
          if (confirmFlag && userDom.value == "" && pwdDom.value == "") {
            // 检测成功
          } else if (confirmFlag == false) {
            errs.push("10. 未进行confirm提示");
          } else if (userDom.value.length > 0 || pwdDom.value.length > 0) {
            errs.push("10. 未重置用户名密码内容");
          } else {
            errs.push("10. 其他错误");
          }
        }
      }
      // console.log(checkCode());
      return checkCode();
    """)
    errs.extend(js_err)

    driver.quit()
    return errs
