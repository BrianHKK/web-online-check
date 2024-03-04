import axios from "axios";

// python服务器端的请求
// const baseURL = 'http://43.139.73.163:5530'
// const baseURL = 'http://127.0.0.1:5530'

// const baseURL = "http://172.31.233.204:5530";
const baseURL = "http://118.31.165.150:5530";

// const baseURL = 'http://172.31.233.204:5530'

const instance = axios.create({
  baseURL: baseURL,
  timeout: 30 * 1000,
  headers: {
    "Content-Type": "application/json;charset=UTF-8",
  },
});

export default instance;
