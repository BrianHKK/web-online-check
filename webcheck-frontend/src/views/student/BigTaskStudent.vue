<template>
  <el-form ref="TaskFrom" :model="form" :rules="rules" class="login-container">
    <h2>提交方式选择</h2>
    <div class="inline-box">
      <el-form-item>
        <el-select v-model="wayValue" placeholder="提交方式选择">
          <el-option
            v-for="item in submitWayList"
            :key="item"
            :label="item"
            :value="item"
          />
        </el-select>
      </el-form-item>
    </div>
    <div v-if="wayValue === '单个html文件'">
      <h2>提交html代码</h2>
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
      <el-form-item class="submit-btn-box">
        <el-button type="primary" @click="handleSumbit" :loading="logining"
          >提交</el-button
        >
      </el-form-item>
    </div>
    <div v-if="wayValue === 'html文件和css文件'">
      <h2>提交html代码</h2>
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
      <h2>提交css代码</h2>
      <el-form-item prop="cssContent">
        <el-input
          class="html-text-box"
          type="textarea"
          v-model="form.cssContent"
          auto-complete="off"
          resize="none"
          placeholder="在此输入css"
        ></el-input>
      </el-form-item>
      <el-form-item class="submit-btn-box">
        <el-button type="primary" @click="handleSumbit" :loading="logining"
          >提交</el-button
        >
      </el-form-item>
    </div>
  </el-form>
</template>

<script>
import instance from "@/api/instance/javaserver";
import { ref } from "vue";
export default {
  data() {
    return {
      form: {
        userId: null,
        username: null,
        content: null,
        releaseTime: null,
      },
      rules: {
        content: [
          {
            required: true,
            message: "请输入html文本",
            trigger: "blur",
          },
        ],
        cssContent: [
          {
            required: true,
            message: "请输入css文本",
            trigger: "blur",
          },
        ],
      },
      submitWayList: ["单个html文件", "html文件和css文件"],
    };
  },
  setup() {
    const wayValue = ref("单个html文件");
    return {
      wayValue,
    };
  },
  computed: {
    account() {
      return this.$store.state.account;
    },
  },
  created() {
    instance.get("/function/selectAll").then((res) => {
      this.taskFlag = res.data[1].enable;
      if (this.taskFlag === false) {
        this.$router.push("/403");
      }
    });
  },
  methods: {
    handleSumbit() {
      this.$refs.TaskFrom.validate((valid) => {
        if (valid) {
          this.$confirm("您确定提交吗？", "请确认提交内容无误", {
            type: "warning",
            confirmButtonText: "确定",
            cancelButtonText: "取消",
          })
            .then(() => {
              this.form.userId = this.account.userId;
              this.form.username = this.account.username;
              this.form.releaseTime = this.getCurrentTime();
              if (this.form.cssContent) {
                // 检查HTML代码是否包含<head>标签
                if (this.form.content.includes("<head>")) {
                  // 在<head>标签内注入CSS代码
                    this.form.content = this.form.content.replace(
                    "</head>",
                    `<style>\n${this.form.cssContent}\n</style>\n</head>`
                  );
                }
              }
              instance({
                url: "/task/add",
                method: "POST",
                data: this.form,
              }).then((res) => {
                if (res.status === 200) {
                  this.$message.success("提交成功，可前往提交列表查看");
                } else {
                  this.$message.error(res.message); // 弹出错误的信息
                }
              });
            })
            .catch(() => {});
        }
      });
    },
    getCurrentTime() {
      var currentDate = new Date();
      var year = currentDate.getFullYear();
      var month = ("0" + (currentDate.getMonth() + 1)).slice(-2);
      var day = ("0" + currentDate.getDate()).slice(-2);
      var hour = ("0" + currentDate.getHours()).slice(-2);
      var minute = ("0" + currentDate.getMinutes()).slice(-2);
      var second = ("0" + currentDate.getSeconds()).slice(-2);
      var formattedTime =
        year +
        "-" +
        month +
        "-" +
        day +
        " " +
        hour +
        ":" +
        minute +
        ":" +
        second;
      return formattedTime;
    },
  },
};
</script>
<style scoped>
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
</style>
