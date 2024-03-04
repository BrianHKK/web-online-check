module.exports = {
  presets: [
    ["@vue/app", {
      targets: {
        browsers: ["last 2 versions", "safari >= 7"]
      }
    }],
    "@babel/preset-typescript"
  ],
  plugins: [
    "@babel/plugin-transform-runtime"
  ]
}