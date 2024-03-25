<template>
  <div>
    <el-button
      type="primary"
      style="margin: 20px 0"
      @click="$router.push('/teacher/task')"
      >返回</el-button
    >
    <el-button
      type="primary"
      style="margin-left: 10px"
      @click="viewNormalEffect(task.content)"
      >查看效果</el-button
    >
    <el-button
      type="primary"
      style="margin-left: 10px"
      @click="viewCode(task.content)"
      >查看代码</el-button
    >
  </div>
  <h3>源码分析</h3>
  <div v-loading="loading">
    <el-button type="primary" @click="glm(task.content)">生成AI评价</el-button>
    <el-button type="primary" @click="save()" :disabled="!task.AIComment"
      >保存评价</el-button
    >
    <pre>{{ typedText }}</pre>
  </div>
</template>

<script>
import instance from "@/api/instance/javaserver";
import instanceGLM from "@/api/instance/glmServer";
import { ref } from "vue";
export default {
  data() {
    return {
      task: {
        AIComment: null,
      },
      typedText: "",
      index: 0,
    };
  },
  setup() {
    const loading = ref(false);
    return {
      loading,
    };
  },
  methods: {
    // 打开新窗口注入html查看效果
    viewNormalEffect(content) {
      // 新开一个空窗口
      var newWindow = window.open("about:blank");
      // 向新窗口写入HTML内容
      newWindow.document.write(content);
      newWindow.document.write(`<meta name="referrer" content="no-referrer">`);
      newWindow.document.close();
    },
    // 查看提交的源代码
    viewCode(content) {
      // 新开一个空窗口
      var newWindow = window.open("about:blank");
      // 创建<pre><code></code></pre>结构
      var pre = document.createElement("pre");
      var code = document.createElement("code");
      pre.appendChild(code);
      newWindow.document.body.appendChild(pre);

      // 获取code变量
      code.innerText = content;
    },
    // 调用glm生成评价
    glm(content) {
      let question = "请为如下代码作评价，分析其源码模块，评价源码整体质量";
      content = question + content;
      this.loading = true;
      instanceGLM
        .post("/send_message", { content: content })
        .then((res) => {
          if (res.status == 200) {
            this.$message.success("生成成功");
            this.task.AIComment = res.data.response;
            // 重置typeWriter参数
            this.typedText = "";
            this.index = 0;
            // 调用typeWriter把生成结果打印出来
            this.typeWriter();
          } else {
            this.$message.error("生成失败，请检查服务器");
          }
          this.loading = false;
        })
        .catch((error) => {
          console.error("Error:", error);
        });
    },
    // 打字机效果
    typeWriter() {
      if (this.task.AIComment && this.index < this.task.AIComment.length) {
        this.typedText += this.task.AIComment.charAt(this.index);
        this.index++;
        setTimeout(this.typeWriter, 20); // 设置每隔20毫秒显示一个字符
      }
    },
    // 保存生成结果
    save() {
      this.task.comment = this.task.AIComment;
      instance({
        url: "/task/update",
        method: "PUT",
        data: this.task,
      }).then((res) => {
        if (res.status === 200) {
          // 表示成功保存
          this.$message.success("保存成功");
        } else {
          this.$message.error(res.message); // 弹出错误的信息
        }
      });
    },
  },
  created() {
    let id = this.$route.query.id;
    if (!id) {
      return;
    }
    instance.get("/task/selectById/" + id).then((res) => {
      this.task = res.data;
    });
  },
  mounted() {},
};
</script>
<style scoped>
pre {
  white-space: pre-wrap;
}
</style>
