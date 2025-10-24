import axios from "axios";
import { Encrypt } from "@/utils/Encrypt";
// java服务器端的请求
// const baseURL = "http://118.31.165.150:5520";

// const baseURL = "http://172.31.233.204:5520";
 const baseURL = "http://localhost:5520";
// const baseURL = 'http://172.29.38.85:5520'

const instance = axios.create({
  baseURL: baseURL,
  timeout: 30 * 1000,
  // headers: {
  //   'Content-Type': 'application/json;charset=UTF-8'
  // }
});

// 拦截器设置（当前为空）
instance.interceptors.request.use(
  function (config) {
    // 获取 sessionStorage 下的web-account字段
    let webAccount = sessionStorage.getItem("web-account");
    if (webAccount != null) {
      let account = JSON.parse(Encrypt.decrypt(webAccount));
      // 配置header里面的token字段为account
      config.headers['token'] = account.token; // 假设 token 存储在账户信息的 token 属性中

    }
    return config;
  },
  function (error) {
    return Promise.reject(error);
  }
);

// response 拦截器
// 可以在接口响应后统一处理结果
instance.interceptors.response.use(
  response => {
      let res = response.data;

      // 兼容服务端返回的字符串数据
      // if (typeof res === 'string') {
      //     res = res ? JSON.parse(res) : res
      // }
      // if(res.code === '401') {
      //     router.push('/login')
      // }
      return res;
  },
  error => {
      console.error('response error: ' + error) // for debug
      return Promise.reject(error)
  }
)

export default instance;
