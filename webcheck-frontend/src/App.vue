<template>
  <div id="app">
    <router-view></router-view>
  </div>
</template>

<script setup>
import { onBeforeMount } from "vue";

onBeforeMount(() => {
  checkDriverJS();
  checkCryptoJS();
  showMe();
});

function checkDriverJS() {
  try {
    // 校验是否CDN方式引入driver.js
    var driver = new Driver();
  } catch (error) {
    // CDN引入失败，尝试使用Gitee文件路径引入
    // 引入driver.css
    var link = document.createElement("link");
    link.rel = "stylesheet";
    link.href = "http://www.yywebsite.cn/webcheck-resource/css/driver.css";
    document.head.appendChild(link);
    // 引入driver.js
    var script = document.createElement("script");
    script.src =
      // "https://gitee.com/friendArt/web-learning/raw/master/webcheck/driver.min.js";
      "http://www.yywebsite.cn/webcheck-resource/js/driver.min.js";
      script.onload = function () {
      // CryptoJS引入成功后的回调函数
      console.log("DriverJS loaded");
    };
    document.head.appendChild(script);
  }
}
function checkCryptoJS() {
  try {
    // 校验是否CDN方式引入CryptoJS
    var encrypted = CryptoJS.MD5("test");
  } catch (error) {
    var script = document.createElement("script");
    script.src =
      // "https://gitee.com/friendArt/web-learning/raw/master/webcheck/crypto-js.min.js";
      "http://www.yywebsite.cn/webcheck-resource/js/crypto-js.min.js";
    script.onload = function () {
      // CryptoJS引入成功后的回调函数
      console.log("CryptoJS loaded");
    };
    document.head.appendChild(script);
  }
}

function showMe() {
  const author = `
                          _    _                     _    _ __     ____     __
             /\\          | |  | |                 _ | |  | |\\ \\   / /\\ \\   / /
            /  \\   _   _ | |_ | |__    ___   _ __(_)| |__| | \\ \\_/ /  \\ \\_/ /
           / /\\ \\ | | | || __|| '_ \\  / _ \\ | '__|  |  __  |  \\   /    \\   /
          / ____ \\| |_| || |_ | | | || (_) || |   _ | |  | |   | |      | |
         /_/    \\_\\\\__,_| \\__||_| |_| \\___/ |_|  (_)|_|  |_|   |_|      |_|`;
  // console.log(author)
  console.log(
    "%c如有bug请反馈给助教",
    "color: #663399; font-family: KaiTi; font-size: 24px; background-color: #f0f0f0;"
  );
}
</script>

<script>
export default {
  name: "App",
};
</script>

<style>
body {
  padding: 0;
  margin: 0;
}
#app {
  margin: 0;
  border: 0px !important;
  /* width:100%; */
  width: inherit !important;

  height: initial !important;
  margin: initial !important;
  margin-top: initial !important;
  margin-left: initial !important;
  margin-right: initial !important;
  margin-bottom: initial !important;
  padding: initial !important;
  background-color: inherit !important;
  /* min-height: 800px; */
  background: inherit !important;
  animation: none !important;
  -moz-animation: none !important;
  -webkit-animation: none !important;
  -o-animation: none !important;
  position: inherit;
  color: inherit !important;
  text-align: inherit !important;
  /* 一键哀悼 */
  /* filter: grayscale(100%); */
}

/* 通用动画 */
@keyframes put-aside {
  0% {
    transform: scale(1);
  }

  20% {
    transform: scale(1.5);
  }

  40% {
    transform: scale(0.7);
  }

  60% {
    transform: scale(1.2);
  }

  80% {
    transform: scale(0.9);
  }

  100% {
    right: 0px;
    /* transform: scale(1) translateX(70px); */
    /* background: linear-gradient(0deg, rgba(0, 3, 255, 1) 0%, rgba(2, 126, 251, 1) 100%); */
  }
}

/* 右下角编辑增加按钮 */
.fix-button {
  position: fixed;
  width: 60px;
  height: 60px;
  font-size: 36px;
  right: 50px;
  bottom: 100px;
  z-index: 10;
  transition: all 1s;
}

/* 全局的代码框区域 */
.code-box pre {
  border-radius: 0.5em;
  border: 0.3em solid hsl(0, 0%, 33%);
  box-shadow: 1px 1px 0.5em black inset;
  margin: 0.5em 0;
  overflow: auto;
  padding: 1em;
  background: hsl(0, 0%, 8%);
  max-height: 560px;
}

.code-box pre,
.code-box code,
.code-box tt {
  font-size: 12px;
  font-family: Consolas, "Liberation Mono", Courier, monospace;
}

.code-box code,
.code-box tt {
  margin: 0 0px;
  padding: 0px 0px;
  border: 1px solid #eaeaea;
  background-color: #f8f8f8;
  border-radius: 3px;
}

.code-box pre > code {
  margin: 0;
  padding: 0;
  white-space: pre;
  color: rgba(10, 223, 24, 0.86);
  font-size: 16px;
  border: none;
  background: transparent;
}

.code-box pre code,
.code-box pre tt {
  background-color: transparent;
  border: none;
}

/* 整个滚动条 */
::-webkit-scrollbar {
    /* 对应纵向滚动条的宽度 */
    width: 6px;
    /* 对应横向滚动条的宽度 */
    height: 6px;
}

/* 滚动条上的滚动滑块 */
::-webkit-scrollbar-thumb {
    background-color: #499;
    border-radius: 32px;
}

/* 滚动条轨道 */
::-webkit-scrollbar-track {
    background-color: #d2eaf0;
    border-radius: 32px;
}

</style>
