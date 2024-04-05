<template>
  <div style="display: flex; align-items: center; margin-bottom: 10px">
    <p style="margin:0 10px 0 0; font-size: 14px;">选择试卷</p>
    <el-select
      v-model="form.semester"
      placeholder="学期"
      size="large"
      style="margin-right: 10px"
    >
      <el-option
        v-for="item in allSemester"
        :key="item"
        :label="item"
        :value="item"
      />
    </el-select>
    <el-select v-model="form.description" placeholder="概述" size="large">
      <el-option
        v-for="item in allDescription"
        :key="item"
        :label="item"
        :value="item"
      />
    </el-select>
  </div>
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
  <div style="display: flex; align-items: center">
    <p style="font-size: 14px">启用阈值算法</p>
    <el-tooltip placement="top">
      <template #content
        >根据数组中识别框的位置，先计算平均y坐标，再设定一个阈值，如果少于这个数，则视为同一行，然后每一行根据x坐标从左到右排列<br />可在右方设定阈值大小，默认为50<br />启用此功能请保证识别内容水平，否则可能会失效</template
      >
      <el-icon
        ><QuestionFilled style="width: 1.2em; height: 1.2em; margin-left: 4px"
      /></el-icon>
    </el-tooltip>
    <el-switch v-model="useThreshold" class="mb-2" style="margin-left: 15px" />
    <el-input
      v-model="threshold"
      placeholder="阈值"
      style="width: 70px; margin-left: 10px"
      :disabled="!useThreshold"
      size="small"
      type="number"
    ></el-input>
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
        v-for="index in totalQuestion"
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
      paper: [],
      allSemester: [],
      allDescription: [],
      path: "", // 图片文件
      form: {
        q: [],
        a: [],
        answer: "",
        semester: "202402",
        description: "第一次随堂测试",
      },
      userId_index: null,
      username_index: null,
      answer: [], // 答案
      character: [], // 扫描字母
      box: [],
      baseURL: "",
      accuracy: [],
      isValidInput: [],
      totalQuestion: 30, // 题目总数
      invaildName: ["题号", "答案", "学号", "姓名", "得分", "闭卷"], // 存放可能被当作名字的字符串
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
    const useThreshold = ref(true);
    const threshold = ref(50);
    return {
      loading,
      useThreshold,
      threshold,
    };
  },
  created() {
    this.baseURL = instance.defaults.baseURL;
    instance.get("/paperAnswer/selectAll").then((res) => {
      this.paper = res.data;
      for (let i = 0; i < this.paper.length; i++) {
        // 检查内容是否已经存在于数组中
        if (!this.allSemester.includes(this.paper[i].semester)) {
          this.allSemester.push(this.paper[i].semester);
        }
        if (!this.allDescription.includes(this.paper[i].description)) {
          this.allDescription.push(this.paper[i].description);
        }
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
        // 如果没有选择学期信息，则添加默认选项
        this.form.semester? this.form.semester : "202402";
        this.form.description ? this.form.description : "第一次随堂测试";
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
      this.character = [];
      this.accuracy = [];
      this.box = [];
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
              this.box[i] = res.data[1].data[i][0];
              this.character[i] = res.data[1].data[i][1][0];
              this.accuracy[i] = res.data[1].data[i][1][1];
            }
            // 根据数组中识别框的位置，重新排序
            if (this.useThreshold) {
              this.sortByCoordinates(this.box, this.threshold);
            }
            this.getCharacter();
            this.getAnswer();
            this.save();
            setTimeout(() => {
              this.check();
            }, 30);
            
          } else {
            this.$message.error("识别失败，请检查服务器");
          }
          this.loading = false;
        })
        .catch((error) => {
          console.error("Error:", error);
        });
    },
    sortByCoordinates(data, threshold = 50) {
      // 计算每个框的平均 y 坐标
      const avgYCoordinates = data.map((box) => {
        const [topLeft, topRight, bottomRight, bottomLeft] = box;
        const avgY =
          (topLeft[1] + topRight[1] + bottomRight[1] + bottomLeft[1]) / 4;
        return avgY;
      });

      const sortedData = [];
      const sortedCharacter = [];
      const sortedAccuracy = [];
      let currentRow = [];

      // 根据平均 y 坐标分组并排序
      for (let i = 0; i < data.length; i++) {
        if (currentRow.length === 0) {
          // 如果当前行为空，则直接添加第一个元素
          currentRow.push({ index: i, avgY: avgYCoordinates[i] });
        } else {
          // 判断是否在同一行
          if (Math.abs(avgYCoordinates[i] - currentRow[0].avgY) <= threshold) {
            // 在同一行，加入当前行
            currentRow.push({ index: i, avgY: avgYCoordinates[i] });
          } else {
            // 不在同一行，对当前行进行排序，然后加入结果数组
            currentRow.sort((a, b) => {
              // eslint-disable-next-line no-unused-vars
              const [aLeft, aRight] = data[a.index][0];
              // eslint-disable-next-line no-unused-vars
              const [bLeft, bRight] = data[b.index][0];
              return aLeft - bLeft; // 按照 x 坐标排序
            });
            sortedData.push(...currentRow.map((item) => data[item.index]));
            sortedCharacter.push(
              ...currentRow.map((item) => this.character[item.index])
            );
            sortedAccuracy.push(
              ...currentRow.map((item) => this.accuracy[item.index])
            );
            // console.log(currentRow);
            // 清空当前行
            currentRow = [{ index: i, avgY: avgYCoordinates[i] }];
          }
        }
      }
      // 处理最后一行
      if (currentRow.length > 0) {
        currentRow.sort((a, b) => {
          // eslint-disable-next-line no-unused-vars
          const [aLeft, aRight] = data[a.index][0];
          // eslint-disable-next-line no-unused-vars
          const [bLeft, bRight] = data[b.index][0];
          return aLeft - bLeft; // 按照 x 坐标排序
        });
        sortedData.push(...currentRow.map((item) => data[item.index]));
        sortedCharacter.push(
          ...currentRow.map((item) => this.character[item.index])
        );
        sortedAccuracy.push(
          ...currentRow.map((item) => this.accuracy[item.index])
        );
      }

      this.character = sortedCharacter;
      this.accuracy = sortedAccuracy;
      return sortedData;
    },
    // 把读到的文字对选项进行匹配
    getCharacter() {
      // 遍历文字数组
      let qNum = 1;
      let nameFlag = false;
      for (let i = 0; i < this.character.length; i++) {
        // 如果匹配到题号10，20，30并且后一个为"答案"，则把后10个元素视为选择题答案
        // if (this.character[i] === "10" && this.character[i + 1] === "答案") {
        //   // 匹配1到10的选择题
        //   let qNum = 1;
        //   i = i + 2;
        //   for (let j = i; j < i + 10; j++) {
        //     this.form.q[qNum] = this.character[j];
        //     this.form.a[qNum++] = this.accuracy[j];
        //   }
        //   // 匹配11到20的选择题
        // } else if (
        //   this.character[i] === "20" &&
        //   this.character[i + 1] === "答案"
        // ) {
        //   let qNum = 11;
        //   i = i + 2;
        //   for (let j = i; j < i + 10; j++) {
        //     this.form.q[qNum] = this.character[j];
        //     this.form.a[qNum++] = this.accuracy[j];
        //   }
        //   // 匹配21到30的选择题
        // } else if (
        //   this.character[i] === "30" &&
        //   this.character[i + 1] === "答案"
        // ) {
        //   let qNum = 21;
        //   i = i + 2;
        //   for (let j = i; j < i + 10; j++) {
        //     this.form.q[qNum] = this.character[j];
        //     this.form.a[qNum++] = this.accuracy[j];
        //   }
        // }
        // 如果匹配到英文字符，则视为选择题答案
        if (
          (this.isSingleEnglishLetter(this.character[i]) ||
            this.character[i] == "0") &&
          qNum < 31
        ) {
          this.form.q[qNum] = this.character[i];
          this.form.a[qNum++] = this.accuracy[i];
        }
        // 匹配学号，找到长度为10且为数字的字符串
        if (
          this.character[i].length === 10 &&
          this.isNumericString(this.character[i])
        ) {
          this.form.userId = this.character[i];
          this.form.a[i] = this.accuracy[i];
          this.userId_index = i;
        }
        // 匹配姓名，找到是中文且不是非法字符的字符串
        if (
          this.isChinese(this.character[i]) === true &&
          nameFlag === false &&
          this.character[i].length > 1 &&
          !this.invaildName.some((word) => this.character[i].includes(word))
        ) {
          this.form.username = this.character[i];
          this.form.a[i] = this.accuracy[i];
          this.username_index = i;
          nameFlag = true; // 找到名字就不用再找了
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
    isSingleEnglishLetter(text) {
      // 使用正则表达式匹配字符串是否只包含单个英文字母
      return /^[a-zA-Z]$/.test(text);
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
      this.form.score = correctNum + "/" + this.totalQuestion; // 返回成绩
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
        if (value) {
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
    // 根据选项获取试卷id，再获取试卷答案
    getAnswer() {
      let paperId = null;
      for (let i = 0; i < this.paper.length; i++) {
        if (
          this.paper[i].semester === this.form.semester &&
          this.paper[i].description === this.form.description
        ) {
          paperId = this.paper[i].id;
        }
      }
      if(!paperId) {
        paperId = 1;
      }
      // 获取答案
      instance.get("/paperAnswer/selectById/" + paperId).then((res) => {
        let answerStr = res.data.answer; // ABC
        if(!answerStr) {
          this.$message.error("获取答案失败，请检查答案是否已经设置");
          return;
        }
        for (let i = 0; i < answerStr.length; i++) {
          this.answer[i + 1] = answerStr[i]; // {1: A, 2: B, 3: C}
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
/* 隱藏數字輸入框的小箭頭 */
/* Chrome, Safari, Edge, Opera */
input[type="number"]::-webkit-outer-spin-button,
input[type="number"]::-webkit-inner-spin-button {
  -webkit-appearance: none;
  margin: 0;
}
/* Firefox */
input[type="number"] {
  -moz-appearance: textfield;
}
</style>
