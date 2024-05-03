<template>
  <div style="display: flex; align-items: center; margin-bottom: 10px">
    <p style="margin: 0 10px 0 0; font-size: 14px">选择试卷</p>
    <el-select
      v-model="form.semester"
      placeholder="学期"
      size="large"
      style="margin-right: 10px; width: 150px"
      :disabled="loading"
    >
      <el-option
        v-for="item in allSemester"
        :key="item"
        :label="item"
        :value="item"
      />
    </el-select>
    <el-select
      v-model="form.description"
      placeholder="概述"
      size="large"
      style="width: 270px"
      :disabled="loading"
    >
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
      <el-button type="primary" :disabled="loading">上传图片</el-button>
    </el-upload>
    <el-button
      type="success"
      @click="ocr()"
      :disabled="!form.picture || loading"
      v-loading="loading"
      >开始识别</el-button
    >
    <el-button type="info" @click="reset" :disabled="loading">重置</el-button>
    （目前仅支持jpg文件）
  </div>
  <div style="display: flex; align-items: center">
    <p style="font-size: 14px">启用排序算法</p>
    <el-tooltip placement="top">
      <template #content
        >根据数组中识别框的位置，先计算平均y坐标，再设定一个阈值，如果少于这个数，则视为同一行，然后每一行根据x坐标从左到右排列<br />可在右方设定阈值大小，默认为50<br />启用此功能请保证识别内容水平，否则可能会失效</template
      >
      <el-icon
        ><QuestionFilled style="width: 1.2em; height: 1.2em; margin-left: 4px"
      /></el-icon>
    </el-tooltip>
    <el-switch
      v-model="useThreshold"
      class="mb-2"
      style="margin-left: 15px"
      :disabled="loading"
    />
    <el-input
      v-model="threshold"
      placeholder="阈值"
      style="width: 70px; margin: 0 20px 0 10px"
      :disabled="!useThreshold || loading"
      size="small"
      type="number"
    ></el-input>
    <p style="font-size: 14px">启用图像倾斜校正</p>
    <el-tooltip placement="top">
      <template #content
        >先将图像转换为灰度图，再使用 Canny 边缘检测算法，<br>
        接着使用霍夫变换检测直线，然后计算直线角度的中位数，<br>
        最后对图像进行旋转。
      </template>
      <el-icon
        ><QuestionFilled style="width: 1.2em; height: 1.2em; margin-left: 4px"
      /></el-icon>
    </el-tooltip>
    <el-switch
      v-model="useRotate"
      class="mb-2"
      style="margin: 0 20px 0 15px"
      :disabled="loading"
    />
    <p style="font-size: 14px">启用识别结果校正</p>
    <el-tooltip placement="top">
      <template #content
        >对错误的识别结果进行校正<br>
        根据过往识别的经验，把错误的识别结果转换为可能的正确结果<br>
        对已转换的识别结果标为橘色作为区分
      </template>
      <el-icon
        ><QuestionFilled style="width: 1.2em; height: 1.2em; margin-left: 4px"
      /></el-icon>
    </el-tooltip>
    <el-switch
      v-model="useCorrect"
      class="mb-2"
      style="margin-left: 15px"
      :disabled="loading"
    />
    <!-- label 作为 value 来使用已经被废弃, 建议label只用来表示展示的文字，这个被废弃的用法将会在 3.0.0 版本被移除，请考虑使用新 API 替换.
    新 API value 在2.6.0 中已经可用，您可以使用 value API 来设置复选框的值。 -->
    <p style="font-size: 14px; margin: 0 0px 0 20px">选择题捕获方法</p>
    <el-tooltip placement="top">
      <template #content
        >标记定位法会根据结果数组中的题号或特定中文进行定位，然后捕获定位后的n个结果作为选择题答案；<br />顺序捕获法会根据先捕获到的单个字符作为选择题答案；<br />两种方法各有利弊，可以尝试选择适合的方法。</template
      >
      <el-icon
        ><QuestionFilled style="width: 1.2em; height: 1.2em; margin-left: 4px"
      /></el-icon>
    </el-tooltip>
    <div class="mb-2 flex items-center text-sm" style="margin-left: 20px">
      <el-radio-group v-model="selectedRadio" class="ml-4" :disabled="loading">
        <el-radio label="option1" size="large">标记定位法</el-radio>
        <el-radio label="option2" size="large">顺序捕获法</el-radio>
      </el-radio-group>
    </div>
  </div>
  <div class="image-box">
    <div class="block">
      <span class="demonstration">上传图片</span>
      <el-image
        style="width: 600px; height: 300px"
        :src="
          form.picture
            ? form.picture
            : `${this.baseURL}/file/download/no_image.png`
        "
        fit="contain"
        :preview-src-list="[form.picture]"
      />
    </div>
    <div class="block">
      <span class="demonstration">识别结果</span>
      <el-image
        style="width: 600px; height: 300px"
        :src="
          form.result
            ? form.result
            : `${this.baseURL}/file/download/no_image.png`
        "
        fit="contain"
        :preview-src-list="[form.result]"
      />
    </div>
    <div class="block2">
      <span class="demonstration">结果数组</span>
      <el-image
        style="width: 1200px; height: 500px"
        :src="
          form.array ? form.array : `${this.baseURL}/file/download/no_image.png`
        "
        fit="contain"
        :preview-src-list="[form.array]"
      />
    </div>
  </div>
  <el-row style="display: flex; align-items: center">
    <h3>详细结果</h3>
    <el-tooltip placement="top">
      <template #content
        >结果格式为“文字 | 置信度 | 结果图”<br />结果图只会在成功识别才生成<br />成绩会在内容变更后自动生成</template
      >
      <el-icon
        ><QuestionFilled style="width: 1.2em; height: 1.2em; margin-left: 4px"
      /></el-icon>
    </el-tooltip>
    <div
      v-show="lackFlag"
      style="
        margin: 0 0 0 350px;
        font-size: 14px;
        color: red;
        align-items: center;
      "
    >
      <el-icon><WarningFilled /></el-icon>
      选择题捕获结果少于{{ questionTotal }}个，识别结果可能存在问题
    </div>
  </el-row>

  <el-form
    :model="form"
    label-width="80px"
    :rules="rules"
    ref="formRef"
    :inline="true"
    v-show="isDone"
  >
    <el-row>
      <el-row>
        <el-form-item label="学号" prop="userId" style="height: 40px">
          <el-col>
            <el-input
              v-model="form.userId"
              placeholder="学号"
              style="width: 160px"
              :class="{ 'green-border': isValidUserId }"
            ></el-input>
          </el-col>
          <el-col>
            <el-form-item :label="null" prop="a">
              <el-input
                v-model="form.a[userId_index]"
                style="width: 83px"
                disabled
              ></el-input>
            </el-form-item>
          </el-col>
          <el-col>
            <el-image
              style="width: 100px; height: 40px"
              :src="form.userId_small"
              v-if="form.userId_small"
              fit="contain"
              :preview-src-list="[form.userId_small]"
            />
          </el-col>
        </el-form-item>
      </el-row>
      <el-row>
        <el-form-item label="姓名" prop="username" style="height: 40px">
          <el-col>
            <el-input
              v-model="form.username"
              placeholder="姓名"
              style="width: 160px"
              :class="{ 'green-border': isValidUsername }"
            ></el-input>
          </el-col>
          <el-col>
            <el-form-item :label="null" prop="a">
              <el-input
                v-model="form.a[username_index]"
                style="width: 83px"
                disabled
              ></el-input>
            </el-form-item>
          </el-col>
          <el-col>
            <el-image
              style="width: 100px; height: 40px"
              :src="form.username_small"
              v-if="form.username_small"
              fit="contain"
              :preview-src-list="[form.username_small]"
            />
          </el-col>
        </el-form-item>
      </el-row>
      <el-form-item label="成绩" prop="score">
        <el-input v-model="form.score" placeholder="成绩"></el-input>
      </el-form-item>
    </el-row>
    <el-row>
      <el-form-item
        v-for="index in questionTotal"
        :key="index"
        :label="`第${index}题`"
        :prop="`q.${index}`"
        :rules="rules.q()"
        style="height: 40px; width: 253px"
      >
        <el-col>
          <el-input
            v-model="form.q[index]"
            :placeholder="`第${index}题`"
            style="width: 63px"
            @change="check()"
            :class="{ 'orange-text': correctFlag[index], 'green-border': isValidInput[index]}"
          ></el-input>
        </el-col>
        <el-col>
          <el-form-item :label="null" prop="a">
            <el-input
              v-model="form.a[index]"
              style="width: 60px"
              disabled
              :class="getInputClass(index)"
            ></el-input>
          </el-form-item>
        </el-col>
        <el-col>
          <el-image
            style="width: 40px; height: 40px"
            :src="form.q_small[index]"
            v-if="form.q_small[index]"
            fit="contain"
            :preview-src-list="[form.q_small[index]]"
          />
        </el-col>
      </el-form-item>
    </el-row>
  </el-form>
  <el-button type="primary" @click="save" v-show="isDone">保存数据</el-button>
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
        q_small: [],
        answer: "",
        semester: "202302",
        description: "第一次随堂测试",
      },
      userId_index: null,
      username_index: null,
      answer: [], // 答案
      character: [], // 扫描字母
      accuracy: [],
      smallPicIndex: [],
      box: [],
      baseURL: "",
      isValidInput: [],
      // totalQuestion: 30, // 题目总数
      invaildName: ["题号", "答案", "学号", "姓名", "得分", "闭卷"], // 存放可能被当作名字的字符串
      includeJudge: null,
      lackFlag: false,
      isValidUserId: false,
      isValidUsername: false,
      questionTotal: null, // 题目总数
      selectPoint: 0,
      judgePoint: 0,
      judgeTotal: 0,
      patternA: /^(H|N|V|y|月|日|4|Λ|\+|#|文|丹|分|开|八|升|也|女)$/,
      patternB: /^(3|6|9|13|1B|R|K|S|β|e|？)$/,
      patternC: /^(\(|\)||（|）|>|2)$/,
      patternD: /^(0|O|P|G|Q|a|b|d|n|1D|口|又)$/,
      patternT: /^(t|I|丁|十|一|工|了|1|7|√)$/,
      patternF: /^(E|L|X|f|下|上|二|正|厂|干|山|=|≠)$/,
      correctFlag: [],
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
    const useRotate = ref(true);
    const useCorrect = ref(true);
    const threshold = ref(20);
    const selectedRadio = ref("option1");
    const isDone = ref(false);
    return {
      loading,
      useThreshold,
      threshold,
      selectedRadio,
      useRotate,
      isDone,
      useCorrect,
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
        "red-text": this.form.a[index] < 0.6, // 如果准确值低于0.6，返回'red-text'类名，否则返回空
      };
    },
    // 保存按钮
    save() {
      this.$refs.formRef.validate((valid) => {
        if (!this.form.score) {
          return;
        }
        // 如果没有选择学期信息，则添加默认选项
        this.form.semester ? this.form.semester : "202302";
        this.form.description ? this.form.description : "第一次随堂测试";
        // 重置answer，否则answer会一直接下去
        this.form.answer = "";
        for (let i = 1; i <= this.questionTotal; i++) {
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
        q_small: [],
        answer: "",
      };
      this.isValidUserId = false;
      this.isValidUsername = false;
      this.isValidInput = [];
      this.loading = false;
      this.lackFlag = false;
      this.character = [];
      this.accuracy = [];
      this.box = [];
      this.questionTotal = null;
      this.selectPoint = 0;
      this.judgePoint = 0;
      this.judgeTotal = 0;
      this.isDone = false;
      this.correctFlag = [];
    },
    // 调用paddleOCR识别纸卷
    ocr() {
      this.loading = true;
      instanceOCR
        .post("/ocr", { path: this.path, rotate: this.useRotate })
        .then((res) => {
          if (res.status === 200) {
            this.$message.success("识别完成");
            this.form.result =
              this.baseURL + "/file/download/" + res.data[0].response;
            this.form.array =
              this.baseURL + "/file/download/" + res.data[2].array;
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
            this.getAnswer();
            setTimeout(() => {
              this.getCharacter();
            }, 300);
            setTimeout(() => {
              this.save();
            }, 300);
            setTimeout(() => {
              this.check();
            }, 1000);
          } else {
            this.$message.error("识别失败，请检查服务器");
          }
          this.loading = false;
          this.isDone = true;
        })
        .catch((error) => {
          console.error("Error:", error);
        });
    },
    sortByCoordinates(data, threshold = 20) {
      // 计算每个框的平均 y 坐标
      const avgYCoordinates = data.map((box) => {
        const [topLeft, topRight, bottomRight, bottomLeft] = box;
        const avgY =
          (topLeft[1] + topRight[1] + bottomRight[1] + bottomLeft[1]) / 4;
        return avgY;
      });

      const sortedData = [];
      const sortedIndex = []; // 添加记录排序后的索引的数组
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
            sortedIndex.push(...currentRow.map((item) => item.index)); // 记录排序后的索引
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
        sortedIndex.push(...currentRow.map((item) => item.index)); // 记录排序后的索引
      }

      this.smallPicIndex = sortedIndex;
      this.character = sortedCharacter;
      this.accuracy = sortedAccuracy;
      console.log(this.character);
      return sortedData;
    },
    // 把读到的文字对选项进行匹配
    getCharacter() {
      // 遍历文字数组
      let qNum = 1;
      let idFlag = false;
      let nameFlag = false;
      let countMap = {};
      for (let i = 0; i < this.character.length; i++) {
        if (this.isNumericString(this.character[i])) {
          if (!countMap[this.character[i]]) {
            countMap[this.character[i]] = 1;
          } else {
            countMap[this.character[i]]++;
          }
        }
        // 如果匹配到英文字符，则视为选择题答案
        if (
          ((this.character[i] !== "S" &&
            this.character[i].length === 1 &&
            !this.isNumericString(this.character[i]) &&
            qNum < this.questionTotal) ||
            countMap[this.character[i]] === 2 ||
            this.character[i] === "0") &&
          this.selectedRadio === "option2"
        ) {
          // 识别结果校正
          if (this.useCorrect) {
            if (this.patternA.test(this.character[i])) {
              this.character[i] = "A";
              this.correctFlag[qNum] = true;
            }
            if (this.patternB.test(this.character[i])) {
              this.character[i] = "B";
              this.correctFlag[qNum] = true;
            }
            if (this.patternC.test(this.character[i])) {
              this.character[i] = "C";
              this.correctFlag[qNum] = true;
            }
            if (this.patternD.test(this.character[i])) {
              this.character[i] = "D";
              this.correctFlag[qNum] = true;
            }
            if (this.patternT.test(this.character[i])) {
              this.character[i] = "T";
              this.correctFlag[qNum] = true;
            }
            if (this.patternF.test(this.character[i])) {
              this.character[i] = "F";
              this.correctFlag[qNum] = true;
            }
          }
          this.form.q[qNum] = this.character[i];
          this.form.a[qNum] = this.accuracy[i];
          if (this.useThreshold) {
            this.form.q_small[qNum] =
              this.baseURL +
              "/file/download/" +
              this.path +
              "_result_chop_" +
              this.smallPicIndex[i] +
              ".jpg";
          } else {
            this.form.q_small[qNum] =
              this.baseURL +
              "/file/download/" +
              this.path +
              "_result_chop_" +
              i +
              ".jpg";
          }
          qNum++;
        }
        // 匹配1到15的选择题
        else if (
          this.character[i] === "15" &&
          qNum <= 15 &&
          this.selectedRadio === "option1"
        ) {
          i = i + 1;
          for (let j = i; j < i + 15; j++) {
            if (this.character[j] && this.character[j] !== "16") {
              // 识别结果校正
              if (this.useCorrect) {
                if (this.patternA.test(this.character[j])) {
                  this.character[j] = "A";
                  this.correctFlag[qNum] = true;
                }
                else if (this.patternB.test(this.character[j])) {
                  this.character[j] = "B";
                  this.correctFlag[qNum] = true;
                }
                else if (this.patternC.test(this.character[j])) {
                  this.character[j] = "C";
                  this.correctFlag[qNum] = true;
                }
                else if (this.patternD.test(this.character[j])) {
                  this.character[j] = "D";
                  this.correctFlag[qNum] = true;
                }
                else if (this.patternT.test(this.character[j])) {
                  this.character[j] = "T";
                  this.correctFlag[qNum] = true;
                }
                else if (this.patternF.test(this.character[j])) {
                  this.character[j] = "F";
                  this.correctFlag[qNum] = true;
                } else {
                  this.correctFlag[qNum] = false;
                }
              }
              // 通常"#"、"目"都是划掉的答案
              if (this.character[j] === "目") {
                i++;
                continue;
              }
              if (this.isNumericString(this.character[j])) {
                if (parseInt(this.character[j]) > 15) continue;
              }
              this.form.q[qNum] = this.character[j];
              this.form.a[qNum] = this.accuracy[j];
              if (this.useThreshold) {
                this.form.q_small[qNum] =
                  this.baseURL +
                  "/file/download/" +
                  this.path +
                  "_result_chop_" +
                  this.smallPicIndex[j] +
                  ".jpg";
              } else {
                this.form.q_small[qNum] =
                  this.baseURL +
                  "/file/download/" +
                  this.path +
                  "_result_chop_" +
                  j +
                  ".jpg";
              }
              qNum++;
            }
            if (j + 1 === i + 15) {
              i = j;
              break;
            }
          }
        }
        // 匹配15到30的选择题
        else if (
          this.character[i] === "30" &&
          qNum <= 30 &&
          this.selectedRadio === "option1"
        ) {
          i = i + 1;
          if (qNum !== 16) {
            console.log(qNum);
            qNum = 16;
            this.lackFlag = true;
          }
          for (let j = i; j < i + 15; j++) {
            if (this.character[j] && this.character[j] !== "31") {
              // 识别结果校正
              if (this.useCorrect) {
                if (this.patternA.test(this.character[j])) {
                  this.character[j] = "A";
                  this.correctFlag[qNum] = true;
                }
                else if (this.patternB.test(this.character[j])) {
                  this.character[j] = "B";
                  this.correctFlag[qNum] = true;
                }
                else if (this.patternC.test(this.character[j])) {
                  this.character[j] = "C";
                  this.correctFlag[qNum] = true;
                }
                else if (this.patternD.test(this.character[j])) {
                  this.character[j] = "D";
                  this.correctFlag[qNum] = true;
                }
                else if (this.patternT.test(this.character[j])) {
                  this.character[j] = "T";
                  this.correctFlag[qNum] = true;
                }
                else if (this.patternF.test(this.character[j])) {
                  this.character[j] = "F";
                  this.correctFlag[qNum] = true;
                } else {
                  this.correctFlag[qNum] = false;
                }
              }
              // 通常"#"、"目"都是划掉的答案
              if (this.character[j] === "目") {
                i++;
                continue;
              }
              if (this.isNumericString(this.character[j])) {
                if (parseInt(this.character[j]) > 30) continue;
              }
              this.form.q[qNum] = this.character[j];
              this.form.a[qNum] = this.accuracy[j];
              if (this.useThreshold) {
                this.form.q_small[qNum] =
                  this.baseURL +
                  "/file/download/" +
                  this.path +
                  "_result_chop_" +
                  this.smallPicIndex[j] +
                  ".jpg";
              } else {
                this.form.q_small[qNum] =
                  this.baseURL +
                  "/file/download/" +
                  this.path +
                  "_result_chop_" +
                  j +
                  ".jpg";
              }
              qNum++;
            }
            if (j + 1 === i + 15) {
              i = j;
              break;
            }
          }
        }
        // 匹配31到45的选择题
        else if (
          this.character[i] === "45" &&
          qNum <= 45 &&
          this.selectedRadio === "option1"
        ) {
          i = i + 1;
          if (qNum !== 31) {
            qNum = 31;
            this.lackFlag = true;
          }
          for (let j = i; j < i + 15; j++) {
            if (this.character[j] && this.character[j] !== "46") {
              // 识别结果校正
              if (this.useCorrect) {
                if (this.patternA.test(this.character[j])) {
                  this.character[j] = "A";
                  this.correctFlag[qNum] = true;
                }
                else if (this.patternB.test(this.character[j])) {
                  this.character[j] = "B";
                  this.correctFlag[qNum] = true;
                }
                else if (this.patternC.test(this.character[j])) {
                  this.character[j] = "C";
                  this.correctFlag[qNum] = true;
                }
                else if (this.patternD.test(this.character[j])) {
                  this.character[j] = "D";
                  this.correctFlag[qNum] = true;
                }
                else if (this.patternT.test(this.character[j])) {
                  this.character[j] = "T";
                  this.correctFlag[qNum] = true;
                }
                else if (this.patternF.test(this.character[j])) {
                  this.character[j] = "F";
                  this.correctFlag[qNum] = true;
                } else {
                  this.correctFlag[qNum] = false;
                }
              }
              // 通常"#"、"目"都是划掉的答案
              if (this.character[j] === "目") {
                i++;
                continue;
              }
              if (this.isNumericString(this.character[j])) {
                if (parseInt(this.character[j]) > 45) continue;
              }
              this.form.q[qNum] = this.character[j];
              this.form.a[qNum] = this.accuracy[j];
              if (this.useThreshold) {
                this.form.q_small[qNum] =
                  this.baseURL +
                  "/file/download/" +
                  this.path +
                  "_result_chop_" +
                  this.smallPicIndex[j] +
                  ".jpg";
              } else {
                this.form.q_small[qNum] =
                  this.baseURL +
                  "/file/download/" +
                  this.path +
                  "_result_chop_" +
                  j +
                  ".jpg";
              }
              qNum++;
            }
            if (j + 1 === i + 15) {
              i = j;
              break;
            }
          }
        }
        // 匹配46到55的选择题
        else if (
          this.character[i] === "55" &&
          qNum <= this.questionTotal &&
          this.selectedRadio === "option1"
        ) {
          i = i + 1;
          if (qNum !== 46) {
            console.log(qNum);
            qNum = 46;
            this.lackFlag = true;
          }
          for (let j = i; j < i + 15; j++) {
            if (this.character[j]) {
              // 识别结果校正
              if (this.useCorrect) {
                if (this.patternA.test(this.character[j])) {
                  this.character[j] = "A";
                  this.correctFlag[qNum] = true;
                }
                else if (this.patternB.test(this.character[j])) {
                  this.character[j] = "B";
                  this.correctFlag[qNum] = true;
                }
                else if (this.patternC.test(this.character[j])) {
                  this.character[j] = "C";
                  this.correctFlag[qNum] = true;
                }
                else if (this.patternD.test(this.character[j])) {
                  this.character[j] = "D";
                  this.correctFlag[qNum] = true;
                }
                else if (this.patternT.test(this.character[j])) {
                  this.character[j] = "T";
                  this.correctFlag[qNum] = true;
                }
                else if (this.patternF.test(this.character[j])) {
                  this.character[j] = "F";
                  this.correctFlag[qNum] = true;
                } else {
                  this.correctFlag[qNum] = false;
                }
              }
              // 通常"#"、"目"都是划掉的答案
              if (this.character[j] === "目") {
                i++;
                continue;
              }
              if (this.isNumericString(this.character[j])) {
                if (parseInt(this.character[j]) > 55) continue;
              }
              this.form.q[qNum] = this.character[j];
              this.form.a[qNum] = this.accuracy[j];
              if (this.useThreshold) {
                this.form.q_small[qNum] =
                  this.baseURL +
                  "/file/download/" +
                  this.path +
                  "_result_chop_" +
                  this.smallPicIndex[j] +
                  ".jpg";
              } else {
                this.form.q_small[qNum] =
                  this.baseURL +
                  "/file/download/" +
                  this.path +
                  "_result_chop_" +
                  j +
                  ".jpg";
              }
              qNum++;
            }
            if (j + 1 === i + 15) {
              i = j;
              break;
            }
          }
        }
        // 匹配学号，假设“学号”与学生学号识别到一起
        else if (
          this.character[i].includes("学号") &&
          this.character[i].length > 3 &&
          idFlag === false
        ) {
          this.form.userId = this.character[i].slice(2);
          this.form.a[i] = this.accuracy[i];
          if (this.useThreshold) {
            this.form.userId_small =
              this.baseURL +
              "/file/download/" +
              this.path +
              "_result_chop_" +
              this.smallPicIndex[i] +
              ".jpg";
            this.userId_index = i;
          } else {
            this.form.userId_small =
              this.baseURL +
              "/file/download/" +
              this.path +
              "_result_chop_" +
              i +
              ".jpg";
          }
          this.userId_index = i;
          idFlag = true; // 找到学号就不用再找了
        }
        // 匹配学号，找到长度为10且为数字的字符串
        else if (
          ((this.character[i].length === 10 &&
            this.isNumericString(this.character[i])) ||
            this.containsThreeNumericCharacters(this.character[i])) &&
          idFlag === false
        ) {
          this.form.userId = this.character[i];
          this.form.a[i] = this.accuracy[i];
          if (this.useThreshold) {
            this.form.userId_small =
              this.baseURL +
              "/file/download/" +
              this.path +
              "_result_chop_" +
              this.smallPicIndex[i] +
              ".jpg";
            this.userId_index = i;
          } else {
            this.form.userId_small =
              this.baseURL +
              "/file/download/" +
              this.path +
              "_result_chop_" +
              i +
              ".jpg";
          }
          this.userId_index = i;
          idFlag = true; // 找到学号就不用再找了
        }
        // 匹配姓名，找到是中文且不是非法字符的字符串
        else if (
          this.isChinese(this.character[i]) === true &&
          nameFlag === false &&
          this.character[i].length > 1 &&
          !this.invaildName.some((word) => this.character[i].includes(word))
        ) {
          this.form.username = this.character[i];
          this.form.a[i] = this.accuracy[i];
          if (this.useThreshold) {
            this.form.username_small =
              this.baseURL +
              "/file/download/" +
              this.path +
              "_result_chop_" +
              this.smallPicIndex[i] +
              ".jpg";
            this.userId_index = i;
          } else {
            this.form.username_small =
              this.baseURL +
              "/file/download/" +
              this.path +
              "_result_chop_" +
              i +
              ".jpg";
          }
          this.username_index = i;
          nameFlag = true; // 找到名字就不用再找了
        }
        // 匹配姓名，假设“姓名”与学生名字识别到一起
        else if (
          this.character[i].includes("姓名") &&
          this.character[i].length > 2 &&
          nameFlag === false
        ) {
          this.form.username = this.character[i].slice(2);
          this.form.a[i] = this.accuracy[i];
          if (this.useThreshold) {
            this.form.username_small =
              this.baseURL +
              "/file/download/" +
              this.path +
              "_result_chop_" +
              this.smallPicIndex[i] +
              ".jpg";
            this.userId_index = i;
          } else {
            this.form.username_small =
              this.baseURL +
              "/file/download/" +
              this.path +
              "_result_chop_" +
              i +
              ".jpg";
          }
          this.username_index = i;
          nameFlag = true; // 找到名字就不用再找了
        }
      }
      if (qNum < this.questionTotal) {
        this.lackFlag = true;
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
    containsThreeNumericCharacters(str) {
      // 使用正则表达式匹配字符串是否包含至少三个数字字符
      return (str.match(/\d/g) || []).length >= 3;
    },
    // 校验答案
    check() {
      let score = 0; // 得分
      let correct_arr = [];
      let wrong_arr = [];
      for (let i = 1, j = 0, k = 0; i < this.answer.length; i++) {
        if (this.answer[i] === this.form.q[i]) {
          // 判断题
          if (this.answer[i] === "T" || this.answer[i] === "F") {
            score += this.judgePoint;
          }
          // 选择题
          else {
            score += this.selectPoint;
          }
          correct_arr[j++] = i;
        } else {
          wrong_arr[k++] = i;
        }
      }
      let totalScore =
        this.judgeTotal * this.judgePoint +
        (this.questionTotal - this.judgeTotal) * this.selectPoint;
      this.form.correct = correct_arr.join(",");
      this.form.wrong = wrong_arr.join(",");
      this.form.score = score; // 返回成绩
      this.form.fullScore = totalScore;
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
      if (!/^[A-D]$/.test(value) && value && !this.includeJudge) {
        this.isValidInput[index] = false;
        callback(new Error("请输入 A,B,C,D 或留空"));
      } else if (!/^[A-DFT]$/.test(value) && value && this.includeJudge) {
        this.isValidInput[index] = false;
        callback(new Error("请输入 A,B,C,D,T,F 或留空"));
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
            return;
          } else {
            this.isValidUsername = true;
            callback(); // 通过验证
            return;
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
          this.includeJudge = this.paper[i].judge;
        }
      }
      if (!paperId) {
        paperId = 1;
      }
      // 获取答案
      instance.get("/paperAnswer/selectById/" + paperId).then((res) => {
        this.questionTotal = res.data.questionTotal;
        let answerStr = res.data.answer; // ABC
        this.selectPoint = res.data.selectPoint;
        this.judgePoint = res.data.judgePoint;
        this.judgeTotal = res.data.judgeTotal;
        if (!answerStr) {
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
.image-box .block {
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
.block2 {
  margin-top: 10px;
  padding: 15px 0;
  text-align: center;
  border-right: solid 1px var(--el-border-color);
  display: inline-block;
  width: 98%;
  box-sizing: border-box;
  vertical-align: top;
  border: 1px solid gray;
}
.image-box .demonstration {
  display: block;
  color: var(--el-text-color-secondary);
  font-size: 14px;
  margin-bottom: 20px;
}
.image-box .el-image {
  padding: 0 5px;
  max-width: 600px;
  max-height: 500px;
  width: 100%;
  height: 200px;
}
.image-box .block2 .el-image {
  padding: 0 5px;
  max-width: 1200px;
  max-height: 500px;
  width: 100%;
  height: 200px;
}

.image-box .image-slot {
  display: flex;
  justify-content: center;
  align-items: center;
  width: 100%;
  height: 100%;
  background: var(--el-fill-color-light);
  color: var(--el-text-color-secondary);
  font-size: 30px;
}
.image-box .image-slot .el-icon {
  font-size: 30px;
}
//修改输入框字体颜色
.red-text {
  :deep .el-input__inner {
    color: red;
  }
}
.orange-text {
  :deep .el-input__inner {
    color: orange;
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
