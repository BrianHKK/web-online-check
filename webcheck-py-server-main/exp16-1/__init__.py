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
实验16.1 手机通讯录管理器（localStorage）检查项
"""


def get_check_num():
    return 20


def check(html, options=None):
    errs = []

    script_list = checkJsmodule.get_html_script_list(html)
    new_html_code = checkJsmodule.filterHtml(html, script_list)

    # 转义处理
    for i in range(len(script_list)):
        text = script_list[i]
        # 去掉双引号
        pattern = r'"[^"//]*"'  # 匹配引号内部的内容的正则表达式模式,需要排除JS代码文本正则表达式形式内部的引号。
        # pattern = r'(?<=[^\\])"[^"]*"' # version2
        result = re.findall(pattern, text)  # 使用findall方法进行匹配
        print("找到的双引号")
        for res in result:
            tmp = res.replace("\n", "\\n")
            text = text.replace(res, tmp)
            print(r"" + tmp)

        # 单引号
        pattern = r"'[^'//]*'"  # 匹配引号内部的内容的正则表达式模式
        result = re.findall(pattern, text)  # 使用findall方法进行匹配
        # print(result)
        for res in result:
            tmp = res.replace("\n", "\\n")
            text = text.replace(res, tmp)
        script_list[i] = text

    # new_html_code = checkJsmodule.filterHtml(new_html_code, script_list)
    # print(r"" + new_html_code)

    driver = checkmodule.initDriver(new_html_code)
    # driver = checkmodule.initDriver(html)

    driver.set_window_size(1024, 768)

    # 等待页面渲染完成,检查页面标题
    errs.extend(checkmodule.checkTitle(driver, "手机通讯录管理器"))

    # 检查页面文字，防止使用HTML
    # if "1105" in driver.page_source:
    #     print("未执行js，仍有数据")
    #     errs.append("需使用JS渲染数据，而非HTML")

    # 增加全局变量声明
    # script_list.append("""
    #         ;
    #         if(window.handleAdd == null){
    #             window.handleAdd = handleAdd;
    #         }
    #         if(window.handleSearch == null){
    #             window.handleSearch = handleSearch;
    #         }
    #         if(window.handleDelete == null){
    #             window.handleDelete = handleDelete;
    #         }
    #         if(window.handleReset == null){
    #             window.handleReset = handleReset;
    #         }
    # """)

    # 执行学生的JS代码
    for script in script_list:
        print("--------")
        # script = repr(script)
        # filter_script = script.replace("\n","\\n")
        script = "try{" + script + "}catch(e){return e;}"
        print(f"执行学生JS代码：\n{script}")
        js_err = driver.execute_script(script)

    # time.sleep(3)
    # print("执行校验代码")
    # input("-----")
    driver.set_script_timeout(30)  # 设置30秒超时时间
    # 检查页面内容
    js_err = driver.execute_script(r"""
    
const checkFunc = async () => {
  let errs = [];  // 定义结果数组
  // 检查特定实现的特定代码
  async function checkSpecialCode() {
    console.log("checkSpecial Code2") // √
    // 数据初始化：DOM获取、函数声明
    nameDom = document.getElementById("name");
    phoneDom = document.getElementById("phone");
    contentDom = document.getElementById("content");
    // 添加、查询、删除、重置 按钮
    btns = document.querySelectorAll('input[type="button"]');
    let addDom = btns[0];
    let searchDom = btns[1];
    let deleteDom = btns[2];
    let resetDom = btns[3];
    confirm = (args) => {
      confirmFlag = true;
      return true;
    };
    // 1. 显示上次操作后的通讯录情况
    let continueFlag = true;
    removeKey("phone13800000000");
    removeKey("phone13700000000");
    removeKey("13800000000");
    removeKey("13700000000");
    removeKey("王五");
    removeKey("张三");
    removeKey("李四");
    removeKey('15811111111')
    nameDom.value = "艾前端";
    await webDelayTime(500);

    phoneDom.value = "15811111111";
    await webDelayTime(500);

    addDom.click();
    continueFlag = false;
    await webDelayTime(500);
    return [];

    function removeKey(key) {
      window.localStorage.removeItem(key);
    }
  }

  // 一些变量判定
  var confirmFlag = false;
  var evalFlag = false;
  var alertFlag = {
    isAlert: false,
    nameFlag: false,
    phoneFlag: false,
    specialFlag: false,
    deleteFlag: false,
  };

  function webResetFlag() {
    alertFlag.isAlert = false;
    alertFlag.nameFlag = false;
    alertFlag.phoneFlag = false;
    alertFlag.specialFlag = false;
    alertFlag.deleteFlag = false;
    confirmFlag = false;
    evalFlag = false;
  }

  // 数据初始化：DOM获取
  let nameDom = document.getElementById("name");
  let phoneDom = document.getElementById("phone");
  let contentDom = document.getElementById("content");
  // 添加、查询、删除、重置 按钮
  let btns = document.querySelectorAll('input[type="button"]');

  let oldAlert = alert;
  let oldConfirm = confirm;

  if (!nameDom || !phoneDom || !contentDom || btns.length != 4) {
    //使用Reject则直接跳过后续校验
    // oldAlert("无法找到检测对象，请检查是否改动模板ID及按钮元素！\n" +
    //     "确保姓名输入框id=name、电话输入框id=phone、通讯录内容区域id=content、4个type=button的按钮");
    let str = "";
    if (!nameDom) {
      str += "id为name的输入框\n";
    }
    if (!phoneDom) {
      str += "id为phone的输入框\n";
    }
    if (!contentDom) {
      str += "id为content的显示区\n";
    }
    if (btns.length != 4) {
      str += "4个type=button的input标签\n";
    }

    // WebReject('模板被修改：找不到检测的对象');
    errs.push("缺失如下:\n" + str);
    return errs;
  }

  // 防止有人改innerHTML、有人改value
  // Object.defineProperty(contentDom, 'value', {
  //     get: function () {
  //         return this._value;
  //     },
  //     set: function (newValue) {
  //         // 同步修改innerHTML
  //         this.innerHTML = newValue;
  //         // 设置内部值
  //         this._value = newValue;
  //     }
  // });
    // 保存原始的 setter 方法
    try{
      var originalSetter = Object.getOwnPropertyDescriptor(HTMLTextAreaElement.prototype, 'value').set;
      // 重写 setter 方法
      Object.defineProperty(HTMLTextAreaElement.prototype, 'value', {
          set: function (newValue) {
              // 同步修改 innerHTML
              this.innerHTML = newValue;
              // 调用原始的 setter 方法
              originalSetter.call(this, newValue);
          }
      });                                   
    }catch(e){
      console.log(e);
    }
                                   

  Object.defineProperty(contentDom, "textContent", {
    get() {
      console.log("get textContent");
      return contentDom.innerHTML;
    },
    set(val) {
      console.log("update textContent");
      contentDom.innerHTML = val;
    },
  });

  // 替换confirm()
  confirm = (args) => {
    confirmFlag = true;
    return false;
  };

  async function webDelayTime() {
    return new Promise((resolve, reject) => {
      setTimeout(() => {
        resolve();
      }, 50);
    });
  }

  try {
    alert = function (args) {
      console.log("alert:", args);
    };
    confirm = function (args) {
      return true;
    };
    btns[0].click();
    btns[1].click();
    // 清除之前的数据
    nameDom.value = "王五";
    btns[2].click();
    nameDom.value = "张三";
    btns[2].click();
    nameDom.value = "?q=%20";
    btns[2].click();
    // btns[2].click();
    // btns[3].click();
  } catch (e) {
    // oldAlert("模拟点击按钮 出现异常、请检查按钮的事件绑定是否符合要求！")
    // WebReject('模拟点击按钮 出现异常');
    errs.push("模拟点击按钮 出现异常");
    return errs;
  }
  await checkSpecialCode();
  window.location.reload();

  console.log(errs);
  return errs;
};
return await checkFunc();
    """)
    errs.extend(js_err)

    # 第一段
    # input("第一段校验结束")

    driver.execute_script("window.location.reload();")

    # 重新注入代码
    driver.execute_script(f"""
        document.write(`{new_html_code}`);
        document.write(`<meta name="referrer" content="no-referrer">`);
    """)
    # 执行学生的JS代码
    for script in script_list:
        print("--------")
        script = "try{" + script + "}catch(e){return e;}"
        js_err = driver.execute_script(script)
        if js_err:
            print("执行报错：", js_err)
            # input("------")

    # input("开始执行第二段代码。")
    time.sleep(1)
    js_err = driver.execute_script(r"""

const checkSpecialCode = async () => {
  let errs = []; // 定义结果数组
  // 检查特定实现的特定代码
  async function checkSpecialCode2() {
    console.log("checkSpecial Code2"); // √
    // 数据初始化：DOM获取、函数声明
    nameDom = document.getElementById("name");
    phoneDom = document.getElementById("phone");
    contentDom = document.getElementById("content");
    // 添加、查询、删除、重置 按钮
    btns = document.querySelectorAll('input[type="button"]');
    let addDom = btns[0];
    let searchDom = btns[1];
    let deleteDom = btns[2];
    let resetDom = btns[3];
    await webDelayTime();
    if (contentDom.innerHTML.indexOf("艾前端") == -1 && contentDom.value.indexOf("艾前端") == -1) {
      errs.push("1. 未展示上次通讯录情况：" + contentDom.innerHTML);
      alert(contentDom.innerHTML);
      console.log(contentDom.value);
      console.log(contentDom);
    }
                                   
    // 数据库校验阶段的函数劫持
    // 替换 原生API alert()
    alert = (args) => {
      alertFlag.isAlert = true;
      if (args.indexOf("姓名") != -1) {
        alertFlag.nameFlag = true;
      }
      if (args.indexOf("电话") != -1) {
        alertFlag.phoneFlag = true;
      }
      if (args.indexOf("特殊字符") != -1) {
        alertFlag.specialFlag = true;
      }
      if (args.indexOf("删除失败") != -1) {
        alertFlag.deleteFlag = true;
      }
      if (args.indexOf("sth") != -1) {
        evalFlag = true;
      }
    };
    confirm = (argment) => {
      confirmFlag = true;
      return true;
    };

    await operateDom();
    async function operateDom() {
      // console.log("开始模拟实验操作");
      confirm = (argment) => {
        confirmFlag = true;
        return true;
      };

      // 2. 姓名、电话为空，点击“添加”，错误提示准确；
      webResetFlag();
      nameDom.value = "";
      phoneDom.value = "";
      addDom.click();
      if (alertFlag.nameFlag && alertFlag.phoneFlag) {
        // 检测成功
      } else if (!alertFlag.isAlert) {
        errs.push("2. 未alert提示");
      } else {
        let res = "2. ";
        if (!alertFlag.nameFlag) {
          res += "姓名× ";
        } else {
          res += "姓名√ ";
        }
        if (!alertFlag.phoneFlag) {
          res += "电话× ";
        } else {
          res += "电话√ ";
        }
        errs.push(res);
      }

      // 3. 姓名、电话为空，点击“查询”，展示全量通讯录内容；
      webResetFlag();
      nameDom.value = "";
      phoneDom.value = "";
      searchDom.click();
      if (contentDom.innerHTML.indexOf("艾前端") != -1) {
        // 检测成功
      } else {
        errs.push("3. 未展示全量通讯录");
      }

      // 4. 姓名、电话为空，点击“删除”，错误提示准确；
      webResetFlag();
      nameDom.value = "";
      phoneDom.value = "";
      deleteDom.click();
      if (alertFlag.isAlert) {
        // 检测成功
      } else if (alertFlag.isAlert == false) {
        errs.push("4. 条件为空删除未alert提示");
      }

      // 5. 通讯录展示区域可选择、复制，不可编辑直接修改内容
      webResetFlag();
      if (
        contentDom.disabled == true ||
        contentDom.getAttribute("disabled") == true ||
        contentDom.getAttribute("readonly") == true
      ) {
        //检测成功
      } else if (
        contentDom.outerHTML.indexOf("readonly") != -1 ||
        contentDom.outerHTML.indexOf("disabled") != -1
      ) {
        // 直接加载DOM上面，检测成功
      } else {
        errs.push("5. 通讯录展示区可直接编辑");
      }

      // 6. 姓名为“1 or 1=1”，电话为空，添加，错误提示准确；
      webResetFlag();
      nameDom.value = "    1 or 1=1    ";
      phoneDom.value = "";
      addDom.click();
      if (alertFlag.isAlert && alertFlag.phoneFlag) {
        // 检测成功
      } else if (alertFlag.isAlert == false) {
        errs.push("6. 未alert提示");
      } else {
        let res = "6. ";
        if (!alertFlag.phoneFlag) {
          res += "电话× ";
        } else {
          res += "电话√ ";
        }

        errs.push(res);
      }

      // 7. 姓名为空，电话为”<h1>1</h1>”，添加，错误提示准确；
      webResetFlag();
      nameDom.value = "";
      phoneDom.value = "<h1>1</h1>";
      addDom.click();
      let hDom = document.querySelector("h1");
      if (
        alertFlag.isAlert &&
        alertFlag.nameFlag &&
        alertFlag.phoneFlag &&
        !hDom
      ) {
        // 检测成功
      } else if (alertFlag.isAlert == false) {
        errs.push("7. 未alert提示");
      } else {
        let res = "7. ";
        if (!alertFlag.nameFlag) {
          res += "姓名× ";
        } else {
          res += "姓名√ ";
        }
        if (!alertFlag.phoneFlag) {
          res += "电话× ";
        } else {
          res += "电话√ ";
        }
        if (hDom) {
          res += "生成了h1元素";
        }
        errs.push(res);
      }

      // 8. 姓名”?q=%20”、电话“ eval(alert(”sth”);) ”，添加，错误提示准确；
      webResetFlag();
      nameDom.value = "?q=%20";
      phoneDom.value = "eval(alert('sth');)";
      addDom.click();
      if (alertFlag.isAlert && !evalFlag) {
        // 检测成功
      } else if (alertFlag.isAlert == false) {
        errs.push("8. 未alert提示");
      } else {
        let res = "8. ";
        if (!alertFlag.specialFlag) {
          res += "特殊字符提示× ";
        } else {
          res += "特殊字符提示√ ";
        }
        if (evalFlag) {
          res += "执行了eval函数 ";
        }
        errs.push(res);
      }

      confirm = (argment) => {
        confirmFlag = true;
        // that.$message({
        //     type: 'info',
        //     message: "confirm:" + argment,
        //     duration: 1000
        // })
        return true;
      };

      // 9. 姓名“张三”、电话“13800000000”，添加正常，并展示在通讯录展示区域；
      webResetFlag();
      nameDom.value = "张三";
      phoneDom.value = "13800000000";
      addDom.click();
      let p = await webDelayTime();
      if (
        contentDom.innerHTML.indexOf("张三") != -1 &&
        contentDom.innerHTML.indexOf("13800000000") != -1
      ) {
        // 检测成功
      } else {
        errs.push("9. 未检测到增加正确结果");
      }

      // 10. 姓名“张三”、电话“13700000000”，添加正常，并展示在通讯录展示区域；
      webResetFlag();
      nameDom.value = "张三";
      phoneDom.value = "13700000000";
      addDom.click();
      await webDelayTime();
      if (
        contentDom.innerHTML.indexOf("张三") != -1 &&
        contentDom.innerHTML.indexOf("13800000000") != -1 &&
        contentDom.innerHTML.indexOf("13700000000") != -1
      ) {
        // 检测成功
      } else {
        let res = "10. ";

        if (
          contentDom.innerHTML.indexOf("张三") === -1 ||
          contentDom.innerHTML.indexOf("13700000000") == -1
        ) {
          res += "未检测到增加正确结果 ";
        }
        if (contentDom.innerHTML.indexOf("13800000000") === -1) {
          res += "不支持同名不同电话";
        }
        errs.push(res);
      }

      // 11. 姓名“李四”，电话“13800000000”，添加，提示是否覆盖，确认更新旧姓名；
      webResetFlag();
      nameDom.value = "李四";
      phoneDom.value = "13800000000";
      addDom.click();
      await webDelayTime();
      if (
        contentDom.innerHTML.indexOf("张三") != -1 &&
        contentDom.innerHTML.indexOf("13800000000") != -1 &&
        contentDom.innerHTML.indexOf("13700000000") != -1
      ) {
        // 检测成功
      } else {
        let res = "11. ";
        if (
          contentDom.innerHTML.indexOf("张三") === -1 ||
          contentDom.innerHTML.indexOf("13700000000") == -1
        ) {
          res += "未检测到增加正确结果 ";
        }
        if (contentDom.innerHTML.indexOf("13800000000") === -1) {
          res += "不支持同名不同电话";
        }
        errs.push(res);
      }

      confirm = (argment) => {
        confirmFlag = true;
        // that.$message({
        //     type: 'info',
        //     message: "confirm:" + argment,
        //     duration: 1000
        // })
        return false;
      };

      //  12. 姓名“王五”，电话“13800000000”，添加，提示是否覆盖，取消则不更新姓名；
      webResetFlag();
      nameDom.value = "王五";
      phoneDom.value = "13800000000";
      addDom.click();
      await webDelayTime();
      if (
        contentDom.innerHTML.indexOf("王五") == -1 &&
        contentDom.innerHTML.indexOf("李四") != -1 &&
        contentDom.innerHTML.indexOf("13700000000") != -1
      ) {
        // 检测成功
      } else {
        let res = "12. ";
        if (contentDom.innerHTML.indexOf("王五") != -1) {
          res += "取消覆盖仍更新姓名 ";
        } else {
          res += "取消覆盖仍增加姓名";
        }
        errs.push(res);
      }

      confirm = (argment) => {
        confirmFlag = true;
        // that.$message({
        //     type: 'info',
        //     message: "confirm:" + argment,
        //     duration: 1000
        // })
        return true;
      };

      // 添加完毕后 校验localStorage
      var arrayOfKeys = Object.keys(window.localStorage); //电话号码
      let count = arrayOfKeys.length;
      for (let i = 0; i < arrayOfKeys.length; i++) {
        if (arrayOfKeys[i] == "web-account" || arrayOfKeys[i] == "web-guide1") {
          count--;
        }
      }
      if (count == 0) {
        // console.log("未使用localStorage存储数据");
        errs.unshift("0. 未检测到localStorage存储");
      }

      //  13. 姓名“王五”，电话“13800000000”，查询无内容；
      webResetFlag();
      nameDom.value = "王五";
      phoneDom.value = "13800000000";
      searchDom.click();
      await webDelayTime();
      if (contentDom.innerHTML.indexOf("王五") == -1) {
        // 检测成功
      } else {
        let res = "13. 查询出多余结果";
        errs.push(res);
      }

      //  14. 姓名“张三”，电话“13800000000”，查询无内容；
      webResetFlag();
      nameDom.value = "张三";
      phoneDom.value = "13800000000";
      searchDom.click();
      await webDelayTime();
      if (contentDom.innerHTML.indexOf("张三") == -1) {
        // 检测成功
      } else {
        let res = "14. 查询出多余结果（张三-138）";
        errs.push(res);
      }

      // 15. 姓名“李四”，电话“13800000000”，查询到对应内容；
      webResetFlag();
      nameDom.value = "李四";
      phoneDom.value = "13800000000";
      searchDom.click();
      await webDelayTime();
      if (
        contentDom.innerHTML.indexOf("李四") != -1 &&
        contentDom.innerHTML.indexOf("13800000000") != -1
      ) {
        // 检测成功
      } else {
        let res = "15. 查询不到对应结果：李四";
        errs.push(res);
      }

      // 16. 姓名“张三”，电话为空，查询到对应内容；姓名“张“，电话”1“，结果相同；
      webResetFlag();
      nameDom.value = "张三";
      phoneDom.value = "";
      searchDom.click();
      await webDelayTime();
      let beforeContent = contentDom.innerHTML;
      if (
        contentDom.innerHTML.indexOf("张三") != -1 &&
        contentDom.innerHTML.indexOf("137") != -1
      ) {
        // 检测成功
      } else {
        let res = "16. 查询不到对应结果：张三";
        errs.push(res);
      }

      webResetFlag();
      nameDom.value = "张";
      phoneDom.value = "1";
      searchDom.click();
      await webDelayTime();
      let afterContent = contentDom.innerHTML;
      if (beforeContent == afterContent) {
        // 检测成功
      } else {
        let res = "16. 两次查询结果不一致";
        errs.push(res);
      }

      // 17. 姓名为空，电话“1”，查询到对应内容；
      webResetFlag();
      nameDom.value = "";
      phoneDom.value = "1";
      searchDom.click();
      await webDelayTime();
      if (
        contentDom.innerHTML.indexOf("张三") != -1 &&
        contentDom.innerHTML.indexOf("李四") != -1
      ) {
        // 检测成功
      } else {
        let res = "17. 查询不到同时出现张三李四";
        errs.push(res);
      }

      // 18. 姓名为空，电话“1”，删除有内容项多余1项，删除失败，错误提示准确；
      webResetFlag();
      nameDom.value = "";
      phoneDom.value = "1";
      deleteDom.click();
      await webDelayTime();
      if (alertFlag.isAlert && alertFlag.deleteFlag) {
        // 检测成功
      } else if (!alertFlag.isAlert) {
        errs.push("18. 未进行alert提示");
      } else {
        let res = "18. ";
        if (!alertFlag.deleteFlag) {
          res += "未提示“删除失败”";
        }
        errs.push(res);
      }

      // 19. 姓名“李四”，电话“13800000000”，删除成功，通讯录展示区显示正常
      webResetFlag();
      nameDom.value = "李四";
      phoneDom.value = "13800000000";
      deleteDom.click();
      await webDelayTime();
      if (
        contentDom.innerHTML.indexOf("李四") == -1 &&
        contentDom.innerHTML.indexOf("13800000000") == -1
      ) {
        // 检测成功
      } else {
        let res = "19. ";
        if (!alertFlag.deleteFlag) {
          res += "展示区仍存在删除项";
        }
        errs.push(res);
      }

      // 20. 重置功能正常，能清空输入域中信息
      webResetFlag();
      nameDom.value = "李四";
      phoneDom.value = "13800000000";
      resetDom.click();
      await webDelayTime();
      // && contentDom.innerHTML.indexOf('张') == -1
      if (nameDom.value == "" && phoneDom.value == "") {
        // 检测成功
      } else {
        let res = "20. 清空:";
        if (nameDom.value != "") {
          res += "姓名× ";
        } else {
          res += "姓名√ ";
        }
        if (phoneDom.value != "") {
          res += "电话× ";
        } else {
          res += "电话√ ";
        }
        // if (contentDom.innerHTML.indexOf('张') != -1) {
        //     res += "通讯录区域× "
        // } else {
        //     res += "通讯录区域√ "
        // }
        errs.push(res);
      }
      return errs;
    }

    confirm = (argment) => {
      confirmFlag = true;
      // that.$message({
      //     type: 'info',
      //     message: "confirm:" + argment,
      //     duration: 1000
      // })
      return true;
      // return oldConfirm(argment);
    };
    function removeKey(key) {
      window.localStorage.removeItem(key);
    }
    return errs;
  }

  // 一些变量判定
  let confirmFlag = false;
  let evalFlag = false;
  let alertFlag = {
    isAlert: false,
    nameFlag: false,
    phoneFlag: false,
    specialFlag: false,
    deleteFlag: false,
  };

  function webResetFlag() {
    alertFlag.isAlert = false;
    alertFlag.nameFlag = false;
    alertFlag.phoneFlag = false;
    alertFlag.specialFlag = false;
    alertFlag.deleteFlag = false;
    confirmFlag = false;
    evalFlag = false;
  }

  // 数据初始化：DOM获取
  let nameDom = document.getElementById("name");
  let phoneDom = document.getElementById("phone");
  let contentDom = document.getElementById("content");
  // 添加、查询、删除、重置 按钮
  let btns = document.querySelectorAll('input[type="button"]');

  let oldAlert = alert;
  let oldConfirm = confirm;

  if (!nameDom || !phoneDom || !contentDom || btns.length != 4) {
    //使用Reject则直接跳过后续校验
    // oldAlert("无法找到检测对象，请检查是否改动模板ID及按钮元素！\n" +
    //     "确保姓名输入框id=name、电话输入框id=phone、通讯录内容区域id=content、4个type=button的按钮");
    let str = "";
    if (!nameDom) {
      str += "id为name的输入框\n";
    }
    if (!phoneDom) {
      str += "id为phone的输入框\n";
    }
    if (!contentDom) {
      str += "id为content的显示区\n";
    }
    if (btns.length != 4) {
      str += "4个type=button的input标签\n";
    }

    // WebReject('模板被修改：找不到检测的对象');
    errs.push("缺失如下:\n" + str);
    return errs;
  }

    // 防止有人改innerHTML、有人改value

    // 保存原始的 setter 方法
    try{
      var originalSetter = Object.getOwnPropertyDescriptor(HTMLTextAreaElement.prototype, 'value').set;
      // 重写 setter 方法
      Object.defineProperty(HTMLTextAreaElement.prototype, 'value', {
          set: function (newValue) {
              // 同步修改 innerHTML
              this.innerHTML = newValue;
              // 调用原始的 setter 方法
              originalSetter.call(this, newValue);
          }
      });                                   
    }catch(e){
      console.log(e);
    }

  Object.defineProperty(contentDom, "textContent", {
    get() {
      console.log("get textContent");
      return contentDom.innerHTML;
    },
    set(val) {
      console.log("update textContent");
      contentDom.innerHTML = val;
    },
  });

  // 替换confirm()
  confirm = (args) => {
    confirmFlag = true;
    return false;
  };

  async function webDelayTime() {
    return new Promise((resolve, reject) => {
      setTimeout(() => {
        resolve();
      }, 100);
    });
  }
  alert = function (args) {
    console.log("alert:", args);
  };
  confirm = function (args) {
    return true;
  };

  await checkSpecialCode2();

  console.log(errs);
  return errs;
};
return await checkSpecialCode();

        """)
    errs.extend(js_err)

    driver.quit()
    return errs
