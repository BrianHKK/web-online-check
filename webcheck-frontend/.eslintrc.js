// module.exports = {
//   root: true,
//   env: {
//     node: true,
//   },
//   extends: [
//     "plugin:vue/vue3-essential",
//     "eslint:recommended",
//     "plugin:prettier/recommended",
//   ],
//   parserOptions: {
//     parser: "@babel/eslint-parser",
//   },
//   rules: {
//     "no-console": process.env.NODE_ENV === "production" ? "warn" : "off",
//     // "no-debugger": process.env.NODE_ENV === "production" ? "warn" : "off",
//     // allow async-await
//     "generator-star-spacing": "off",
//     // allow debugger during development
//     "no-debugger": process.env.NODE_ENV === "production" ? "error" : "off",
//   },
// };
// https://eslint.org/docs/user-guide/configuring

module.exports = {
  root: true,
  // parser: "babel-eslint",
  parserOptions: {
    parser: "@babel/eslint-parser",
    ecmaVersion: "2018",
    sourceType: "module",
    allowImportExportEverywhere: true,
    requireConfigFile: false,
    // ecmaVersion: 2018, // 如果你使用了ES2017或更新版本的语法,需要设置ecmaVersion为2017或更新版本
    // },
  },

  // 定义已经通过cdn方式导入的全局变量
  globals: {
    CryptoJS: true,
    ElementPlusIconsVue: true,
    Driver: true,
  },
  env: {
    browser: true,
  },
  // extends: [
  //   // https://github.com/vuejs/eslint-plugin-vue#priority-a-essential-error-prevention
  //   // consider switching to `plugin:vue/strongly-recommended` or `plugin:vue/recommended` for stricter rules.
  //   // "plugin:vue/vue3-essential",
  //   "plugin:vue/recommended",
  //   // https://github.com/standard/standard/blob/master/docs/RULES-en.md
  //   'standard',
  // ],
  extends: [
    "plugin:vue/vue3-essential",
    "eslint:recommended",
    // '@vue/eslint-config-typescript',
    // "@vue/eslint-config-prettier/skip-formatting",
  ],
  // required to lint *.vue files
  plugins: ["vue"],
  // add your custom rules here
  rules: {
    // allow async-await
    "generator-star-spacing": "off",
    // allow debugger during development
    // "no-debugger": process.env.NODE_ENV === "production" ? "error" : "off",
    "linebreak-style": [0, "error", "windows"],
    // Vue3规则：允许多个子元素
    "vue/no-multiple-template-root":'off' 

  },
};
