<template>
  <div class="all">
    <el-container>
      <el-header class="header" height="70px"><WebHeader /></el-header>
      <el-main class="main"><router-view></router-view></el-main>
    </el-container>
  </div>
</template>
<script>
import WebHeader from "./Header.vue";
export default {
  components: {
    WebHeader,
  },
};
</script>
<style scoped>
.all {
  width: 100%;
  font-family: "Avenir", Helvetica, Arial, sans-serif;  
  -webkit-font-smoothing: antialiased;
  -moz-osx-font-smoothing: grayscale;
}

.header {
  background-color: darkturquoise!important;
  color: aliceblue;
  height: 70px;
  box-shadow: rgba(0, 0, 0, 0.24) 0px 3px 8px;
}

.main{
  padding: 20px 0;
}

/* *{
  padding: 0;
  margin: 0;
} */
</style>
