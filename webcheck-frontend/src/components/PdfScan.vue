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
      <el-button type="primary">上传PDF</el-button>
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
  <div v-for="index in count" :key="index">
    <h3>识别结果{{ index }}</h3>
    <div class="demo-image__error">
      <div class="block">
        <span class="demonstration">识别结果</span>
        <el-image
          style="width: 1200px; height: 500px"
          :src="
            form.result_arr[index - 1]
              ? form.result_arr[index - 1]
              : 'https://www.ils.com.tw/zh/Up_files/webskin/RWD/include/images/type3album_blank.png'
          "
          fit="contain"
          :preview-src-list="[form.result_arr[index - 1]]"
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
          ><QuestionFilled
            style="width: 1.2em; height: 1.2em; margin-left: 4px"
        /></el-icon>
      </el-tooltip>
    </el-row>

    <el-form
      :model="form"
      label-width="80px"
      :rules="rules"
      :ref="`formRef${index - 1}`"
      :inline="true"
    >
      <el-row>
        <el-row>
          <el-form-item
            label="用户ID"
            :prop="`userId_arr.${index - 1}`"
            :rules="rules.userId_arr(index - 1)"
          >
            <el-input
              v-model="form.userId_arr[index - 1]"
              placeholder="用户ID"
              style="width: 160px"
              :class="{ 'green-border': isValidUserId[index - 1] }"
            ></el-input>
            <el-form-item :label="null" prop="a">
              <el-input
                v-model="form.a[index - 1][userId_index[index - 1]]"
                style="width: 83px"
                disabled
              ></el-input>
            </el-form-item>
          </el-form-item>
        </el-row>
        <el-row>
          <el-form-item
            label="名字"
            :prop="`username_arr.${index - 1}`"
            :rules="rules.username_arr()"
          >
            <el-input
              v-model="form.username_arr[index - 1]"
              placeholder="名字"
              style="width: 160px"
              :class="{ 'green-border': isValidUsername[index - 1] }"
            ></el-input>
            <el-form-item :label="null" prop="a">
              <el-input
                v-model="form.a[index - 1][username_index[index - 1]]"
                style="width: 83px"
                disabled
              ></el-input>
            </el-form-item>
          </el-form-item>
        </el-row>
        <el-form-item label="成绩" :prop="`score_arr.${index - 1}`">
          <el-input
            v-model="form.score_arr[index - 1]"
            placeholder="成绩"
          ></el-input>
        </el-form-item>
      </el-row>
      <el-row>
        <el-form-item
          v-for="j in 30"
          :key="j"
          :label="`第${j}题`"
          :prop="`q.${index - 1}.${j}`"
          :class="getInputClass(index - 1, j)"
          :rules="rules.q()"
        >
          <el-input
            v-model="form.q[index - 1][j]"
            :placeholder="`第${j}题`"
            style="width: 75px"
            @change="check(index - 1)"
            :class="{ 'green-border': isValidInput[index - 1][j] }"
          ></el-input>
          <el-form-item :label="null" prop="a">
            <el-input
              v-model="form.a[index - 1][j]"
              style="width: 83px"
              disabled
            ></el-input>
          </el-form-item>
        </el-form-item>
      </el-row>
    </el-form>
    <el-button type="primary" @click="save(index - 1)">保存数据</el-button>
  </div>
</template>

<script>
import instance from "@/api/instance/javaserver";
import instanceOCR from "@/api/instance/ocrPdfServer";
import { ref } from "vue";

