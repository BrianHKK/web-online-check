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
    if (
      contentDom.innerHTML.indexOf("艾前端") == -1 &&
      contentDom.value.indexOf("艾前端") == -1
    ) {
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
  console.log("属性劫持：", contentDom);
  // 防止有人改innerHTML、有人改value
  Object.defineProperty(contentDom, "value", {
    get() {
      console.log("get value");
      return contentDom.innerHTML;
    },
    set(val) {
      console.log("update value", val);
      contentDom.innerHTML = val;
    },
  });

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
      }, 1000);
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
