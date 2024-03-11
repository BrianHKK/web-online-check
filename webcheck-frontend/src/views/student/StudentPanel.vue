<!-- eslint-disable vue/multi-word-component-names -->
<!-- eslint-disable vue/no-deprecated-v-bind-sync -->
<!-- eslint-disable vue/no-multiple-template-root -->
<template>
  <el-row class="tac" :gutter="20">
    <el-col class="side-bar" :span="3">
      <el-menu default-active="list" class="el-menu-vertical" :router="true">
        <el-menu-item index="/stu/list" id="doc-list">
          <template #title>
            <el-icon>
              <Document />
            </el-icon>
            <span>已提交列表</span>
          </template>
        </el-menu-item>
        <el-menu-item index="/stu/imgs">
          <template #title>
            <el-icon>
              <Picture />
            </el-icon>
            <span>参考图片链接</span>
          </template>
        </el-menu-item>

        <el-menu-item index="/stu/require">
          <template #title>
            <el-icon>
              <Document />
            </el-icon>
            <span>实验检查项</span>
          </template>
        </el-menu-item>

        <el-menu-item index="/stu/answer" id="answer-item">
          <template #title>
            <el-icon>
              <List />
            </el-icon>
            <span>实验提交</span>
          </template>
        </el-menu-item>

        <el-menu-item index="/stu/paper" :disabled="!this.paperFlag">
          <template #title>
            <el-icon>
              <List />
            </el-icon>
            <span>试卷提交</span>
          </template>
        </el-menu-item>

        <el-menu-item index="/stu/task" :disabled="!this.taskFlag">
          <template #title>
            <el-icon>
              <List />
            </el-icon>
            <span>大作业提交</span>
          </template>
        </el-menu-item>
      </el-menu>
    </el-col>
    <el-col :span="21">
      <!-- HTML ICON -->
      <el-badge value="HTML" class="item">
        <el-button
          type="info"
          class="fix-button"
          @click="dialogVisible = true"
          circle
        >
          <el-icon>
            <Message />
          </el-icon>
        </el-button>
      </el-badge>

      <!-- JS ICON -->
      <el-badge value="JS" class="item-js">
        <el-button
          type="info"
          class="fix-button-js"
          :class="{ dialogShaking: dialogShaking }"
          @click="dialogVisibleJS = true"
          circle
        >
          <el-icon>
            <Message />
          </el-icon>
        </el-button>
      </el-badge>
      <router-view></router-view>
    </el-col>
  </el-row>
  <!-- 一些JS错误的代码 -->
  <div class="carousel-container">
    <el-dialog
      title="JS实验无效代码"
      :model-value="dialogVisibleJS"
      :before-close="
        () => {
          dialogVisibleJS = false;
        }
      "
      width="90%"
    >
      <el-carousel arrow="always" :interval="20000">
        <el-carousel-item
          v-for="(tip, index) in dialogJSTips"
          :key="index"
          :title="tip.title"
        >
          <h2>{{ tip.title }}</h2>
          <p v-html="tip.content"></p>
          <div class="code-box-container">
            <div
              v-if="tip.errorCode"
              class="code-box"
              :class="{ 'code-full-box': !tip.rightCode }"
            >
              <p>冲突代码</p>
              <pre><code>{{ tip.errorCode }}</code></pre>
            </div>
            <div
              v-if="tip.rightCode"
              class="code-box"
              :class="{ 'code-full-box': !tip.errorCode }"
            >
              <p>有效代码</p>
              <pre><code>{{ tip.rightCode }}</code></pre>
            </div>
          </div>
        </el-carousel-item>
      </el-carousel>
      <span class="dialog-footer">
        <el-button type="primary" @click="dialogVisibleJS = false"
          >确 定</el-button
        >
      </span>
    </el-dialog>
  </div>
  <!-- 一些无法展示效果的案例 -->

  <div class="carousel-container">
    <el-dialog
      title="一些无法展示效果的案例（网站限制）"
      :model-value="dialogVisible"
      :before-close="
        () => {
          dialogVisible = false;
        }
      "
      width="90%"
    >
      <el-carousel arrow="always" :interval="20000">
        <el-carousel-item
          v-for="(tip, index) in dialogTips"
          :key="index"
          :title="tip.title"
        >
          <h2>{{ tip.title }}</h2>
          <p>{{ tip.content }}</p>
          <div class="code-box-container">
            <div class="code-box">
              <p v-if="tip.errorCode">网站的无效代码</p>
              <pre v-if="tip.errorCode"><code>{{ tip.errorCode }}</code></pre>
            </div>
            <div class="code-box">
              <p v-if="tip.rightCode">有效代码</p>
              <pre v-if="tip.rightCode"><code>{{ tip.rightCode }}</code></pre>
            </div>
          </div>
        </el-carousel-item>
      </el-carousel>
      <template #footer>
        <el-button type="primary" @click="dialogVisible = false"
          >确 定</el-button
        >
        <span class="dialog-footer"></span>
      </template>
    </el-dialog>
  </div>
