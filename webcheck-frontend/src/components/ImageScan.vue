<template>
  <div style="display: flex; align-items: center">
    <el-upload
      :action="baseURL + '/file/upload'"
      v-model:file-list="fileList"
      list-type="text"
      :on-success="handlePictureSuccess"
      style="margin-right: 10px"
      :show-file-list="false"
    >
      <el-button type="primary">上传图片</el-button>
    </el-upload>
    <el-button
      type="success"
      @click="ocr()"
      :disabled="!form.picture"
      v-loading="loading"
      >开始识别</el-button
    >
    <el-button type="info" @click="reset">重置</el-button>
  </div>
  <div class="demo-image__error">
    <div class="block">
      <span class="demonstration">上传图片</span>
      <el-image
        style="width: 500px; height: 500px"
        :src="
          form.picture
            ? form.picture
            : 'https://www.ils.com.tw/zh/Up_files/webskin/RWD/include/images/type3album_blank.png'
        "
        fit="contain"
        :preview-src-list="[form.picture]"
      />
    </div>
    <div class="block">
      <span class="demonstration">识别结果</span>
      <el-image
        style="width: 500px; height: 500px"
        :src="
          form.result
            ? form.result
            : 'https://www.ils.com.tw/zh/Up_files/webskin/RWD/include/images/type3album_blank.png'
        "
        fit="contain"
        :preview-src-list="[form.result]"
      />
    </div>
  </div>
  <el-row style="display: flex; align-items: center">
    <h3>详细结果</h3>
    <el-tooltip placement="top">
      <template #content
        >结果格式为“文字 | 置信度”<br />成绩会在内容变更后自动生成</template
      >
      <el-icon
        ><QuestionFilled style="width: 1.2em; height: 1.2em; margin-left: 4px"
      /></el-icon>
    </el-tooltip>
  </el-row>

  <el-form
    :model="form"
    label-width="80px"
    :rules="rules"
    ref="formRef"
    :inline="true"
  >
    <el-row>
      <el-row>
        <el-form-item label="学号" prop="userId">
          <el-input
            v-model="form.userId"
            placeholder="学号"
            style="width: 160px"
            :class="{ 'green-border': isValidUserId }"
          ></el-input>
          <el-form-item :label="null" prop="a">
            <el-input
              v-model="form.a[userId_index]"
              style="width: 83px"
              disabled
            ></el-input>
          </el-form-item>
        </el-form-item>
      </el-row>
      <el-row>
        <el-form-item label="名字" prop="username">
          <el-input
            v-model="form.username"
            placeholder="名字"
            style="width: 160px"
            :class="{ 'green-border': isValidUsername }"
          ></el-input>
          <el-form-item :label="null" prop="a">
            <el-input
              v-model="form.a[username_index]"
              style="width: 83px"
              disabled
            ></el-input>
          </el-form-item>
        </el-form-item>
      </el-row>
      <el-form-item label="成绩" prop="score">
        <el-input v-model="form.score" placeholder="成绩"></el-input>
      </el-form-item>
    </el-row>
    <el-row>
      <el-form-item
        v-for="index in 30"
        :key="index"
        :label="`第${index}题`"
        :prop="`q.${index}`"
        :class="getInputClass(index)"
        :rules="rules.q()"
      >
        <el-input
          v-model="form.q[index]"
          :placeholder="`第${index}题`"
          style="width: 75px"
          @change="check()"
          :class="{ 'green-border': isValidInput[index] }"
        ></el-input>
        <el-form-item :label="null" prop="a">
          <el-input
            v-model="form.a[index]"
            style="width: 83px"
            disabled
          ></el-input>
        </el-form-item>
      </el-form-item>
    </el-row>
  </el-form>
  <el-button type="primary" @click="save">保存数据</el-button>
</template>

<script>
import instance from "@/api/instance/javaserver";
import instanceOCR from "@/api/instance/ocrServer";
import { ref } from "vue";

