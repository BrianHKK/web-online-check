// eslint-disable-next-line no-undef
const {
  defineConfig
} = require("@vue/cli-service");
// const path = require('path')
// const fs = require('fs')

const CDN = {
  css: [
    // "https://cdn.bootcdn.net/ajax/libs/normalize/8.0.1/normalize.min.css",
    // "https://unpkg.com/element-plus@1.2.0-beta.6/theme-chalk/index.css",
    // "https://unpkg.com/driver.js/dist/driver.min.css",
    // "https://unpkg.com/element-plus/lib/theme-chalk/el-icon.css",

    // 2023.10.11 取消，转校内
    "https://unpkg.com/element-plus@1.2.0-beta.6/theme-chalk/index.css",
    "https://cdn.bootcdn.net/ajax/libs/driver.js/0.9.8/driver.min.css",
    // "http://172.31.233.204/assets/element-plus.css",
    // "http://172.31.233.204/assets/driver.css",


  ],
  js: [
    "https://cdn.bootcdn.net/ajax/libs/vue/3.2.6/vue.global.js",
    "https://cdn.bootcdn.net/ajax/libs/vue-router/4.0.11/vue-router.global.js",
    "https://cdn.bootcdn.net/ajax/libs/vuex/4.0.2/vuex.global.js",
    "https://cdn.bootcdn.net/ajax/libs/axios/0.21.4/axios.js",
    "https://unpkg.com/element-plus@1.2.0-beta.6/dist/index.full.js",
    "https://unpkg.com/@element-plus/icons-vue",
    "https://cdn.bootcdn.net/ajax/libs/driver.js/0.9.8/driver.min.js",
    // "https://unpkg.com/element-plus@1.2.0-beta.6/lib/locale/lang/zh-cn.js",

    // "http://172.31.233.204/assets/vue.js",
    // "http://172.31.233.204/assets/vue-router.js",
    // "http://172.31.233.204/assets/vuex.js",
    // "http://172.31.233.204/assets/axios.js",
    // "http://172.31.233.204/assets/element-plus.js",
    // "http://172.31.233.204/assets/icons-vue.js",
    // "http://172.31.233.204/assets/driver.js",
    // "http://172.31.233.204/assets/element-zh.js",
  ],
};
let objExternals = {
  vue: "Vue",
  axios: "axios",
  vuex: "Vuex",
  "vue-router": "VueRouter",
  "element-plus": "ElementPlus",
  "zh-cn": "zhCn",
};

// eslint-disable-next-line no-undef
module.exports = defineConfig({
  publicPath: "/webcheck/",

  transpileDependencies: true,
  // lintOnSave: false, // 语法检查
  chainWebpack: (config) => {
    // 配置，将当前页定义的cdn值传到主页面（index.html）
    config.plugin("html").tap((args) => {
      // 这里我是除本地环境，其余均使用CDN，可自己选择是否配置
      // args[0].cdn = process.env.VUE_APP_STAGE === "LOCAL" ? {} : CDN;
      args[0].cdn = CDN;
      return args;
    });
    config.module
      .rule("ts")
      .test(/\.ts$/)
      .use("babel-loader")
      .loader("babel-loader")
      .options({
        presets: ["@babel/preset-env", "@babel/preset-typescript"],
      })
      .end();
  },
  configureWebpack: {
    // 定义webpack打包配置
    // externals: process.env.VUE_APP_STAGE === "LOCAL" ? {} : objExternals,
    externals: objExternals,
  },
  css: {
    // extract: {
    //   filename: 'css/[name].[contenthash:8].css', // 将样式打包到单独的 CSS 文件中
    // },
    loaderOptions: {
      sass: {
        // eslint-disable-next-line no-undef
        implementation: require("sass"), // 将 `node-sass` 改为 `sass`
      },
      scss: {
        // eslint-disable-next-line no-undef
        implementation: require("sass"), // 将 `node-sass` 改为 `sass`
      },
    },
  },
  // devServer: {
  //   https: true,
  //   historyApiFallback: true,
  //   allowedHosts: "all",
  //   client: {
  //     webSocketTransport: 'ws'
  //   },
  //   https: {
  //     cert: fs.readFileSync(path.join(__dirname, './cert.crt')), // 此处路径为自己项目实际为准
  //     key: fs.readFileSync(path.join(__dirname, './cert.key'))  // 此处路径为自己项目实际为准
  //   }
  // },
});