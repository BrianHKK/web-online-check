<!-- eslint-disable no-undef -->
<template>
  <div class="left">
    <h3>Web 编程实验 校验网站</h3>
  </div>
  <div class="right">
    <span v-if="account">
      <el-dropdown>
        <span class="username">
          <el-icon><User style="vertical-align: bottom" /></el-icon>
          {{ account.username }}
        </span>
        <template #dropdown>
        <el-dropdown-menu>
          <el-dropdown-item @click="showUserInfo"
            >个人信息</el-dropdown-item
          >
          <el-dropdown-item @click="showPasswordInfo"
            >修改密码</el-dropdown-item
          >
          <el-dropdown-item @click="logout">退出登录</el-dropdown-item>
        </el-dropdown-menu>
      </template>
      </el-dropdown>
      <el-dialog
        :model-value="showUserInfoDialog"
        title="个人信息"
        :before-close="
          () => {
            showUserInfoDialog = false;
          }
        "
      >
        <el-form
          ref="userInfoForm"
          :model="userInfo"
          :rules="userInfoRules"
          label-width="100px"
        >
          <el-form-item label="学号" prop="userId">
            <el-input v-model="userInfo.userId" disabled></el-input>
          </el-form-item>
          <el-form-item label="姓名" prop="username">
            <el-input v-model="userInfo.username"></el-input>
          </el-form-item>
        </el-form>
        <template #footer>
          <el-button @click="showUserInfoDialog = false">取 消</el-button>
          <el-button type="primary" @click="save">修 改</el-button>
        </template>
      </el-dialog>
      <el-dialog
        :model-value="showPasswordDialog"
        title="修改密码"
        :before-close="
          () => {
            showPasswordDialog = false;
          }
        "
      >
        <el-form
          ref="passwordForm"
          :model="password"
          :rules="passwordRules"
          label-width="100px"
        >
          <el-form-item label="旧密码" prop="oldPassword">
            <el-input type="password" v-model="password.oldPassword"></el-input>
          </el-form-item>
          <el-form-item label="新密码" prop="newPassword">
            <el-input type="password" v-model="password.newPassword"></el-input>
          </el-form-item>
        </el-form>
        <template #footer>
          <el-button @click="showPasswordDialog = false">取 消</el-button>
          <el-button type="primary" @click="updatePassword">修 改</el-button>
        </template>
      </el-dialog>
    </span>
    <div v-else>
      <el-button
        class="button"
        type="warning"
        @click="register"
        :disabled="!this.registerFlag"
        >点击注册</el-button
      >
      <el-button class="button" type="success" @click="login"
        >点击登录</el-button
      >
    </div>
  </div>
</template>

<script>
import axios from "axios";
import instance from "@/api/instance/javaserver";
export default {
  name: "WebHeader",
  data() {
    return {
      showUserInfoDialog: false,
      showPasswordDialog: false,
      userInfo: {
        username: "",
        userId: "",
      },
      username: "",
      userId: "",
      password: {
        oldPassword: "",
        newPassword: "",
      },
      userInfoRules: {
        // 个人信息表单验证规则
        username: [
          {
            required: true,
            message: "请输入姓名",
            trigger: "blur",
          },
        ],
      },
      passwordRules: {
        // 个人信息表单验证规则
        oldPassword: [
          {
            required: true,
            message: "请输入旧密码",
            trigger: "blur",
          },
        ],
        newPassword: [
          {
            required: true,
            message: "请输入新密码",
            trigger: "blur",
          },
          {
            min: 6,
            max: 16,
            message: "密码长度应为6-16位",
            trigger: "blur",
          },
        ],
      },
      registerFlag: null,
    };
  },
  computed: {
    account() {
      return this.$store.state.account;
    },
  },
  created() {
    instance.get("/function/selectAll").then((res) => {
      this.registerFlag = res.data[0].enable;
    });
  },
  methods: {
    showUserInfo() {
      // 获取用户信息并赋值给userInfo对象
      this.userInfo.username = this.account.username;
      this.userInfo.userId = this.account.userId;
      // 打开弹框
      this.showUserInfoDialog = true;
    },
    showPasswordInfo() {
      this.password.oldPassword = "";
      this.password.newPassword = "";
      // 打开弹框
      this.showPasswordDialog = true;
    },
    updatePassword() {
      this.$refs.passwordForm.validate().then(() => {
        // 发送请求更新用户信息
        axios
          .post("/user/updatePassword", {
            userId: this.account.userId,

            // eslint-disable-next-line no-undef
            oldPassword: CryptoJS.MD5(this.password.oldPassword).toString(),
            // eslint-disable-next-line no-undef
            newPassword: CryptoJS.MD5(this.password.newPassword).toString(),
          })
          .then((response) => {
            let data = response.data;
            if (data.status === 200) {
              // console.log('密码修改', response.data.data)
              this.$message.success("密码修改成功！");
              // 更新成功后关闭弹框
              this.showPasswordDialog = false;
              // TODO: 清理本地存储
              window.localStorage.removeItem("web-account");
              // window.localStorage.removeItem("web-token");
              window.sessionStorage.removeItem("web-account");
              // window.sessionStorage.removeItem("web-token");

              this.$store.state.account.password = this.password.newPassword;
              // console.log('1')
            } else {
              this.$message.error(data.message);
            }
          })
          .catch((err) => {
            this.$message.error("请求错误，请稍后再试:", err);
          });
      });
    },
    login() {
      this.$router.replace("/login");
    },
    logout() {
      this.$store.dispatch("logout").then(() => {
        localStorage.removeItem("user-type");
        // 7/4/2024 为了找这个bug花了我1个小时
        // 不加这一句导致登出后到403页面会有session自己登入
        window.sessionStorage.removeItem("web-account");
        this.$router.replace("/login");
        this.$message.success("登出成功");
      });
    },
    register() {
      this.$router.replace("/register");
    },
    save() {
      // 保存按钮触发的逻辑  它会触发新增或者更新
      this.$refs.userInfoForm.validate((valid) => {
        if (valid) {
          instance({
            url: "/user/postName",
            method: "POST",
            data: this.userInfo,
          }).then((res) => {
            if (res.status === 200) {
              // 表示成功保存
              this.$message.success("保存成功");
              this.account.username = this.userInfo.username;
              this.showUserInfoDialog = false;
            } else {
              this.$message.error(res.message); // 弹出错误的信息
            }
          });
        }
      });
    },
  },
};
</script>

<style lang="scss" scoped>
h1,
h2,
h3,
h4 {
  margin: 0;
}

.left {
  float: left;
  height: 70px;
  line-height: 70px;
}

.right {
  height: 70px;
  float: right;
  line-height: 70px;
}

.button {
  margin-left: 10px;
}

.username {
  cursor: pointer;
  color: white;
  font-size: 16px;
}
</style>