export default {
  data() {
    return {
      path: "", // 图片文件
      form: {
        q: [],
        a: [],
        answer: "",
      },
      userId_index: null,
      username_index: null,
      answer: [], // 答案
      character: [], // 扫描字母
      baseURL: "",
      accuracy: [],
      isValidInput: [],
      rules: {
        userId: [{ validator: this.validateUserId, trigger: "blur" }],
        username: [{ validator: this.validateUsername, trigger: "blur" }],
        // score: [{ required: true, message: "请输入成绩", trigger: "blur" }],
        // 动态生成学号的校验规则
        q: () => [{ validator: this.validateInput, trigger: "blur" }],
      },
    };
  },
  setup() {
    const loading = ref(false);
    const activeName = ref("first");
    return {
      loading,
      activeName,
    };
  },
  created() {
    this.baseURL = instance.defaults.baseURL;
    // 获取答案
    instance.get("/paperAnswer/selectById/1").then((res) => {
      let answerStr = res.data.answer; // ABC
      for (let i = 0; i < answerStr.length; i++) {
        this.answer[i + 1] = answerStr[i]; // {1: A, 2: B, 3: C}
      }
    });
  },
  methods: {
    getInputClass(index) {
      return {
        "red-text": this.form.a[index] < 0.8, // 如果准确值低于0.8，返回'red-text'类名，否则返回空
      };
    },
    // 保存按钮
    save() {
      this.$refs.formRef.validate((valid) => {
        this.form.semester = "202402";
        this.form.description = "第一次随堂测试";
        // 重置answer，否则answer会一直接下去
        this.form.answer = "";
        for (let i = 1; i < this.form.q.length; i++) {
          if (this.form.q[i] === undefined || this.form.q[i] === "") {
            this.form.answer += " ";
          } else {
            this.form.answer += this.form.q[i];
          }
        }
        if (valid) {
          instance({
            url: "/paper/add",
            method: "POST",
            data: this.form,
          }).then((res) => {
            if (res.status === 200) {
              // 表示成功保存
              this.$message.success("保存成功");
            } else {
              this.$message.error(res.message); // 弹出错误的信息
            }
          });
        }
      });
    },
    // eslint-disable-next-line no-unused-vars
    handlePictureSuccess(response, file, fileList) {
      // 把picture换成上传图片的链接
      this.form.picture = response.data;
      this.path = file.name;
    },
    // 重置按钮
    reset() {
      this.form = {
        q: [],
        a: [],
        answer: "",
      };
      this.isValidUserId = false;
      this.isValidUsername = false;
      this.isValidInput = [];
      this.loading = false;
    },
    // 调用paddleOCR识别纸卷
    ocr() {
      this.loading = true;
      instanceOCR
        .post("/ocr", { path: this.path })
        .then((res) => {
          if (res.status == 200) {
            this.$message.success("识别完成");
            this.form.result =
              this.baseURL + "/file/download/" + res.data[0].response;
            // 遍歷數組
            for (let i = 0; i < res.data[1].data.length; i++) {
              // 提取每个元素中的文字
              this.character[i] = res.data[1].data[i][1][0];
              this.accuracy[i] = res.data[1].data[i][1][1];
              // console.log(this.character[i])
              // console.log(this.isChinese(this.character[i]));
            }
            // console.log(this.character);
            this.getCharacter();
            this.save();
            this.check();
          } else {
            this.$message.error("识别失败，请检查服务器");
          }
          this.loading = false;
        })
        .catch((error) => {
          console.error("Error:", error);
        });
    },
    // 把读到的文字对选项进行匹配
    getCharacter() {
      // 遍历文字数组
      for (let i = 0; i < this.character.length; i++) {
        if (this.character[i] === "10" && this.character[i + 1] === "答案") {
          // 匹配1到10的选择题
          let qNum = 1;
          i = i + 2;
          for (let j = i; j < i + 10; j++) {
            this.form.q[qNum] = this.character[j];
            this.form.a[qNum++] = this.accuracy[j];
          }
          // 匹配11到20的选择题
        } else if (
          this.character[i] === "20" &&
          this.character[i + 1] === "答案"
        ) {
          let qNum = 11;
          i = i + 2;
          for (let j = i; j < i + 10; j++) {
            this.form.q[qNum] = this.character[j];
            this.form.a[qNum++] = this.accuracy[j];
          }
          // 匹配21到30的选择题
        } else if (
          this.character[i] === "30" &&
          this.character[i + 1] === "答案"
        ) {
          let qNum = 21;
          i = i + 2;
          for (let j = i; j < i + 10; j++) {
            this.form.q[qNum] = this.character[j];
            this.form.a[qNum++] = this.accuracy[j];
          }
        }
        // 匹配学号，找到长度为10的字符串
        if (this.character[i].length === 10) {
          this.form.userId = this.character[i];
          this.form.a[i] = this.accuracy[i];
          this.userId_index = i;
        }
        // 匹配姓名，找到是中文且不是'题号'和'答案'的字符串
        if (
          this.isChinese(this.character[i]) === true &&
          this.character[i] !== "题号" &&
          this.character[i] !== "答案"
        ) {
          this.form.username = this.character[i];
          this.form.a[i] = this.accuracy[i];
          this.username_index = i;
        }
      }
    },
    // 函数用于检查字符串是否为中文字符
    isChinese(str) {
      return /^[\u4E00-\u9FA5]+$/.test(str);
    },
    isNumericString(str) {
      // 使用正则表达式匹配字符串是否仅由数字字符组成
      return /^\d+$/.test(str);
    },
    // 校验答案
    check() {
      let correctNum = 0; // 正确数
      let correct_arr = [];
      let wrong_arr = [];
      for (let i = 1, j = 0, k = 0; i < this.answer.length; i++) {
        if (this.answer[i] === this.form.q[i]) {
          correctNum++;
          correct_arr[j++] = i;
        } else {
          wrong_arr[k++] = i;
        }
      }
      this.form.correct = correct_arr.join(",");
      this.form.wrong = wrong_arr.join(",");
      this.form.score = correctNum + "/30"; // 返回成绩
    },
    validateInput(rule, value, callback) {
      // 使用正则表达式匹配`.`后面的数字
      const match = rule.field.match(/\.(\d+)/);
      let index;
      if (match) {
        index = match[1];
      }
      this.isValidInput[index] = false;
      // 如果输入值不是 A、B、C 或 D，则触发错误消息
      if (!/^[A-D]$/.test(value) && value) {
        this.isValidInput[index] = false;
        callback(new Error("请输入 A、B、C、D 或留空"));
      } else {
        if(value) {
          this.isValidInput[index] = true;
        }
        callback(); // 通过验证
      }
    },
    validateUserId(rule, value, callback) {
      if (!value) {
        this.isValidUserId = false;
        callback(new Error("请输入学号"));
        return;
      }
      if (!this.isNumericString(value)) {
        this.isValidUserId = false;
        callback(new Error("此学号不存在"));
        return;
      }
      let flag = null;
      instance.get("/user/CheckUserId/" + this.form.userId).then((res) => {
        if (res.status == 200) {
          flag = res.data;
          if (flag === false) {
            this.isValidUserId = false;
            callback(new Error("此学号不存在"));
          } else {
            this.isValidUserId = true;
            callback(); // 通过验证
          }
        } else {
          this.$message.error("请求失败，请检查服务器");
        }
      });
    },
    validateUsername(rule, value, callback) {
      if (!value) {
        this.isValidUsername = false;
        callback(new Error("请输入姓名"));
        return;
      }
      if (value.includes("/")) {
        this.isValidUsername = false;
        callback(new Error("此姓名不存在"));
        return;
      }
      let flag = null;
      instance.get("/user/CheckUsername/" + this.form.username).then((res) => {
        if (res.status == 200) {
          flag = res.data;
          if (flag === false) {
            this.isValidUsername = false;
            callback(new Error("此姓名不存在"));
          } else {
            this.isValidUsername = true;
            callback(); // 通过验证
          }
        } else {
          this.$message.error("请求失败，请检查服务器");
        }
      });
    },
  },
};
</script>

<style lang="scss" scoped>
.demo-image__error .block {
  margin-top: 10px;
  padding: 15px 0;
  text-align: center;
  border-right: solid 1px var(--el-border-color);
  display: inline-block;
  width: 49%;
  box-sizing: border-box;
  vertical-align: top;
  border: 1px solid gray;
}
.demo-image__error .demonstration {
  display: block;
  color: var(--el-text-color-secondary);
  font-size: 14px;
  margin-bottom: 20px;
}
.demo-image__error .el-image {
  padding: 0 5px;
  max-width: 500px;
  max-height: 500px;
  width: 100%;
  height: 200px;
}

.demo-image__error .image-slot {
  display: flex;
  justify-content: center;
  align-items: center;
  width: 100%;
  height: 100%;
  background: var(--el-fill-color-light);
  color: var(--el-text-color-secondary);
  font-size: 30px;
}
.demo-image__error .image-slot .el-icon {
  font-size: 30px;
}
//修改输入框字体颜色
.red-text {
  :deep .el-input .el-input__inner {
    color: red;
  }
}
</style>

<style>
.green-border .el-input__inner {
  border-color: green !important;
}
</style>
