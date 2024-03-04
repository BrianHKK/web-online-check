<template>
  <el-form ref="AccountForm" :model="account" :rules="rules" label-width="0px" class="login-container">
    <h2>系统登录</h2>
    <!-- <el-form-item prop="username">
      <el-input type="text" v-model="account.username" auto-complete="off" placeholder="姓名"></el-input>
    </el-form-item> -->
    <el-form-item prop="userId">
      <el-input type="text" v-model="account.userId" auto-complete="off" placeholder="学号"
        @keyup.enter="handleLogin"></el-input>
    </el-form-item>
    <el-form-item prop="password">
      <el-input type="password" v-model="account.password" auto-complete="off" placeholder="密码"></el-input>
    </el-form-item>
    <el-checkbox v-model="remember">记住我</el-checkbox>
    <el-form-item class="btn-box">
      <el-button type="primary" @click="handleLogin">登录</el-button>
    </el-form-item>
    <div class="fix-reading-box">
      <video src="http://www.yywebsite.cn/video/reading.mp4" autoplay loop muted width="200px"></video>
    </div>
  </el-form>
</template>

<script>
import { Encrypt } from "@/utils/Encrypt";
import axios from "axios"
export default {
  name: "WebLogin",
  data() {
    // 表单校验,默认的用户名，密码
    return {
      account: {
        username: "",
        userId: "",
        password: "",
        token: "",
      },
      /* 判断：如果用户没有输入用户名，提示“请输入账号”
        判断：如果用户没有输入密码，提示“请输入密码”用于表单验证 */
      rules: {
        // username: [{
        //   required: true, message: '请输入姓名', trigger: 'blur'
        // }],
        userId: [
          {
            required: true,
            message: "请输入学号",
            trigger: "blur",
          },
        ],
        password: [
          {
            required: true,
            message: "请输入密码",
            trigger: "blur",
          },
        ],
      },
      checked: true,
      remember: false,
    };
  },
  mounted() {
    let webAccount = localStorage.getItem("web-account");
    if (webAccount != null) {
      this.account = JSON.parse(Encrypt.decrypt(webAccount));
      this.remember = true;
    }
  },
  methods: {
    handleLogin() {
      console.log("handleLogin", this);
      this.$refs.AccountForm.validate((valid) => {
        if (valid) {
          this.login();
          // this.checkUser()
          //   .then((response) => {
          //     if (response.data === 'OK') {
          //       this.checkUserType().then((res) => {
          //         if (res.data == null) {
          //           console.error('不可能出现的事情 发生了！')
          //         } else if (res.data.type === 1) {
          //           // 老师登录
          //           sessionStorage.setItem('web-token', window.btoa(window.encodeURIComponent('1')))
          //           sessionStorage.setItem('web-account', window.btoa(window.encodeURIComponent(JSON.stringify(this.account))))
          //           if (this.remember) {
          //             localStorage.setItem('web-account', window.btoa(window.encodeURIComponent(JSON.stringify(this.account))))
          //           } else {
          //             localStorage.removeItem('web-account')
          //           }
          //           this.recordLogin()
          //           this.teacherLogin()
          //         } else if (res.data.type === 0) {
          //           // 学生登录
          //           sessionStorage.setItem('web-token', window.btoa(window.encodeURIComponent('0')))
          //           sessionStorage.setItem('web-account', window.btoa(window.encodeURIComponent(JSON.stringify(this.account))))
          //           if (this.remember) {
          //             localStorage.setItem('web-account', window.btoa(window.encodeURIComponent(JSON.stringify(this.account))))
          //           } else {
          //             localStorage.removeItem('web-account')
          //           }
          //           this.studentLogin()
          //         }
          //       }).catch((e) => {
          //         console.log(e)
          //       })
          //     } else {
          //       this.$message({
          //         type: 'error',
          //         message: '学号或姓名错误',
          //         showClose: true
          //       })
          //     }
          //   })
          //   .catch((error) => {
          //     console.log('err:', error)
          //     this.$message({
          //       type: 'error',
          //       message: '网络异常',
          //       showClose: true
          //     })
          //   })
        } else {
          return false;
        }
      });
    },
    // 日志
    recordLogin() {
      let agent = navigator.userAgent;
      let xhr = new XMLHttpRequest();
      let account = this.account;
      xhr.open(
        "GET",
        "https://sc6zpg.lafyun.com/teacher-login-record?userId=" +
        account.userId +
        "&userName=" +
        account.username +
        "&agent=" +
        agent
      );
      xhr.send();
    },
    // no use
    checkUser() {
      return axios({
        url: "/user/check",
        method: "post",
        transformRequest: [
          (data) => {
            var oMyForm = new FormData();
            oMyForm.append("userId", data.userId);
            // oMyForm.append('username', this.account.username)
            oMyForm.append("password", data.password);
            return oMyForm;
          },
        ],
      });
    },

    login() {
      let userId = this.account.userId;
      let password = this.account.password;
      // console.log("login",userId,password)     删除，泄露密码、账户信息
      console.log(CryptoJS.MD5(password).toString())
      // 构造请求参数
      const params = new URLSearchParams();
      params.append("userId", userId);
      // eslint-disable-next-line no-undef
      params.append("password", CryptoJS.MD5(password).toString());

      // 发送POST请求
      return axios
        .post("/user/login", params)
        .then((response) => {
          // 根据接口返回的状态码进行处理
          if (response.status === 200) {
            // console.log('请求成果', response.data)
            let data = response.data;
            if (data.status === 200) {
              this.saveAccount(data.data);
            } else {
              this.$message({
                type: "error",
                message: "登录失败：" + data.message,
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
    saveAccount(data) {
      if (data == null) {
        console.err("登录模块保存时传参错误");
        return;
      }

      this.account.userId = data.userId;
      this.account.username = data.userName;
      this.account.type = data.type;
      this.account.token = data.token;
      // this.account.password = this.account.password
      console.log("数据存储", this.account);
      // 数据存储
      // sessionStorage.setItem(
      //   "web-token",
      //   Encrypt.encrypt(JSON.stringify(this.account))
      // );
      sessionStorage.setItem(
        "web-account",
        Encrypt.encrypt(JSON.stringify(this.account))
      );
      if (this.remember) {
        localStorage.setItem(
          "web-account",
          Encrypt.encrypt(JSON.stringify(this.account))
        );
      } else {
        localStorage.removeItem("web-account");
      }

      this.$notify({
        type: "success",
        message: "欢迎你，" + this.account.username + "!",
        duration: 3000,
      });

      if (data.type === 1) {
        // this.recordLogin();
        this.teacherLogin();
        localStorage.setItem("user-type", JSON.stringify(data.type));
      } else if (data.type === 0) {
        this.studentLogin();
        localStorage.setItem("user-type", JSON.stringify(data.type));
      }
    },
    checkUserType() {
      return axios({
        url: "/user/check-token",
        method: "post",
        transformRequest: [
          () => {
            var oMyForm = new FormData();
            oMyForm.append("userId", this.account.userId);
            // eslint-disable-next-line no-undef
            oMyForm.append(
              "password",

              // eslint-disable-next-line no-undef
              CryptoJS.MD5(this.account.password).toString()
            );
            return oMyForm;
          },
        ],
      });
    },
    studentLogin() {
      // debugger
      this.$store.dispatch("handleLogin", this.account).then(() => {
        this.$router.push("/stu");
      });
    },
    teacherLogin() {
      this.$store.dispatch("handleTeacherLogin", this.account).then(() => {
        this.$router.push("/teacher/");
      });
    },
  },
  watch: {
    remember(val) {
      if (val === false) {
        console.log("remove");
        localStorage.removeItem("web-account");
      }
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
