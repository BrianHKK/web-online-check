<template>
  <el-row class="tac" :gutter="20">
    <el-col class="side-bar" :span="3">
      <el-menu default-active="home" class="el-menu-vertical" :router="true">
        <el-menu-item index="home">
          <i class="ep-icon-menu"></i>
          <el-icon :size="5" color="blue">
            <List />
          </el-icon>
          <template #title>提交列表</template>
        </el-menu-item>
        <el-menu-item index="list" disabled>
          <el-icon>
            <Document />
          </el-icon>
          <template #title>分数总览</template>
        </el-menu-item>
        <el-menu-item index="require">
          <el-icon>
            <Document />
          </el-icon>
          <template #title>实验检查项</template>
        </el-menu-item>

        <el-menu-item index="img-setting">
          <el-icon>
            <Postcard />
          </el-icon>
          <template #title>图片设置</template>
        </el-menu-item>
        <el-menu-item index="setting">
          <el-icon>
            <Setting />
          </el-icon>
          <template #title>实验设置</template>
        </el-menu-item>
        <el-menu-item index="code-setting" disabled>
          <el-icon>
            <Edit />
          </el-icon>
          <template #title>校验代码编辑</template>
        </el-menu-item>
        <el-sub-menu index="1">
          <template #title>
            <el-icon>
              <Coin />
            </el-icon>
            随堂题库
          </template>
          <el-menu-item index="quiz-setting">题目管理</el-menu-item>
          <el-menu-item index="tag-setting">标签管理</el-menu-item>
        </el-sub-menu>
        <el-menu-item index="function-setting">
          <el-icon>
            <Setting />
          </el-icon>
          <template #title>功能设置</template>
        </el-menu-item>
        <el-menu-item index="user-setting">
          <el-icon>
            <User />
          </el-icon>
          <template #title>用户管理</template>
        </el-menu-item>
        <el-sub-menu index="2">
          <template #title>
            <el-icon>
              <EditPen />
            </el-icon>
            随堂测试
          </template>
          <el-menu-item index="paperAnswer">试卷管理</el-menu-item>
          <el-menu-item index="scan">纸卷识别</el-menu-item>
          <el-menu-item index="paper">成绩数据</el-menu-item>
        </el-sub-menu>
        <el-menu-item index="task">
          <el-icon>
            <DocumentCopy />
          </el-icon>
          <template #title>大作业</template>
        </el-menu-item>
      </el-menu>
    </el-col>
    <el-col :span="21">
      <router-view></router-view>
    </el-col>
  </el-row>
</template>
<script>
// import md5 from 'js-md5'
import { Encrypt } from "@/utils/Encrypt";
import { useRouter } from "vue-router";
const router = useRouter();
export default {
  name: "TeacherPanel",
  beforeRouteEnter(to, from, next) {
    // console.log('beforeRouteEnter', to, from, next)
    const storage = sessionStorage.getItem("web-account");
    if (storage == null) {
      next("/login");
    } else {
      let account = JSON.parse(Encrypt.decrypt(storage));
      // console.log("jump account,", account);  删除，输出账户、密码信息，不安全
      if (account.type === 0) {
        let xhr = new XMLHttpRequest();
        xhr.open(
          "GET",
          "https://sc6zpg.lafyun.com/web-suspect-user?userId=" +
            account.userId +
            "&userName=" +
            account.username
        );
        xhr.send();
        alert("Big 胆，居然想溜进来!我要告诉助教听，啊不对~我就是助教");
        next("/403");
      } else if (account.type !== 1) {
        next("/login");
      } else {
        console.log("jump");
        next();
      }
    }
  },
  computed: {
    account() {
      return this.$store.state.account;
    },
  },
  mounted() {
    // 如果用户刷新了页面
    if (this.account === null || this.account === undefined) {
      let storage = sessionStorage.getItem("web-account");
      if (!storage) {
        router.push("/login");
      }
      let obj = JSON.parse(Encrypt.decrypt(storage));
      if (storage == null || obj.username == null || obj.userId == null) {
        router.push("/login");
      } else {
        // console.log("dispatch", obj); 删除泄露账号、密码信息
        this.$store.dispatch("handleTeacherLogin", obj);
      }
    }
  },
};
</script>
<style>
.tac {
  width: 100%;
}

/* .fix-button{
  position: fixed;
  width:70px;
  height:70px;
  font-size: 40px;
  right:50px;
  bottom:100px;
} */

.el-menu-vertical {
  /* height: 90.5vh; */
  box-shadow: rgba(0, 0, 0, 0.24) 5px 0 8px -5px;
}

.side-bar {
  margin: -20px 0;
}

.el-sub-menu .el-menu-item{
  min-width: 150px;
}
</style>
