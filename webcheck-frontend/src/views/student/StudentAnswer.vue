<template>
  <el-form
    ref="AnswerFrom"
    :model="form"
    :rules="rules"
    class="login-container"
  >
    <h2>实验选择</h2>
    <div class="inline-box">
      <el-form-item prop="questionId">
        <el-select v-model="form.questionId" placeholder="请选择实验题目">
          <el-option
            v-for="item in questionList"
            :key="item.questionId"
            :label="item.title"
            :value="item.questionId"
          />
        </el-select>
      </el-form-item>
      <el-form-item class="submit-btn-box">
        <el-button type="primary" @click="handleSumbit" :loading="logining"
          >提交</el-button
        >
      </el-form-item>
    </div>
    <blockquote
      class="question-description"
      v-if="nowQuestion && nowQuestion.description"
      v-html="nowQuestion.description"
    ></blockquote>
    <div
      class="question-example-box code-box"
      v-if="
        nowQuestion && nowQuestion.example && nowQuestion.example.length > 0
      "
    >
      <el-button
        type="primary"
        class="copy-btn"
        @click="copyCode(nowQuestion.example)"
        >复制代码</el-button
      >
      <pre><code>{{ trim(nowQuestion.example) }}</code></pre>
    </div>
    <h2>提交答案</h2>
    <el-form-item prop="screenWidth" v-if="showArr.includes(form.questionId)">
      <el-input
        type="number"
        v-model="form.screenWidth"
        placeholder="期望截图宽度（单位：px）（可为空，空则取实验默认截图宽度）"
      ></el-input>
    </el-form-item>

    <el-form-item prop="content">
      <el-input
        class="html-text-box"
        type="textarea"
        v-model="form.content"
        auto-complete="off"
        resize="none"
        placeholder="在此输入html"
      ></el-input>
    </el-form-item>
  </el-form>
</template>

