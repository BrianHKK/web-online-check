<!-- eslint-disable no-undef -->
<template>
  <el-container>
    <el-header class="header" height="70px">
      <div class="left">
        <h3>Web 编程实验 校验网站</h3>
      </div>
      <div class="right">
        <span v-if="account">
          <span class="username" @click="showUserInfo">
            <i class="el-icon-user-solid"></i>{{ account.username }}
          </span>
          <el-button class="button" type="warning" @click="logout">注销</el-button>
          <el-dialog :visible.sync="showUserInfoDialog" title="个人信息">
            <el-form ref="userInfoForm" :model="userInfo" :rules="userInfoRules" label-width="100px">
              <el-form-item label="姓名" prop="username">
                <el-input v-model="userInfo.username" disabled></el-input>
              </el-form-item>
              <el-form-item label="学号" prop="userId">
                <el-input v-model="userInfo.userId" disabled></el-input>
              </el-form-item>
              <el-form-item label="旧密码" prop="oldPassword">
                <el-input type="password" v-model="userInfo.oldPassword"></el-input>
              </el-form-item>
              <el-form-item label="新密码" prop="newPassword">
                <el-input type="password" v-model="userInfo.newPassword"></el-input>
              </el-form-item>
            </el-form>
            <div slot="footer">
              <el-button @click="showUserInfoDialog = false">取 消</el-button>
              <el-button type="primary" @click="updatePassword">修 改</el-button>
            </div>
          </el-dialog>
        </span>
        <el-button class="button" type="success" v-else @click="login">点击登录</el-button>
      </div>
    </el-header>

  </el-container>
</template>

<script>
export default {
  name: 'Header',
  data () {
    return {
      showUserInfoDialog: false,
      userInfo: {
        username: '',
        userId: '',
        oldPassword: '',
        newPassword: ''
      },
      userInfoRules: { // 个人信息表单验证规则
        oldPassword: [{
          required: true,
          message: '请输入旧密码',
          trigger: 'blur'
        }],
        newPassword: [{
          required: true,
          message: '请输入新密码',
          trigger: 'blur'
        },
        {
          min: 6,
          max: 16,
          message: '密码长度应为6-16位',
          trigger: 'blur'
        }
        ]
      }
    }
  },
  computed: {
    account () {
      return this.$store.state.account
    }
  },
  methods: {
    showUserInfo () {
      // 获取用户信息并赋值给userInfo对象
      this.userInfo.username = this.account.username
      this.userInfo.userId = this.account.userId
      this.userInfo.password = ''
      // 打开弹框
      this.showUserInfoDialog = true
    },
    updatePassword () {
      this.$refs.userInfoForm.validate().then(() => {
        // 发送请求更新用户信息
        this.axios.post(this.baseUrl + '/user/updatePassword', {
          userId: this.account.userId,

          // eslint-disable-next-line no-undef
          oldPassword: CryptoJS.MD5(this.userInfo.oldPassword).toString(),
          // eslint-disable-next-line no-undef
          newPassword: CryptoJS.MD5(this.userInfo.newPassword).toString()
        }).then(response => {
          let data = response.data
          if (data.status === 200) {
            // console.log('密码修改', response.data.data)
            this.$message.success('密码修改成功！')
            // 更新成功后关闭弹框
            this.showUserInfoDialog = false
            // TODO: 清理本地存储
            window.localStorage.removeItem('web-account')
            window.localStorage.removeItem('web-token')
            window.sessionStorage.removeItem('web-account')
            window.sessionStorage.removeItem('web-token')

            this.$store.state.account.password = this.userInfo.newPassword
            // console.log('1')
          } else {
            this.$message.error(data.message)
          }
        }).catch((err) => {
          this.$message.error('请求错误，请稍后再试:', err)
        })
      })
    },
    login () {
      this.$router.replace('/login')
    },
    logout () {
      this.$store.dispatch('logout').then(() => {
        this.$router.replace('/login')
      })
    }
  }

}
</script>

<style scoped>
h1,
h2,
h3,
h4 {
  margin: 0;
}

.header {
  background-color: darkturquoise;
  color: aliceblue;
  height: 70px;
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
}
</style>