</template>
<script>
import { computed, reactive, watch } from "vue";
import { Encrypt } from "@/utils/Encrypt";
import { useRouter } from "vue-router";
import { useStore } from "vuex";
import instance from "@/api/instance/javaserver";

export default {
  name: "StudentPanel",
  data() {
    return {
      timer: null,
      dialogShaking: false,
      dialogVisible: false,
      paperFlag: null,
      taskFlag: null,
      dialogTips: [
        // {
        //   title: "div选择器的问题",
        //   content:
        //     "因为预览的HTML结构最外层套了两层的div，所以为了避免影响外部div的样式。尽量减少使用div标签选择器",
        //   errorCode:
        //     '<style>\n\tdiv{\n\t\t...\n\t}\n</style>\n\n<div class="box"></div>',
        //   rightCode:
        //     '<style>\n\t.box{\n\t\t...\n\t}\n</style>\n\n<div class="box"></div>',
        // },
        {
          title: "body标签的行内样式",
          content: "不要把body的样式写在body标签内，可以考虑写在内部样式表内。",
          errorCode: '<body bgcolor="#123456"></body>',
          rightCode: `<style>\n\tbody{\n\t\tbackground-color:#123456;\n\t}\n</style>`,
        },
        {
          title: "内部样式表的大小写问题",
          content:
            "如果内部样式表和HTML标签大小写不匹配，也会没有效果。HTML可以全用小写字母和字符“-”",
          errorCode:
            '<style>\n\t#hello{\n\t\t...\n\t}\n</style>\n\n<p id="#Hello"></p>',
          rightCode:
            '<style>\n\t#hello-box{\n\t\t...\n\t}\n</style>\n\n<p id="#hello-box"></p>',
        },
        {
          title: "纯文本外嵌标签",
          content:
            "部分校验通过文本节点定位元素，若为纯文本（无标签），则会出现定位失误。推荐外嵌一层标签节点，如<span>",
          errorCode:
            "<body>\n\t 文本块1 <input/> \n\t 文本块2\n\t\t...\n\t}\n</body>",
          rightCode:
            "<body>\n\t<span>文本块1</span> <input/> \n\t<span>文本块2</span>...\n\t\t...\n\t}\n</body>",
        },
      ],
      dialogVisibleJS: false,
      dialogJSTips: [
        {
          title: "校验失败特例——禁止页面刷新",
          content:
            "禁止使用页面刷新的API进行页面刷新，否则会卡住校验。<br>同理，如果设置HTML的表单元素提交，也要注意禁止页面刷新，确保submit最终return false。<br>",
          errorCode:
            '// 禁止使用\nwindow.location.reload()\n//确保submit函数最终返回false，禁止跳转\n<form onsubmit="return false;">',
        },
        {
          title: "绑定DOM事件（一）",
          content: "给DOM绑定事件时：推荐直接在JS中增加事件监听器。<br>",
          rightCode:
            '// 方式1\ndom.addEventListener("click",function(){...})\n// 方式2\ndom.onclick = function(){...} \n',
        },
        {
          title: "绑定DOM事件（二）",
          content:
            "给DOM绑定事件时：不推荐在HTML标签上声明onclick。<br>如果采取该方式，需要<b>额外将函数xxx手动挂载到window对象上</b>。 ",
          errorCode: '<button onclick="xxx"></button>',
          rightCode:
            '// 方式3\n<button onclick = "xxx()"></button>\nJS部分:\nfunction xxx(){...}\nwindow.xxx = xxx;\n',
        },
        // {
        //   title: "变量声明",
        //   content:
        //     "网站提交的代码中，JS变量需声明（var、let、const），若不声明而直接使用，本地虽然可以，但网站会报错。",
        //   errorCode: "count = 1 ;\nfor(i=0;i<10;i++){\n\t...\n}",
        //   rightCode: "var count = 1 ; \nfor(var i=0;i<10;i++){\n\t...\n}",
        // },
        // {
        //   title: "增加分号",
        //   content:
        //     "网站提交的代码中，JS语句需增加分号，若不增加，本地虽然可以，但网站<b>可能</b>会报错。（<b>在代码不换行的情况下</b>）",
        //   errorCode: "var count = 1 \ncount ++",
        //   rightCode: "var count = 1 ; \ncount ++;",
        // },
      ],
    };
  },
  computed: {
    account() {
      return this.$store.state.account;
    },
  },
  setup() {
    const router = useRouter();

    const state = reactive({
      account: null,
    });

    const storage = sessionStorage.getItem("web-account");
    if (storage == null) {
      router.push("/login");
    } else {
      const obj = JSON.parse(Encrypt.decrypt(storage));
      if (storage == null || obj.username == null || obj.userId == null) {
        // 在 Vue 3 中，使用 router 时需要使用 `useRouter()` 方法来获取 router 对象
        router.push("/login");
      } else {
        // 在 Vue 3 中，使用 store 时需要使用 `useStore()` 方法来获取 store 对象
        const store = useStore();
        store.dispatch("handleLogin", obj);
      }
    }
    // 使用 `watch` 来监听 `state.account` 的变化
    watch(
      () => state.account,
      (newValue, oldValue) => {
        console.log(`account changed from ${oldValue} to ${newValue}`);
      }
    );

    // 使用 `computed` 来计算状态
    const message = computed(() => `Hello, ${state.account}!`);

    return {
      state,
      message,
    };
  },
  // beforeMount() {
  //   if (this.account === null || this.account === undefined) {
  //     let storage = sessionStorage.getItem("web-account");
  //     let obj = JSON.parse(window.decodeURIComponent(window.atob(storage)));
  //     if (storage == null || obj.username == null || obj.userId == null) {
  //       console.log("login!!!!!")
  //       this.$router.push("/login");
  //     } else {
  //       console.log("dispacth!!!!!")
  //       this.$store.dispatch("handleLogin", obj);
  //     }
  //   }
  // },
  created() {
    instance.get("/function/selectAll").then((res) => {
      this.paperFlag = res.data[1].enable;
      this.taskFlag = res.data[2].enable;
    });
  },
  mounted() {
    // eslint-disable-next-line no-undef
    try {
      const driver = new Driver({
        allowClose: false, // 禁止点击外部关闭
        doneBtnText: "完成", // 完成按钮标题
        stageBackground: "#fff", // 引导对话的背景色
        closeBtnText: "关闭", // 关闭按钮标题
        animate: true,
        nextBtnText: "下一步", // 下一步按钮标题
        prevBtnText: "上一步", // 上一步按钮标题
      });
         // 定义步骤
      driver.defineSteps([
        {
          element: "#answer-item",
          popover: {
            className: "first-step-popover-class",
            title: "HTML模板获取",
            description: "本周实验的HTML模板需先选择最新的实验获取",
            position: "right",
          },
        },
        {
          element: "#doc-list",
          popover: {
            title: "代码复查",
            description: "提交HTML内容后务必返回此处-点击查看效果阅览",
            position: "right",
          },
        },
        {
          element: ".header .username",
          popover: {
            title: "个人信息",
            description: "点击名字可以修改自己的密码",
            position: "left",
          },
        },
      ]);
      let guide = window.localStorage.getItem("web-guide");
      this.timer = setTimeout(() => {
        // 开始引导
        if (guide == null) {
          guide = {};
          guide.main = "true";
          window.localStorage.setItem("web-guide", JSON.stringify(guide));
          driver.start();
        } else if (JSON.parse(guide).main == null) {
          let newGuide = JSON.parse(guide);
          // console.log(newGuide)
          newGuide["main"] = "true";
          // newGuide.defineProperty('main', 'true')
          window.localStorage.setItem("web-guide", JSON.stringify(newGuide));
          driver.start();
          if (JSON.parse(guide).js == null) {
            let newGuide = JSON.parse(guide);
            newGuide["js"] = "true";
            window.localStorage.setItem("web-guide", JSON.stringify(newGuide));
            this.dialogShaking = true;
          }
        } else {
          if (JSON.parse(guide).js == null) {
            let newGuide = JSON.parse(guide);
            newGuide["js"] = "true";
            window.localStorage.setItem("web-guide", JSON.stringify(newGuide));
            this.dialogShaking = true;
          }
        }
      }, 500);
    } catch (e) {
      console.log(e);
    }
  },
  methods: {},
  beforeUnmount() {
    if (this.timer != null) {
      clearTimeout(this.timer);
    }
    this.timer = null;
  },
};
</script>
<style scoped>
.tac {
  width: 100%;
}
.side-bar {
  margin: -20px 0;
}
.container {
  width: 100%;
}

