<template>
  <h3>提交信息</h3>
  <el-card style="margin: 10px 0">
    <el-table :data="tableData" style="width: 100%">
      <el-table-column prop="userId" label="提交人学号" width="180" />
      <el-table-column prop="username" label="提交人姓名" width="180" />
      <el-table-column prop="releaseTime" label="提交时间" width="180" />
      <el-table-column prop="submitTime" label="提交次数" width="180" />
      <el-table-column prop="score" label="成绩" width="180" />
    </el-table>
  </el-card>
  <h3>源码评测</h3>
  <div>
    <div v-if="!isCollapse">
      <pre>{{ task.content }}</pre>
      <div class="collapse" @click="isCollapse = !isCollapse">【收起代码】</div>
    </div>
    <div v-if="isCollapse" class="collapse" @click="isCollapse = !isCollapse">
      【展示代码】
    </div>
    <el-button
      type="info"
      style="margin: 20px 0"
      @click="$router.push('/teacher/task')"
      >返回</el-button
    >
    <el-button
      type="warning"
      style="margin-left: 10px"
      @click="viewNormalEffect(task.content)"
      >查看效果</el-button
    >
    <!-- <el-button
      type="primary"
      style="margin-left: 10px"
      @click="viewCode(task.content)"
      >查看代码</el-button
    > -->
    <el-button
      type="success"
      @click="check(task.content)"
      v-loading="loadingButton"
      >校验代码</el-button
    >
    <div v-if="errors" style="margin-bottom: 10px">
      <h3 style="margin-bottom: 10px">校验结果</h3>
      <!-- {{ errors != [] ? errors : "未检测到问题" }} -->
      <div v-if="errors.length != 0">
        <span v-for="item in errors" :key="item.value">
          <el-tag style="margin: 0 5px 5px 5px" type="error">
            {{ item }}
          </el-tag>
        </span>
      </div>
      <div v-else>
        <el-tag type="success"> 未检测到问题 </el-tag>
      </div>
    </div>
    <h3 style="margin-bottom: 10px">源码分析</h3>
    <div v-loading="loading">
      <el-button type="primary" @click="glm(task.content)"
        >生成AI评价</el-button
      >
      <el-button type="primary" @click="save()" :disabled="!task.AIComment"
        >保存评价</el-button
      >
      <p style="margin-top: 10px">{{ typedText }}</p>
    </div>
  </div>
</template>

<script>
import instance from "@/api/instance/javaserver";
import instanceGLM from "@/api/instance/glmServer";
import instanceTask from "@/api/instance/taskServer";
import { ref } from "vue";
import cloneDeep from "lodash/cloneDeep"; // 导入深拷贝函数
export default {
  data() {
    return {
      tableData: [], // 提交信息
      errors: null, // 错误信息
      task: {
        AIComment: null,
      },
      typedText: "",
      index: 0,
      isCollapse: false,
    };
  },
  setup() {
    const loading = ref(false);
    const loadingButton = ref(false);
    return {
      loading,
      loadingButton,
    };
  },
  created() {
    let id = this.$route.query.id;
    if (!id) {
      return;
    }
    instance.get("/task/selectById/" + id).then((res) => {
      this.task = cloneDeep(res.data); // 使用深拷贝复制res.data对象
      if (!res.data.score) {
        res.data.score = "未评分";
      }
      let a = [];
      a.push(res.data);
      this.tableData = a;
    });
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
    check() {
      this.loadingButton = true;
      instanceTask
        .post("/check", { html: this.task.content })
        .then((res) => {
          if (res.status === 200) {
            this.$message.success("校验完成");
            this.errors = res.data.response;
          } else {
            this.$message.error("校验失败，请检查服务器");
          }
          this.loadingButton = false;
        })
        .catch((error) => {
          console.error("Error:", error);
        });
    },
  },
};
</script>
<style scoped>
h3,
p {
  margin: 0;
}
p {
  white-space: pre-wrap;
}
pre {
  background: #f4f4f4;
  border: 1px solid #ddd;
  border-left: 3px solid #f36d33;
  color: #666;
  page-break-inside: avoid;
  font-family: monospace;
  font-size: 15px;
  line-height: 1.6;
  margin: 10px 0 0 0;
  max-width: 100%;
  overflow: auto;
  padding: 1em 1.5em;
  display: block;
  word-wrap: break-word;
}
.collapse {
  text-align: center;
}
.collapse:hover {
  color: #4af;
  cursor: pointer;
}
</style>