export default {
  data() {
    return {
      path: "", // 图片文件
      form: {
        q: [[]],
        a: [[]],
        result_arr: [],
        userId_arr: [],
        username_arr: [],
        score_arr: [],
        correct_arr: [],
        wrong_arr: [],
        answer: "",
      },
      userId_index: [],
      username_index: [],
      answer: [], // 答案
      character: [[]], // 扫描字母
      accuracy: [[]],
      count: 0,
      baseURL: "",
      isValidUserId: [],
      isValidUsername: [],
      isValidInput: [[]],
      rules: {
        // 动态生成校验规则
        userId_arr: () => [{ validator: this.validateUserId, trigger: "blur" }],
        username_arr: () => [
          { validator: this.validateUsername, trigger: "blur" },
        ],
        // score_arr: function () {
        //   return [
        //     {
        //       required: true,
        //       message: `请输入成绩`,
        //       trigger: "blur",
        //     },
        //   ];
        // },
        q: () => [{ validator: this.validateInput, trigger: "blur" }],
      },
    };
  },
  setup() {
    const loading = ref(false);
    return {
      loading,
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
    this.isValidInput = [];
    for (let i = 0; i < 30; i++) {
      this.isValidInput[i] = []; // 初始化内部数组
    }
  },
  methods: {
    getInputClass(index, j) {
      return {
        "red-text": this.form.a[index][j] < 0.8, // 如果准确值低于0.8，返回'red-text'类名，否则返回空
      };
    },
    // 保存按钮
    save(index) {
      this.$refs["formRef" + index].validate((valid) => {
        this.form.userId = this.form.userId_arr[index];
        this.form.username = this.form.username_arr[index];
        this.form.score = this.form.score_arr[index];
        this.form.result = this.form.result_arr[index];
        this.form.correct = this.form.correct_arr[index];
        this.form.wrong = this.form.wrong_arr[index];
        this.form.semester = "202402";
        this.form.description = "第一次随堂测试";
        // 重置answer，否则answer会一直接下去
        this.form.answer = "";
        for (let i = 1; i < this.form.q[index].length; i++) {
          if (
            this.form.q[index][i] === undefined ||
            this.form.q[index][i] === ""
          ) {
            this.form.answer += " ";
          } else {
            this.form.answer += this.form.q[index][i];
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
        q: [[]],
        a: [[]],
        result_arr: [],
        userId_arr: [],
        username_arr: [],
        score_arr: [],
        correct_arr: [],
        wrong_arr: [],
        answer: "",
      };
      this.userId_index = [];
      this.username_index = [];
      this.isValidUserId = [];
      this.isValidUsername = [];
      this.isValidInput = [];
      for (let i = 0; i < 30; i++) {
        this.isValidInput[i] = []; // 初始化内部数组
      }
      this.character = [[]];
      this.accuracy = [[]];
      this.count = 0;
      this.loading = false;
    },
    // 调用paddleOCR识别纸卷
    ocr() {
      this.loading = true;
      instanceOCR
        .post("/ocr_pdf", { file: this.path })
        .then((res) => {
          if (res.status == 200) {
            this.$message.success("识别完成");
            for (let i = 0; i < res.data.response.length; i++) {
              this.form.result_arr[i] =
                instance.defaults.baseURL +
                `/file/download/result_page_${i}.jpg`;
            }
            // 确保数组已正确初始化
            this.character = [];
            this.accuracy = [];
            // 遍歷數組
            for (let i = 0; i < res.data.response.length; i++) {
              this.character[i] = []; // 初始化内部数组
              this.accuracy[i] = []; // 初始化内部数组
              for (let j = 0; j < res.data.response[i].length; j++) {
                // 提取每个元素中的文字
                this.character[i][j] = res.data.response[i][j][1][0];
                this.accuracy[i][j] = res.data.response[i][j][1][1];
              }
            }
            this.getCharacter();
            for (let i = 0; i < this.count; i++) {
              this.$nextTick(() => {
                this.save(i);
                this.check(i);
              });
            }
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
      // 确保数组已正确初始化
      this.form.q = [];
      this.form.a = [];
      for (let i = 0; i < this.character.length; i++) {
        this.form.q[i] = []; // 初始化内部数组
        this.form.a[i] = []; // 初始化内部数组
        for (let j = 0; j < this.character[i].length; j++) {
          // 匹配1到10的选择题
          if (
            this.character[i][j] === "10" &&
            this.character[i][j + 1] === "答案"
          ) {
            let qNum = 1;
            j = j + 2;
            for (let k = j; k < j + 10; k++) {
              this.form.q[i][qNum] = this.character[i][k];
              this.form.a[i][qNum++] = this.accuracy[i][k];
            }
            // 匹配11到20的选择题
          } else if (
            this.character[i][j] === "20" &&
            this.character[i][j + 1] === "答案"
          ) {
            let qNum = 11;
            j = j + 2;
            for (let k = j; k < j + 10; k++) {
              this.form.q[i][qNum] = this.character[i][k];
              this.form.a[i][qNum++] = this.accuracy[i][k];
            }
            // 匹配21到30的选择题
          } else if (
            this.character[i][j] === "30" &&
            this.character[i][j + 1] === "答案"
          ) {
            let qNum = 21;
            j = j + 2;
            for (let k = j; k < j + 10; k++) {
              this.form.q[i][qNum] = this.character[i][k];
              this.form.a[i][qNum++] = this.accuracy[i][k];
            }
          }
          // 匹配学号，找到长度为10的字符串
          if (this.character[i][j].length === 10) {
            this.form.userId_arr[i] = this.character[i][j];
            this.form.a[i][j] = this.accuracy[i][j];
            this.userId_index[i] = j;
          }
          // 匹配姓名，找到是中文且不是'题号'和'答案'的字符串
          if (
            this.isChinese(this.character[i][j]) === true &&
            this.character[i][j] !== "题号" &&
            this.character[i][j] !== "答案"
          ) {
            this.form.username_arr[i] = this.character[i][j];
            this.form.a[i][j] = this.accuracy[i][j];
            this.username_index[i] = j;
          }
        }
      }
      this.count = this.form.q.length;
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
    check(index) {
      let correctNum = 0; // 正确数
      let correct_arr = [];
      let wrong_arr = [];
      for (let i = 1, j = 0, k = 0; i < this.answer.length; i++) {
        if (this.answer[i] === this.form.q[index][i]) {
          correctNum++;
          correct_arr[j++] = i;
        } else {
          wrong_arr[k++] = i;
        }
      }
      this.form.correct_arr[index] = correct_arr.join(",");
      this.form.wrong_arr[index] = wrong_arr.join(",");
      this.form.score_arr[index] = correctNum + "/30"; // 返回成绩
    },
    validateInput(rule, value, callback) {
      const match = rule.field.match(/q\.(\d+)\.(\d+)/);
      let index1, index2;
      if (match) {
        index1 = match[1]; // 提取第一个数字部分
        index2 = match[2]; // 提取第二个数字部分
      }
      this.isValidInput[index1][index2] = false;
      // 如果输入值不是 A、B、C 或 D，则触发错误消息
      if (!/^[A-D]$/.test(value) && value) {
        this.isValidInput[index1][index2] = false;
        callback(new Error("请输入 A、B、C、D 或留空"));
      } else {
        if (value) {
          this.isValidInput[index1][index2] = true;
        }
        callback(); // 通过验证
      }
    },
    validateUserId(rule, value, callback) {
      const match = rule.field.match(/\.(\d+)/);
      let index;
      if (match) {
        index = match[1];
      }
      if (!value) {
        this.isValidUserId[index] = false;
        callback(new Error("请输入学号"));
        return;
      }
      if (!this.isNumericString(value)) {
        this.isValidUserId[index] = false;
        callback(new Error("此学号不存在"));
        return;
      }
      let flag = null;
      this.isValidUserId[index] = false;
      instance.get("/user/CheckUserId/" + value).then((res) => {
        if (res.status == 200) {
          flag = res.data;
          if (flag === false) {
            this.isValidUserId[index] = false;
            callback(new Error("此学号不存在"));
          } else {
            this.isValidUserId[index] = true;
            callback(); // 通过验证
          }
        } else {
          this.$message.error("请求失败，请检查服务器");
        }
      });
    },
    validateUsername(rule, value, callback) {
      const match = rule.field.match(/\.(\d+)/);
      let index;
      if (match) {
        index = match[1];
      }
      if (!value) {
        this.isValidUsername[index] = false;
        callback(new Error("请输入姓名"));
        return;
      }
      if (value.includes("/")) {
        this.isValidUsername[index] = false;
        callback(new Error("此姓名不存在"));
        return;
      }
      let flag = null;
      this.isValidUsername[index] = false;
      instance.get("/user/CheckUsername/" + value).then((res) => {
        if (res.status == 200) {
          flag = res.data;
          if (flag === false) {
            this.isValidUsername[index] = false;
            callback(new Error("此姓名不存在"));
          } else {
            this.isValidUsername[index] = true;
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
  width: 99%;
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
  max-width: 1200px;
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