.container:deep(.side-bar) {
  height: 100%;
}

/* 弹窗示例 */
.carousel-container {
  width: 85%;
  text-align: center;
  margin: 0 auto;
}

.html-text-box:deep(.el-textarea__inner) {
  height: 400px;
}

.code-box-container {
  display: flex;
  width: 80%;
  margin: 0 auto;
  justify-content: space-between;
  text-align: left;
}

.code-box {
  width: 45%;
}

.code-full-box {
  width: 90%;
  margin: 0 auto;
}

.item,
.item-js {
  width: 50px;
  height: 50px;
  z-index: 20;
  /* animation: put-aside 1s ;
  animation-fill-mode: forwards;
  transition: all 15s; */
}

.item {
  position: fixed;
  right: 60px;
  bottom: 110px;
}

.item-js {
  position: fixed;
  right: 60px;
  bottom: 190px;
}

.item:deep(.el-badge__content),
.item-js:deep(.el-badge__content) {
  z-index: 20;
}

/* 编辑增加按钮 */
.fix-button-js {
  position: fixed;
  width: 60px;
  height: 60px;
  font-size: 36px;
  right: 50px;
  bottom: 180px;
  z-index: 10;
}

.dialogShaking {
  animation: bounce-down 1s 0.15s linear 20;
}

@keyframes shake {
  10% {
    transform: rotate(15deg);
  }

  20% {
    transform: rotate(-10deg);
  }

  30% {
    transform: rotate(5deg);
  }

  40% {
    transform: rotate(-5deg);
  }

  50%,
  100% {
    transform: rotate(0deg);
  }
}

@keyframes bounce-down {
  25% {
    transform: translateY(-6px);
  }

  50%,
  100% {
    transform: translateY(0);
  }

  75% {
    transform: translateY(6px);
  }
}

.el-menu-vertical {
  /* height: 90.5vh; */
  box-shadow: rgba(0, 0, 0, 0.24) 5px 0 8px -5px;
}
</style>
