import axios from "axios";

// python服务器端的请求
// const baseURL = 'http://43.139.73.163:5010'
// const baseURL = "http://localhost:5010";
const baseURL = 'http://172.29.38.85:5010'
// const baseURL = "http://172.31.233.204:5010";
// const baseURL = 'http://118.31.165.150:5010'


const instance = axios.create({
  baseURL: baseURL,
  timeout: 120 * 1000,
  headers: {
    // "Content-Type": "application/json;charset=UTF-8",
  },
});

export default instance;
