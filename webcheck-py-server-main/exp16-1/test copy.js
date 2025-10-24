const func = async () => {
  let errs = []; // 定义结果数组
  // 检查特定实现的特定代码
  async function checkSpecialCode() {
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

    // 1. 显示上次操作后的通讯录情况
    let continueFlag = true;
    removeKey("phone13800000000");
    removeKey("phone13700000000");
    removeKey("13800000000");
    removeKey("13700000000");
    removeKey("王五");
    removeKey("张三");
    removeKey("李四");
    // removeKey('15811111111')
    nameDom.value = "艾前端";
    phoneDom.value = "15811111111";
    addDom.click();
    continueFlag = false;
    // await webDelayTime();
    // let r = await setTimeout(() => {
    //   return 1;
    // }, 50);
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
  var nameDom = document.getElementById("name");
  var phoneDom = document.getElementById("phone");
  var contentDom = document.getElementById("content");
  // 添加、查询、删除、重置 按钮
  var btns = document.querySelectorAll('input[type="button"]');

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
  Object.defineProperty(contentDom, "value", {
    get() {
      console.log("get value");
      return contentDom.innerHTML;
    },
    set(val) {
      console.log("update value");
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
  // window.location.reload();
  // 获取当前页码的全部代码，包括script以及html
  let allCode = document.documentElement.outerHTML;
  console.log(allCode);
  document.write(allCode);

  console.log(errs);
  return errs;
};
var a = await func();
