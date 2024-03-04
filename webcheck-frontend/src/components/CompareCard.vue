<template>
  <div>
    <!--
      <td>原内容</td>
      <td v-text="content"></td>
      <td>过滤的HTML</td>
      <td ref="b" v-text="answerText"></td>
     -->
    <table class="comp-card">
      <!-- 卡片头 -->
      <tr class="table-header">
        <!-- 如果有示例 ==> 是JS的实验 -->
        <td v-if="question.example != null && question.example.length > 0" class="td-text">
          <el-popover placement="bottom-start" title="JS代码" width="500" trigger="hover" :content="filterJS(content)">
            <template #reference>
              <span>JS校验结果(悬浮查看代码)</span>
            </template>
          </el-popover>
        </td>
        <!-- 如果HTML的实验 -->
        <td v-else class="td-text">
          <a @click="dialogVisiable = true" style="text-decoration: underline; cursor: pointer">比对结果</a>
        </td>
        <!-- 朝令夕改的要求，之前还说要一个参考的对比，现在又说不要了，离大谱 -->
        <!-- <td class="td-pic" :class="{ 'td-none-js': visitType == 1 && compareSetting.compareShowFlag == false }">
          {{ visitType === 1 ? '参考运行窗口' : '参考运行截图' }} </td> -->
        <!-- 改成错误信息咯 -->
        <!-- <td class="td-text">参考截图</td> -->

        <td class="td-pic" @click="showBigIframe()">
          <a> 运行窗口(点击放大) </a>
        </td>
      </tr>

      <!-- 卡片内容 -->
      <tr class="table-content">
        <!-- 如果是JS实验，展示错误信息，否则展示比对文本 -->
        <td v-if="question.example != null && question.example.length > 0" class="td-text">
          <div v-if="answer.errInfo == null">
            <h3>未校验</h3>
          </div>
          <div v-else>
            <span>{{ errInfo.updateTime }}</span>
            <el-tag type="success" v-if="errInfo.content.length == 0">校验完成</el-tag>
            <div v-else>
              <el-tag type="danger" v-for="(err, i) in errInfo.content" :key="i">{{ err }}</el-tag>
            </div>
          </div>
        </td>
        <td v-else class="td-text">
          <div ref="result" v-html="resultHtml"></div>
        </td>


        <!-- 展示参考图片 -->
        <!-- <td v-if="visitType === 1" @click="showBigIframe()">
          <iframe ref="qiframe" sandbox="allow-scripts allow-same-origin"></iframe>
        </td>
        <td v-else v-loading="isLoading">
          <el-popover placement="top-start" trigger="click">
            <img :src="questionPic" class="comp-image" />
            <template #reference>
              <img :src="questionPic" class="comp-image" />
            </template>
          </el-popover>
        </td> -->

        <!-- 展示学生截图 -->
        <td v-if="visitType === 1" @click="showBigIframe()">
          <iframe ref="iframe" sandbox="allow-scripts allow-same-origin"></iframe>
        </td>
        <td v-else v-loading="isLoading">
          <el-popover placement="top-start" trigger="click">
            <img :src="runningPic" class="comp-image" />
            <template #reference>
              <img :src="runningPic" class="comp-image" />
            </template>
          </el-popover>
        </td>
      </tr>

      <!-- HTML实验 展示错误信息 -->
      <tr class="table-header" v-if="question.example == null || question.example.length == 0">
        <td class="err-box" colspan="3">
          <div v-if="answer.errInfo == null">
            <h3>未校验</h3>
          </div>
          <div v-else>
            <!-- <el-tag type="success">{{ errInfo.updateTime }}</el-tag> -->
            <span>{{ errInfo.updateTime }}</span>
            <el-tag type="success" v-if="errInfo.content.length == 0">校验完成</el-tag>
            <div v-else>
              <el-tag type="danger" v-for="(err, i) in errInfo.content" :key="i">{{ err }}</el-tag>
            </div>
          </div>
        </td>
      </tr>
    </table>
    <el-dialog title="详细信息" :model-value="dialogVisiable" width="50%" :before-close="() => {
      dialogVisiable = false;
    }
      ">
      <h3>原内容</h3>
      <p>{{ content }}</p>
      <h3>过滤的HTML</h3>
      <p>{{ answerText }}</p>
      <h3>参考截图</h3>
      <img :src="questionPic" alt="">
      <template #footer>
        <span class="dialog-footer">
          <el-button type="primary" @click="dialogVisiable = false">确 定</el-button>
        </span>
      </template>
    </el-dialog>
    <el-dialog title="点击外部区域即可关闭" :model-value="iframeDialogVisiable" :before-close="() => {
      iframeDialogVisiable = false;
    }
      " width="80%">
      <iframe width="100%" height="700px" ref="bigIframe" sandbox="allow-scripts allow-same-origin"></iframe>
      <template #footer>
        <span class="dialog-footer"></span>
      </template>
    </el-dialog>
  </div>
