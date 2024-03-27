<template>
  <el-row class="question-list">
    <h3>注意事项</h3>
    <el-col :span="24">
      <!-- @TODO 修改告示展示块高度 -->
      <el-scrollbar max-height="200px">
        <p class="scrollbar-demo-item" v-for="tip in attentionTips" :key="tip">
          {{ tip }}
        </p>
      </el-scrollbar>
    </el-col>
    <h3>已提交列表</h3>
    <el-collapse class="submit-list" v-model="activeNames" accordion>
      <el-collapse-item
        v-for="answer in scoreList"
        :key="answer.answerId"
        :title="answer.questionTitle"
        :name="answer.answerId"
      >
        <el-form :inline="true">
          <!-- <el-form-item label="相似度:">
            <el-input class="form-span" v-loading="!similarity" v-model="similarity" disabled="disabled"></el-input>
          </el-form-item> -->

          <el-card :body-style="{ padding: '0px' }">
            <el-form-item>
              <el-form-item label="最近提交时间">
                <span>{{ formatTime(answer.updateTime) }}</span>
              </el-form-item>

              <el-button
                type="primary"
                @click="viewNormalEffect(answer.content)"
                >查看效果</el-button
              >
            </el-form-item>
            <el-form-item>
              <el-button type="primary" @click="viewCode(answer.content)"
                >查看代码</el-button
              >
            </el-form-item>

            <br />
            <!-- 提交信息 -->
            <el-form-item label="校验次数">
              <span>{{ answer.submitTimes }}</span>
            </el-form-item>

            <!-- 错误信息 -->
            <div class="err-box">
              <el-tag class="mx-1" v-if="answer.errInfo == null"
                >还未校验</el-tag
              >
              <div v-else>
                <el-tag
                  class="mx-1"
                  v-if="formErrResult(answer.errInfo.content).length == 0"
                  type="success"
                >
                  校验完成
                </el-tag>
                <!-- 
                  假设我们要修改elementplus的样式 
                比如这个el-tag__content,在el-tag里面
                有个叫深度选择器的
                -->
                <div v-else>
                  <el-tag
                    v-for="errin in formErrResult(answer.errInfo.content)"
                    class="mx-1"
                    type="danger"
                    :key="errin"
                  >
                    {{ errin }}
                  </el-tag>
                </div>

                <p>
                  校验更新时间： {{ formatTime(answer.errInfo.updateTime) }}
                </p>
              </div>
            </div>

            <!-- 图像相似度 -->
            <div v-if="showArr.includes(answer.questionId)">
              <h4>相似度</h4>
              <span v-if="!answer.similarity"> 计算中... </span>
              <span v-else> {{ answer.similarity }}</span>

              <h4>页面效果</h4>
              <span v-if="!answer.basePicUrl"> 图片加载中... </span>
              <img v-else :src="answer.basePicUrl" alt="" />
            </div>
          </el-card>
        </el-form>

        <!-- v-if="answer.compareText == null" -->
        <!-- @TODO 隐藏提交代码内容 -->
        <div v-if="hiddenFlag == false">
          <el-form>
            <el-form-item label="提交内容">
              <el-input
                type="textarea"
                v-bind="answer.content"
                disabled
              ></el-input>
            </el-form-item>
          </el-form>
        </div>
      </el-collapse-item>
    </el-collapse>
    <h3 style="text-align: left" v-if="this.taskFlag">大作业提交列表</h3>
    <el-collapse
      v-model="activeName"
      accordion
      class="submit-list"
      v-if="this.taskFlag"
    >
      <el-collapse-item v-for="task in taskList" :key="task.id" :name="task.id">
        <template v-slot:title>
          <h4
            style="
              margin: 0;
              white-space: pre-wrap;
              font-size: 13px;
              font-weight: 700;
            "
          >
            {{ `复查提交历史记录` + task.submitTime }}
          </h4>
        </template>
        <el-row> 提交时间：{{ task.releaseTime }} </el-row>
        <el-row> 提交次数：{{ task.submitTime }} </el-row>
        <el-row> 成绩：{{ task.score }} </el-row>
        <el-row>
          <el-button type="primary" @click="viewNormalEffect(task.content)"
            >查看效果</el-button
          >
          <el-button type="primary" @click="viewCode(task.content)"
            >查看代码</el-button
          >
        </el-row>
      </el-collapse-item>
    </el-collapse>
  </el-row>
</template>

<script>
import { MyFilter } from "@/utils/myFilter.js";
// import { throwStatement } from "@babel/types";
// import CompareCardVue from "../CompareCard.vue";
import axios from "axios";
import api from "@/api";
import instance from "@/api/instance/javaserver";

const studentAPI = api.student;

