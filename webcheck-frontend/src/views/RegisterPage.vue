<template>
  <el-form
    ref="AccountForm"
    :model="account"
    :rules="rules"
    label-width="0px"
    class="login-container"
  >
    <h2>账号注册</h2>
    <!-- <el-form-item prop="username">
      <el-input type="text" v-model="account.username" auto-complete="off" placeholder="姓名"></el-input>
    </el-form-item> -->
    <el-form-item prop="userId">
      <el-input
        type="number"
        v-model="account.userId"
        auto-complete="off"
        placeholder="学号"
      >
      <el-icon :size="5" color="blue">
            <Edit />
          </el-icon>
    </el-input>
    </el-form-item>
    <el-form-item prop="password">
      <el-input
        type="password"
        v-model="account.password"
        auto-complete="off"
        placeholder="密码"
      ></el-input>
    </el-form-item>
    <el-form-item prop="confirmPassword">
      <el-input
        type="password"
        v-model="account.confirmPassword"
        auto-complete="off"
        placeholder="确认密码"
        @keyup.enter="handleRegister"
      ></el-input>
    </el-form-item>
    <el-form-item class="btn-box">
      <el-button type="primary" @click="handleRegister">注册</el-button>
    </el-form-item>

    <div class="fix-reading-box">
      <video
        src="http://www.yywebsite.cn/video/reading.mp4"
        autoplay
        loop
        muted
        width="200px"
      ></video>
    </div>
  </el-form>
</template>

<script>
import axios from "axios";
import instance from "@/api/instance/javaserver";
export default {
  name: "WebLogin",
  data() {
    // 学号校验
    const validateUserId = (rule, userId, callback) => {
      if (userId === "") {
        callback(new Error("请输入学号"));
      } else if (userId.length!=10) {
        callback(new Error("学号长度应为10位"));
      } else {
        callback();
      }
    };
    // 密码校验
    const validatePassword = (rule, password, callback) => {
      if (password === "") {
        callback(new Error("请输入密码"));
      } else if (password.length < 6 || password.length > 16) {
        callback(new Error("密码长度应为6-16位"));
      } else {
        callback();
      }
    };
    const validateConfirmPassword = (rule, confirmPassword, callback) => {
      if (confirmPassword === "") {
        callback(new Error("请确认密码"));
      } else if (confirmPassword !== this.account.password) {
        callback(new Error("两次输入的密码不一致"));
      } else {
        callback();
      }
    };
    // 表单校验,默认的用户名，密码
    return {
      account: {
        userId: "",
        password: "",
        confirmPassword: "",
        registerFlag: null,
      },
      /* 判断：如果用户没有输入用户名，提示“请输入账号”
        判断：如果用户没有输入密码，提示“请输入密码”用于表单验证 */
      rules: {
        userId: [{ validator: validateUserId, trigger: "change" }],
        password: [{ validator: validatePassword, trigger: "change" }],
        confirmPassword: [{ validator: validateConfirmPassword, trigger: "blur" }],
      },
    };
  },
  created() {
    instance.get("/function/selectAll").then((res) => {
      this.registerFlag = res.data[0].enable;
      if(this.registerFlag === false) {
        this.$router.push('/403')
      }
    });
  },
  methods: {
    handleRegister() {
      console.log("handleRegister", this);
      this.$refs.AccountForm.validate((valid) => {
        if (valid) {
          this.register();
        } else {
          return false;
        }
      });
    },
    register() {
      let userId = this.account.userId;
      let password = this.account.password;
      // console.log("login",userId,password)     删除，泄露密码、账户信息

      // 构造请求参数
      const params = new URLSearchParams();
      params.append("userId", userId);
      // eslint-disable-next-line no-undef
      params.append("password", CryptoJS.MD5(password).toString());

      // 发送POST请求
      return axios
        .post("/user/register", params)
        .then((response) => {
          // 根据接口返回的状态码进行处理
          if (response.status === 200) {
            // console.log('请求成果', response.data)
            let data = response.data;
            if (data.status === 200) {
              this.$router.push("/login");
              this.$message.success("注册成功");
            } else {
              this.$message({
                type: "error",
                message: "注册失败：" + data.message,
                showClose: true,
              });
            }
          } else {
            this.$message({
              type: "error",
              message: "请求失败:" + response.status,
              showClose: true,
            });
          }
        })
        .catch((error) => {
          this.$message({
            type: "error",
            message: "请求失败:" + error.message,
            showClose: true,
          });
        });
    },
  },
};
</script>

<style scoped lang="scss">
body {
  background: aquamarine;
}

.login-container {
  width: 350px;
  margin: 0 auto;

  h2 {
    text-align: center;
    margin-bottom: 30px;
    margin-top: 18px;
  }

  .btn-box {
    width: 100%;
    display: flex;
    justify-content: center;
    align-items: center;

    :deep(.el-form-item__content) {
      display: flex;
      justify-content: center;
    }
  }

  .fix-reading-box {
    position: fixed;
    right: 0;
    bottom: 0;

    video {
      width: 150px;
    }
  }
}
</style>
