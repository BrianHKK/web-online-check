// import { createApp } from "vue";
// import App from "./App.vue";
// import router from "./router";
// import store from "./store";

// createApp(App).use(store).use(router).mount("#app");
import { createApp } from 'vue'
import ElementPlus from 'element-plus'
import * as ElementPlusIconsVue from '@element-plus/icons-vue'
// import zhCn from 'element-plus/lib/locale/lang/zh-cn'
import App from '@/App.vue'
import router from '@/router'
import store from '@/store'
import axios from 'axios'

axios.defaults.baseURL = 'http://localhost:5520' // 设置请求基地址
// axios.defaults.baseURL = 'http://172.29.38.85:5520' // 设置请求基地址
// axios.defaults.baseURL = 'http://118.31.165.150:5520' // 设置请求基地址

//axios.defaults.baseURL = 'http://172.31.233.204:5520' // 设置请求基地址

// axios.defaults.baseURL = "http://172.31.233.204:5520"; // 设置请求基地址

const app = createApp(App);
app.use(router);
app.use(store);
app.use(ElementPlus);
// 注册element-plus的图标
for (const [key, component] of Object.entries(ElementPlusIconsVue)) {
  app.component(key, component)
}
app.mount("#app");