<script>
import axios from "axios";
export default {
  name: "StudentAnswer",
  data() {
    // 表单校验,默认的用户名，密码
    return {
      // 需要展示图片及相似度的问题id, 理应请求，但是没写，前端先写死吧。id 23、30是实验九的id
      showArr: [23, 30, 32, 35],
      logining: false,
      rules: {
        content: [
          {
            required: true,
            message: "请输入html文本",
            trigger: "blur",
          },
        ],
        questionId: [
          {
            required: true,
            message: "请选择实验题目",
            trigger: "blur",
          },
        ],
      },
      form: {
        questionId: null,
        userId: null,
        content: null,
        screenWidth: null,
      },
      questionList: [],
      // 弹窗
      // dialogVisible: false,
      // dialogTips: [
      //   {
      //     title: 'div选择器的问题',
      //     content: '因为预览的HTML结构最外层套了两层的div，所以为了避免影响外部div的样式。尽量减少使用div标签选择器',
      //     errorCode: '<style>\n\tdiv{\n\t\t...\n\t}\n</style>\n\n<div class="box"></div>',
      //     rightCode: '<style>\n\t.box{\n\t\t...\n\t}\n</style>\n\n<div class="box"></div>'
      //   },
      //   {
      //     title: 'body标签的行内样式',
      //     content: '不要把body的样式写在body标签内，可以考虑写在内部样式表内。',
      //     errorCode: '<body bgcolor="#123456"></body>',
      //     rightCode: `<style>\n\tbody{\n\t\tbackground-color:#123456;\n\t}\n</style>`
      //   },
      //   {
      //     title: '内部样式表的大小写问题',
      //     content: '如果内部样式表和HTML标签大小写不匹配，也会没有效果。HTML可以全用小写字母和字符“-”',
      //     errorCode: '<style>\n\t#hello{\n\t\t...\n\t}\n</style>\n\n<p id="#Hello"></p>',
      //     rightCode: '<style>\n\t#hello-box{\n\t\t...\n\t}\n</style>\n\n<p id="#hello-box"></p>'
      //   }
      // ],
      driver: null,
      guide: false,
    };
  },
  components: {},
  mounted() {
    this.refreshQuestionList();
  },
  methods: {
    trim(value) {
      return value.trim();
    },
    copyCode(val) {
      // 模拟 输入框
      var cInput = document.createElement("textarea");
      cInput.value = val;
      document.body.appendChild(cInput);
      cInput.select(); // 选取文本框内容
      document.execCommand("copy");
      this.$message({
        type: "success",
        message: "复制成功",
      });
      // 复制成功后再将构造的标签 移除
      document.body.removeChild(cInput);
    },
    refreshQuestionList() {
      let show = 1; // 学生端仅展示可展示的内容
      axios({
        url: "/question/getlist",
        method: "get",
        params: {
          show: show, // show为传入的参数值，可以是1、0或空
        },
      })
        .then((res) => {
          this.questionList = res.data;
        })
        .catch((err) => {
          console.log("search question: ", err);
        });
    },
    handleSumbit() {
      if (this.form.screenWidth && this.form.screenWidth <= 300) {
        this.$message({
          type: "error",
          message: "截图宽度设置过低",
          showClose: true,
        });
        return;
      }

      this.$refs.AnswerFrom.validate((valid) => {
        if (valid) {
          this.checkUser()
            .then((res) => {
              if (res.data === "OK") {
                this.form.userId = this.account.userId;
                this.post();
              } else {
                this.$message({
                  type: "error",
                  message: "登录状态异常",
                  showClose: true,
                });
              }
            })
            .catch(() => {
              this.$message({
                type: "error",
                message: "未处于正确的登录状态，请重新登录",
                showClose: true,
              });
            });
        } else {
          return false;
        }
      });
    },
    checkUser() {
      return axios({
        url: "/user/check",
        method: "post",
        transformRequest: [
          () => {
            var oMyForm = new FormData();
            oMyForm.append("userId", this.account.userId);
            // eslint-disable-next-line no-undef
            oMyForm.append(
              "password",
              CryptoJS.MD5(this.account.password).toString()
            );
            return oMyForm;
          },
        ],
      });
    },
    async post() {
      console.log("post:", this.form);
      let res = await axios({
        url: "/answer/post",
        method: "post",
        transformRequest: [
          () => {
            var oMyForm = new FormData();
            oMyForm.append("userId", this.account.userId);
            oMyForm.append("questionId", this.form.questionId);
            oMyForm.append("content", this.form.content);
            if (this.form.screenWidth && this.form.screenWidth > 300) {
              oMyForm.append("screenWidth", this.form.screenWidth);
            }
            return oMyForm;
          },
        ],
      });
      if (res.data === "OK") {
        this.$message({
          type: "success",
          message: "提交成功",
          showClose: true,
        });
        // window.open(url, '_blank')
      } else {
        this.$message({
          type: "error",
          message: "提交失败",
          showClose: true,
        });
      }
      // .then((res) => {

      // })
      // .catch(() => {

      // });
    },

    initDriver() {
      setTimeout(() => {
        // eslint-disable-next-line no-undef
        this.driver = new Driver({
          allowClose: false, // 禁止点击外部关闭
          doneBtnText: "完成", // 完成按钮标题
          closeBtnText: "关闭", // 关闭按钮标题
          stageBackground: "#fff", // 引导对话的背景色
          animate: true,
          nextBtnText: "下一步", // 下一步按钮标题
          prevBtnText: "上一步", // 上一步按钮标题
        });
        // 定义步骤
        this.driver.defineSteps([
          {
            element: ".question-example-box",
            popover: {
              title: "请使用HTML模板！",
              description:
                "注意：实验需使用提供的HTML模板，为了正确的校验结果，请不要修改其中的HTML结构。",
              position: "top-center",
            },
          },
          {
            element: ".html-text-box",
            popover: {
              title: "代码输入",
              description: "底下提交HTML内容",
              position: "top-center",
            },
          },
          {
            element: ".submit-btn-box",
            popover: {
              title: "提交",
              description: "别忘记了提交按钮还在上面",
              position: "left",
            },
          },
        ]);
        this.startGuide();
      }, 500);
    },
    startGuide() {
      setTimeout(() => {
        this.driver.start();
      }, 500);
    },
  },
  computed: {
    account() {
      return this.$store.state.account;
    },
    // 当前选中的问题
    nowQuestion() {
      for (let i = 0; i < this.questionList.length; i++) {
        if (this.questionList[i].questionId === this.form.questionId) {
          if (
            this.questionList[i].example != null &&
            this.questionList[i].example != ""
          ) {
            let guide = window.localStorage.getItem("web-guide");
            // 开始引导
            if (guide == null) {
              guide = {
                answer: "true",
              };
              window.localStorage.setItem("web-guide", JSON.stringify(guide));
              this.initDriver();
            } else if (JSON.parse(guide).answer == null) {
              let newGuide = JSON.parse(guide);
              newGuide["answer"] = "true";
              // newGuide.defineProperty('answer', 'true')
              window.localStorage.setItem(
                "web-guide",
                JSON.stringify(newGuide)
              );
              this.initDriver();
            }
          }
          return this.questionList[i];
        }
      }
      return null;
    },
  },
};
</script>

<style scoped>
body {
  background: aquamarine;
}

h2,
h3 {
  margin: 18px 0;
}

.login-container {
  width: 70%;
  min-width: 300px;
  text-align: center;
  margin: 0 auto;
}

.html-text-box {
  width: 100%;
  min-width: 300px;
  min-height: 300px;
}

.html-text-box:deep(.el-textarea__inner) {
  height: 400px;
}

.inline-box {
  width: 100%;
  display: flex;
  justify-content: center;
  align-items: center;
}

.submit-btn-box {
  margin-left: 30px;
}

/* .fix-button {

} */

/* blockquote */

blockquote ul,
blockquote ol {
  margin-left: 0;
}

blockquote {
  border-color: #bababa;
  text-align: justify;
}

blockquote:before,
blockquote:after {
  content: "";
  content: none;
}

/*代码块*/
pre code {
  font-family: Consolas, Inconsolata, Courier, monospace;
  border-radius: 0px;
  text-align: left;
}

blockquote {
  /*引用块*/
  display: block;
  padding: 15px 1rem;
  font-size: 0.9em;
  padding-right: 15px;
  margin: 1em 0;

  /*更改默认值*/
  color: #000000;
  border-left: 5px solid rgb(239, 112, 96);
  background: #efebe9;

  overflow: auto;
  word-wrap: normal;
  word-break: normal;
}

blockquote p {
  margin: 0px;
}

/* code */
/* =======================================*/
.question-example-box {
  position: relative;
  width: 100%;
  text-align: initial;
}

.copy-btn {
  position: absolute;
  right: 0px;
  top: 0px;
}
</style>