</template>
<script>
import { diffChars } from "@/utils/diff.js";
import { MyFilter } from "@/utils/myFilter";
export default {
  data() {
    return {
      // 配置需提前替换html文本内的转义符号
      replaceTags: [
        ["&lt;", "<"],
        ["&gt;", ">"],
        ["&#39;", "'"],
        ["&quot;", '"'],
        ["&amp;", "&"],
        ["&nbsp;", " "],
        ["&copy;", "©"],
        // [' ',''], //注释该行，则表示保留空格
        ["\r", ""],
        ["\n", ""],
        // [' ','']
      ],
      answerText: "此处显示比对的html文本内容",
      compText: "",
      resultHtml: "此处显示比对结果",
      dialogVisiable: false,
      iframeDialogVisiable: false,
    };
  },
  mounted() {
    setTimeout(() => {
      this.changed();
    }, 800);
  },
  methods: {
    formatTime(time) {
      return MyFilter.dateFormat(time);
    },
    filterJS(str) {
      if (str == null || str === "") return;
      // 获取script标签内的内容
      let reg = /<script[^>]*>([^<]|<(?!\/script))*<\/script>/gim;
      let res = str.match(reg);
      let JSCode = "";
      if (res != null) {
        res.forEach((ele) => {
          let startIndex = ele.indexOf(">");
          let endIndex = ele.lastIndexOf("<");
          ele = ele.slice(startIndex + 1, endIndex);
          JSCode += ele;
        });
      }
      return JSCode;
    },
    showBigIframe() {
      this.iframeDialogVisiable = true;
      setTimeout(() => {
        const bigIframe = this.$refs.bigIframe;

        if (bigIframe == null) return;
        var iwindow = bigIframe.contentWindow;
        var idoc = iwindow.document; // 获取iframe的document对象
        idoc.open();
        idoc.write(this.filterScript(this.content));
        idoc.close();
      }, 100);
    },
    delHtmlTag(str) {
      // 去除所有箭头
      str = str.replace(/<[^>]+>/g, "");
      // 替换所有的转义符号
      this.replaceTags.forEach((element) => {
        str = str.replace(new RegExp(element[0], "gm"), element[1]);
      });
      str = str.split("");
      // 过滤 回车符号 和 换行符号
      str = str.filter((char) => {
        return char !== "\r" && char !== "\n" && char !== " ";
      });
      str = str.join("");
      // 去除所有空格
      return str;
    },
    changed() {
      this.compText = this.delHtmlTag(this.questionText);
      this.answerText = this.delHtmlTag(
        this.filterScript(this.filterBody(this.content))
      );
      var diff = diffChars(this.compText, this.answerText);
      var arr = [];
      for (var i = 0; i < diff.length; i++) {
        if (diff[i].added && diff[i + 1] && diff[i + 1].removed) {
          var swap = diff[i];
          diff[i] = diff[i + 1];
          diff[i + 1] = swap;
        }
        var diffObj = diff[i];
        var newContent = diffObj.value;

        if (diffObj.removed) {
          arr.push('<del title="删除的部分">' + newContent + "</del>");
        } else if (diffObj.added) {
          arr.push('<ins title="新增的部分">' + newContent + "</ins>");
        } else {
          // 没有改动的部分
          arr.push('<span title="没有改动的部分">' + newContent + "</span>");
        }
      }
      var html = arr.join("");
      this.resultHtml = html;
      // 在iframe里面显示效果
      if (this.visitType === 1) {
        // console.log('showHTML')
        this.showHtml();
      }
    },
    showHtml() {
      // this.$refs.iframe.src = this.content
      const iframe = this.$refs.iframe;
      const bigIframe = this.$refs.bigIframe;
      const qiframe = this.$refs.qiframe;
      // 写入内容到答案的iframe
      if (iframe == null) return;
      var iwindow = iframe.contentWindow; // 获取iframe的window对象
      var idoc = iwindow.document; // 获取iframe的document对象
      idoc.open();
      idoc.write(this.filterScript(this.content));
      idoc.close();


      // 为了同步，同时注入src到问题的参考iframe
      if (this.compareSetting.compareShowFlag === true && this.visitType === 1) {
        // 写入内容到问题参考的iframe
        if (qiframe == null) return;
        iwindow = qiframe.contentWindow; // 获取iframe的window对象
        idoc = iwindow.document; // 获取iframe的document对象
        idoc.open();
        idoc.write(this.question.html);
        idoc.close();
      }

      if (bigIframe == null) return;
      iwindow = bigIframe.contentWindow;
      idoc = iwindow.document; // 获取iframe的document对象
      idoc.open();
      idoc.write(this.filterScript(this.content));
      idoc.close();

    },
    filterBody(str) {
      let index = str.indexOf("<body");
      if (index !== -1) {
        str = str.slice(index);
      }
      return str;
    },
    filterScript(str) {
      // str = str.replace(/<script[^<]+<\/script>/gims, '')
      // eslint-disable-next-line no-useless-escape
      str = str.replace(new RegExp("<script[^<]+<\/script>", "gims"), "");
      return str;
    },
  },
  props: {
    compareSetting: {
      type: Object,
      default() {
        return {
          compareShowFlag: true,
        };
      },
    },
    // 上个学期使用JS校验的结果，废弃
    JSCheckResult: {
      type: String,
      default: "JS尚无比对结果",
    },
    answer: {
      type: Object,
      defalut: "",
    },
    question: {
      type: Object,
    },
    comparePic: {
      type: String,
      default: null,
    },
    questionPic: {
      type: String,
      default: "https://source.acexy.cn/view/YPIBluo",
    },
    runningPic: {
      type: String,
      default: "https://source.acexy.cn/view/YPIBluo",
    },
    com_Loading: {
      type: Boolean,
      defalut: false,
    },
    isLoading: {
      type: Boolean,
      defalut: false,
    },
  },
  watch: {
    content: function () { },
    score: function (val) {
      this.newScore = val;
    },
    comparePic: function () { },
    runningPic: function () { },
    isLoading: function () { },
    visitType: function () {
      setTimeout(() => {
        this.showHtml();
      }, 500);
    },
    compareSetting: {
      handler(value) {
        const qiframe = this.$refs.qiframe;
        // 为了同步，同时注入src到问题的参考iframe
        if (value.compareShowFlag === true && this.visitType === 1) {
          // 写入内容到问题参考的iframe
          if (qiframe == null) return;
          var iwindow = qiframe.contentWindow; // 获取iframe的window对象
          var idoc = iwindow.document; // 获取iframe的document对象
          idoc.open();
          idoc.write(this.question.html);
          idoc.close();
        }
      },
      deep: true,
    },
  },
  computed: {
    account() {
      return this.$store.state.account;
    },
    isTeacher() {
      return this.$store.state.isTeacher;
    },
    // visitType : 1 表示要使用iframe渲染、 0:使用截图渲染 （JS实验就不需要了）
    visitType() {
      return this.question.display === 1 ? 1 : 0;
    },
    questionText() {
      return this.question.content;
    },
    content() {
      return this.answer.content;
    },
    errInfo() {
      console.log(
        "updateTime:",
        this.formatTime(this.answer.errInfo.updateTime)
      );
      return {
        updateTime: this.formatTime(this.answer.errInfo.updateTime),
        content: JSON.parse(this.answer.errInfo.content.replace(/'/g, '"')),
      };
    },
  },
};
</script>
<style lang="scss" scoped>
.comp-card:deep(tr) {
  width: 100%;
}

.comp-card:deep(tr td) {
  border: 1px solid #000000e6;
  overflow-wrap: anywhere;
  min-height: 200px;
}

.comp-card:deep(del) {
  background: #ff0000bf;
  text-decoration: none;
}

.comp-card:deep(ins) {
  background: #00ff22c7;
  text-decoration: none;
}

.comp-card:deep(iframe) {
  width: 100%;
  height: 100%;
  margin: 0;
  min-height: 100px;
  max-height: 400px;
  overflow: scroll;
}

.comp-card:deep(.table-header) {
  height: 50px;
  line-height: 50px;
  text-align: center;
  /* background-color: rgba(0, 255, 255, 0.718); */
  background-color: rgb(24, 226, 230);
}


.comp-card {
  margin: 0 auto;

  .table-header {
    .td-text {
      width: 250px;
      max-width: 350px;
      text-align: center;

      div {
        display: flex;
        justify-content: center;
        align-items: center;
      }
    }
  }
}

.comp-card .table-header .td-pic {
  min-width: 350px;
  transition: all 1s;
}

.comp-card .table-header .td-none-js {
  width: 12% !important;
  min-width: auto;
  max-width: 300px;
}

.comp-card:deep(.table-one-header) {
  height: 38px;
  width: 100%;
  line-height: 38px;
  text-align: center;
  background-color: rgb(24, 226, 230);
}

.comp-card .comp-image {
  width: 100%;
  min-height: 100px;
}

.table-content .td-text {
  font-size: 0.9rem;
  width: 21%;
  max-width: 350px;
  text-align: center;

  div {
    max-height: 500px;
    overflow-y: scroll;
    /* 隐藏 IE、Edge 和 Firefox 的滚动条 */
    -ms-overflow-style: none;
    /* IE and Edge */
    scrollbar-width: none;
    /* Firefox */
    margin-top: 5px;
  }

  div::-webkit-scrollbar {
    display: none;
  }
}

.table-content td {
  width: 38%;
  height: 300px;
}

.table-content .td-none-js {
  width: 50px;
  min-width: auto;
  max-width: 300px;
}

.err-box div {
  display: flex;
  justify-content: center;
  align-items: center;
  flex-direction: column;
  flex-wrap: wrap;
  background-color: white;
}

.err-box .el-tag {
  margin: 5px;
}

/* 缩方iframe的内容 */
/* iframe {
  width: 133%!important;
  height: 133%!important;
  -ms-zoom: 0.75;
  -moz-transform: scale(0.75);
  -moz-transform-origin: 0 0;
  -o-transform: scale(0.75);
  -o-transform-origin: 0 0;
  -webkit-transform: scale(0.75);
  -webkit-transform-origin: 0 0;
} */
</style>