export default {
  name: "QuestionList",
  data() {
    return {
      // TODO: 需要展示图片及相似度的问题id, 理应请求，但是没写，前端先写死吧。id 23、30是实验九的id
      showArr: [23, 30, 32, 35],
      // 注意事项
      attentionTips: [
        // "绑定DOM事件请参考右下角说明",
        "所有JS实验需使用HTML模板，模板在实验提交中选择实验查看",
        "注意看左侧的实验检查项要求！",
        "校验次数达8次后展示具体错误，8次前仅展示错误类型。",
        "点击右上角姓名可修改密码，但不要忘记😤",
        "需要将img标签的引用地址从本地地址改为线上链接(仅校内网访问)",
        "style标签、title标签写在head标签内部，而不是body标签内部",
      ],
      activeNames: ["1"],
      scoreList: [],
      hiddenFlag: true,
      targetDate: new Date("2022/11/29 17:00:00"),
      releaseTime: null,
      taskFlag: null,
      taskList: [],
    };
  },
  components: {
    // CompareCardVue,
  },
  computed: {
    account() {
      return this.$store.state.account;
    },
  },
  created() {
    if(this.account == null) {
      this.$router.push("/login");
      return;
    }
    instance.get("/function/selectAll").then((res) => {
      this.taskFlag = res.data[1].enable;
    });
    instance.get("/task/selectByUserId/" + this.account.userId).then((res) => {
      this.taskList = res.data;
      console.log(res.data);
    });
  },
  mounted() {
    const timer = setInterval(() => {
      const now = new Date();
      const timeDiff = this.targetDate - now;
      if (timeDiff <= 0) {
        this.hiddenFlag = true;
        clearInterval(timer);
        return;
      }
      const seconds = Math.floor(timeDiff / 1000) % 60;
      const minutes = Math.floor(timeDiff / 1000 / 60) % 60;
      const hours = Math.floor(timeDiff / 1000 / 60 / 60) % 24;
      const days = Math.floor(timeDiff / 1000 / 60 / 60 / 24);
      const timeStr = days > 0 ? `${days} 天 ` : "";
      this.releaseTime = `${timeStr}${hours} 时 ${minutes} 分 ${seconds} 秒`;
    }, 1000);

    if (new Date() > this.targetDate) {
      this.hiddenFlag = true;
    } else {
      this.hiddenFlag = false;
    }

    this.refreshSubmitList();
  },
  methods: {
    // 复制代码
    copyCode(val) {
      // 模拟 输入框
      var cInput = document.createElement("textarea");
      cInput.value = val;
      document.body.appendChild(cInput);
      cInput.select(); // 选取文本框内容
      document.execCommand("copy");
      this.$message({
        type: "success",
        message: "复制成功",
      });
      // 复制成功后再将构造的标签 移除
      document.body.removeChild(cInput);
    },
    // 打开新窗口查看框架下的页面效果（待废弃）
    viewEffect(answerId, questionId) {
      let url = "http://yywebsite.cn/webcheck/#/template";
      // let url = 'http://localhost:8080/#/template'
      let answerIdStr = "?answer=" + answerId;
      let userStr = "&user=" + encodeURIComponent(this.account.userId);
      let username = "&name=" + encodeURIComponent(this.account.username);
      let questionStr = "&question=" + questionId;
      window.open(
        url + answerIdStr + userStr + questionStr + username,
        "_blank"
      ); // 注意第二个参数
    },
    // 打开新窗口注入html查看效果
    viewNormalEffect(content) {
      console.log("html2:", content);
      // 新开一个空窗口
      var newWindow = window.open("about:blank");
      // 向新窗口写入HTML内容
      newWindow.document.write(content);
      newWindow.document.write(`<meta name="referrer" content="no-referrer">`);
      // document.write
      // newWindow
      newWindow.document.close();
    },
    // 查看提交的源代码
    viewCode(content) {
      // 新开一个空窗口
      var newWindow = window.open("about:blank");
      // 创建<pre><code></code></pre>结构
      var pre = document.createElement("pre");
      var code = document.createElement("code");
      pre.appendChild(code);
      newWindow.document.body.appendChild(pre);

      // 获取code变量
      code.innerText = content;
    },
    // 格式化时间
    formatTime(str) {
      return MyFilter.dateFormat(str);
    },

    // 刷新提交的列表
    async refreshSubmitList() {
      if (this.account != null) {
        const params = {
          userId: this.account.userId,
          username: this.account.username,
          password: this.account.password,
        };

        try {
          const { err, data } = await studentAPI.getScoreList(params);
          console.log(data);
          if (data) {
            if (data.status === 200) {
              this.scoreList = data.data.answerList;
              this.searchPic();
            } else {
              console.error("获取提交列表失败", data);
              this.$message({
                type: "error",
                message: "获取提交列表失败",
              });
            }
          } else if (err) {
            console.error("获取分数列表失败", err);
            this.$message({
              type: "error",
              message: "获取提交列表失败",
            });
          }
        } catch (error) {
          console.error("发生了错误", error);
          this.$message({
            type: "error",
            message: "请求失败，请稍后再试",
          });
        }
        // @TODO end
      } else {
        this.$router.push("/login");
      }
    },
    async searchPic() {
      this.scoreList.forEach(async (answer) => {
        if (this.showArr.includes(answer.questionId)) {
          let res = await axios.get(
            "/img/answer/get?answerId=" + answer.answerId
          );
          if (res.status === 200 && res.data.status === 200) {
            let imgCache = res.data.data;
            console.log("imgCache:", imgCache);
            // let nowTime = new Date();
            // console.log("nowTime:", nowTime);

            if (imgCache && imgCache.similarity) {
              answer.basePicUrl = imgCache.base64 || imgCache.baseStr;
              answer.similarity = imgCache.similarity;
            } else {
              // 获取失败
              // await this.askForShot(answer);
            }
          }
        }
      });
    },
    async askForShot(answer) {
      let res = await api.picture.picShot({
        answerId: answer.answerId,
        html: answer.content,
        cache: true, // 使用缓存
      });
      console.log("ask for shot：", res);
      if (res.data.code == 200) {
        answer.basePicUrl = res.data.result.base64;
        answer.similarity = res?.data?.result?.similarity;
        if (answer.similarity == null || answer.similarity == "") {
          await this.askForSimilarity(answer.basePicUrl, answer);
        }
      }
    },
    async askForSimilarity(pic1, answer) {
      let res = await api.picture.answerCompare({
        pic1,
        answerId: answer.answerId,
        questionId: answer.questionId,
      });
      if (res?.data?.code == 200) {
        answer.similarity = res.data.data.similarity * 100;
      }
    },
    formatDate(timeStr) {
      const date = new Date(timeStr);
      date.setHours(date.getHours() - 8); // 将时间减少8小时
      const month = date.getMonth() + 1;
      const day = date.getDate();
      const hour = date.getHours();
      const minute = date.getMinutes();
      const second = date.getSeconds();
      return `${month}月${day}日 ${hour}时${minute}分${second}秒`;
    },
    // @TODO 获取错误信息
    // showTip(errContent){
    //   let errtest = JSON.parse(errContent.replace(/'/g, '"'));
    // },
    formErrResult(errContent) {
      let errtest = JSON.parse(errContent.replace(/'/g, '"'));
      return errtest;
    },
    // 很早之前实现的，想设置一个定时展示实验|校验结果的函数，但是需求改了。。。
    compareTime(questionId) {
      let now = new Date();
      // let nowYear = now.getFullYear() // 当前年份
      // let nowMonth = now.getMonth() + 1 // 当前月份，需要加一
      // let nowDate = now.getDate() // 当前日期
      // let nowHour = now.getHours() // 当前小时
      // let nowMinute = now.getMinutes() // 当前分钟
      console.log("qid:", questionId);
      let targetTime = new Date(2023, 2, 6, 17, 0); // 2023年3月6日下午5:00
      if (questionId == 1 || questionId == 2) {
        targetTime = new Date(2023, 2, 6, 16, 0); // 2023年3月6日下午5:00
      }
      let targetTimeStamp = targetTime.getTime(); // 转化为时间戳
      let nowTimeStamp = now.getTime(); // 当前时间的时间戳
      if (nowTimeStamp < targetTimeStamp) {
        console.log("早");
        return false;
        // console.log('当前时间早于2023年3月6日下午5:00')
      } else {
        console.log("晚");
        return true;
        // console.log('当前时间晚于或等于2023年3月6日下午5:00')
      }
    },
  },
  watch: {
    scoreList: {
      handler() {},
      deep: true,
    },
  },
};
</script>
<style lang="scss" scoped>
.question-list {
  width: 100%;

  // @TODO 告示滚动条样式
  .scrollbar-demo-item {
    // display: flex;
    // align-items: center;
    // justify-content: center;
    // height: 50px;
    // margin: 10px;
    // text-align: center;
    // border-radius: 4px;
    // background: var(--el-color-primary-light-9);
    // color: var(--el-color-primary);
    display: flex;
    align-items: center;
    justify-content: flex-start;
    height: 50px;
    margin: 10px;
    text-align: center;
    border-radius: 4px;
    background: #fbfcfd;
    // color: var(--el-color-primary);
  }
}

.information-list li {
  text-align: left;
  font-size: small;
}

.question-list h1,
h2,
h3 {
  text-align: center;
  margin: 18px 0;
}

.submit-list {
  width: 100%;

  .err-box {
    width: 100%;
  }

  .grid-content {
    border-radius: 4px;
    min-height: 36px;
  }

  // 这样子设置，加选择器名字:deep(选择器名字)
  //例如
  // .tag:deep(.el-tag__content){
  //   color:black;
  // }
  // .tag:deep(.mx-1){
  //   // color:black;
  //   // margin-left: 0.25rem;
  //   // margin-right: 0.25rem;
  // }
  .mx-1 //.tag ::v-deep .mx-1
  {
    margin-left: 0.25em;
    margin-right: 0.25em;
    margin-bottom: 0.25em;
  }
}
.el-collapse-item__header {
  font-size: 18px;
}
</style>
