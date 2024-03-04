<template>
  <div class="container">403 页面无权访问，<p @click="handleClick">点我返回</p></div>
</template>

<script setup>
import { useRouter } from "vue-router";

const router = useRouter();

function handleClick() {
  const userType = JSON.parse(localStorage.getItem("user-type") || "{}");
  if(userType === 0) {
    router.push("/");
  } else if(userType === 1) {
    router.push("/teacher/home");
   } else {
    router.push("/login");
  }
}
</script>
<style scoped>
.container{
  height: 80vh;
  font-size: 48px;
  display:flex;
  justify-content: center;
  align-items: center;
}
p{
  color: #0f9876;
  cursor: pointer;
  text-decoration: underline;
}
</style>
