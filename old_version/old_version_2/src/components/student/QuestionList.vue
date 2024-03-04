<template>
  <el-row class="question-list">
    <h2>已提交列表</h2>
    <h4>说明</h4>
    <ol>
      <li>点击右上角姓名可修改密码，但不要忘记😤。</li>
      <li>注意：将img标签的引用地址从本地地址改为线上链接。</li>
      <li>注意：style标签、title标签写在head标签内部，而不是body标签内部。</li>
    </ol>
    <el-collapse class="submit-list" v-model="activeNames" accordion>
      <el-collapse-item v-for="answer in scoreList" :key="answer.answerId" :title="answer.questionTitle"
        :name="answer.answerId">
        <el-form :inline="true">
          <el-form-item label="最近提交时间">
            <span>{{ formatTime(answer.updateTime) }}</span>
          </el-form-item>
          <el-form-item>
            <el-button type="primary" @click="viewNormalEffect(answer.content)">查看效果</el-button>
          </el-form-item>

          <!-- <el-form-item label="相似度:">
            <el-input class="form-span" v-loading="!similarity" v-model="similarity" disabled="disabled"></el-input>
          </el-form-item> -->

          <!-- @TODO 呈现错误信息 -->
          <el-card :body-style="{ padding: '0px' }">
            <!-- <span v-for="err in showErrResult(answer.errInfo)">{{ err }}</span> -->
            <span v-if="answer.errInfo == null">还未校验</span>
            <span v-else>
              <span>{{ showErrResult(answer.errInfo) }}</span>
              <p>更新时间： {{ formatTime(answer.errInfo.updateTime) }}</p>

            </span>
            <!-- <p>更新时间: {{ formatTime(answer.errInfo.updateTime) }}</p> -->

          </el-card>

        </el-form>

        <!-- v-if="answer.compareText == null" -->
        <!-- @TODO 隐藏提交代码内容 -->
        <div v-if="hiddenFlag == false">
          <el-form>
            <el-form-item label="提交内容">
              <el-input type="textarea" v-text="answer.content" disabled></el-input>
            </el-form-item>
          </el-form>
        </div>
      </el-collapse-item>
    </el-collapse>
  </el-row>
</template>
<script>
import { MyFilter } from '@/utils/myFilter.js'
import CompareCardVue from '../CompareCard.vue'
export default {
  name: 'QuestionList',
  data() {
    return {
      activeNames: ['1'],
      scoreList: [],
      hiddenFlag: true,
      targetDate: new Date('2022/11/29 17:00:00'),
      releaseTime: null
    }
  },
  components: {
    CompareCardVue
  },
  computed: {
    account() {
      return this.$store.state.account
    }
  },
  mounted() {
    let now = new Date()
    let target = this.targetDate
    if (now > target) {
      this.hiddenFlag = true
    } else {
      this.hiddenFlag = false
      let now = new Date()
      if (now > target) {
        this.hiddenFlag = true
      } else {
        this.releaseTime = parseInt((this.targetDate - now) / 1000)
        let time = this.releaseTime
        let days = parseInt(time / 3600 / 24)
        let hours = parseInt(time / 3600) % 24
        let seconds = parseInt(time % 60)
        let minutes = parseInt(time / 60) % 60

        this.releaseTime = days + ' 天 ' + hours + ' 时 ' + minutes + ' 分 ' + seconds + ' 秒 '
      }
      let timer = setInterval(() => {
        let now = new Date()
        if (now > target) {
          this.hiddenFlag = true
          clearInterval(timer)
        } else {
          this.releaseTime = parseInt((this.targetDate - now) / 1000)
          let time = this.releaseTime
          let days = parseInt(time / 3600 / 24)
          let hours = parseInt(time / 3600) % 24
          let seconds = parseInt(time % 60)
          let minutes = parseInt(time / 60) % 60
          let timeStr = ''
          if (days > 0) {
            timeStr += days + ' 天 '
          }
          this.releaseTime = timeStr + hours + ' 时 ' + minutes + ' 分 ' + seconds + ' 秒 '
        }
      }, 1000)
    }
    this.refreshSubmitList()
  },
  methods: {
    viewEffect(answerId, questionId) {
      // alert(encodeURI(this.account.userId))
      // alert(encodeURIComponent(this.account.userId))

      let url = 'http://yywebsite.cn/webcheck/#/template'
      // let url = 'http://localhost:8080/#/template'
      let answerIdStr = '?answer=' + answerId
      let userStr = '&user=' + encodeURIComponent(this.account.userId)
      let username = '&name=' + encodeURIComponent(this.account.username)

      let questionStr = '&question=' + questionId
      window.open(url + answerIdStr + userStr + questionStr + username, '_blank') // 注意第二个参数
      // window.open('http://yywebsite.cn/webcheck/#/template?answerId=' + answerId + '&userId=' + window.decodeURIComponent(window.atob(this.account.userId)), '_blank') // 注意第二个参数
      // window.open('http://localhost:8081/#/template?answerId=' + answerId + '&userId=' + this.$md5(this.account.userId), '_blank') // 注意第二个参数
    },
    viewNormalEffect(content) {
      console.log('html2:', content)
      // 新开一个空窗口
      var newWindow = window.open('about:blank')
      // 向新窗口写入HTML内容
      newWindow.document.write(content)
      newWindow.document.write(`<meta name="referrer" content="no-referrer">`)
      // document.write
      // newWindow
      newWindow.document.close()
    },
    formatTime(str) {
      return MyFilter.dateFormat(str)
    },
    refreshSubmitList() {
      if (this.account != null) {
        this.axios.get(this.baseUrl + '/user/get/score?userId=' + this.account.userId + '&username=' + this.account.username +
          // eslint-disable-next-line no-undef
          '&password=' + CryptoJS.MD5(this.account.password).toString())
          .then(res => {
            if (res.status === 200 && res.data.status === 200) {
              this.scoreList = res.data.data.answerList
            }
          })
        // @TODO end
      } else {
        this.$router.push('/login')
      }
    },
    formatDate(timeStr) {
      const date = new Date(timeStr)
      date.setHours(date.getHours() - 8) // 将时间减少8小时
      const month = date.getMonth() + 1
      const day = date.getDate()
      const hour = date.getHours()
      const minute = date.getMinutes()
      const second = date.getSeconds()
      return `${month}月${day}日 ${hour}时${minute}分${second}秒`
    },
    // @TODO 获取错误信息
    // showTip(errContent){
    //   let errtest = JSON.parse(errContent.replace(/'/g, '"'));
    // },
    showErrResult(errContent) {
      if (errContent == null) {
        return '还未校验'
      } else {
        let errtest = JSON.parse(errContent.content.replace(/'/g, '"'))
        // console.log(errtest)
        let showTip = errtest.length ? '提示: ' : '完成'
        // console.log('etest:',errtest);
        // let upTime=formatTime(errContent.updateTime);
        // console.log(showTip + errtest)
        return showTip + errtest
      }
    },
    // requestErrResult() {
    //   if (this.account) {
    //     const response = this.axios.get(this.baseUrl + '/err/get', { params: { 'userId': this.account.userId } })
    //     response.then((res) => {
    //       if (res.status === 200) {
    //         let data = res.data.data
    //         console.log('data:', data)

    //         for (let i = 0; i < data.length; i++) {
    //           console.log('data[i]:', data[i])
    //           // let err = JSON.parse(data[i].content)
    //           let err = JSON.parse(data[i].content.replace(/'/g, '"'))
    //           console.log('err:', err)
    //           if (err.length == 0) {
    //             this.$notify({
    //               title: '完成',
    //               dangerouslyUseHTMLString: true,
    //               message: `<h4>${data[i].questionTitle}</h4>
    //               <p>更新时间：${this.formatDate(data[i].updateTime)}</p>`,
    //               duration: 0
    //             })
    //           } else if (new Date(data[i].updateTime) >= new Date(data[i].showTime)) {
    //             // 可以展示具体信息
    //             this.$notify({
    //               title: '提示',
    //               dangerouslyUseHTMLString: true,
    //               message: `<h4>${data[i].questionTitle}</h4>
    //               <p>${err}</p>
    //               <p>更新时间：${this.formatDate(data[i].updateTime)}</p>`,
    //               duration: 0
    //             })
    //           } else {
    //             // 不可展示具体信息
    //             this.$notify({
    //               title: '提示',
    //               dangerouslyUseHTMLString: true,
    //               message: `<h4>${data[i].questionTitle}</h4>
    //               <p>存在错误</p>
    //               <p>更新时间：${this.formatDate(data[i].updateTime)}</p>`,
    //               duration: 0
    //             })
    //           }

    //           // if (err.length > 0) {
    //           //   if (this.compareTime(data[i].questionId)) {

    //           //   } else {
    //           //     this.$notify({
    //           //       title: '提示',
    //           //       message: `第${data[i].questionId}个小实验错误。\n\t\t更新时间：${this.formatDate(data[i].updateTime)}`,
    //           //       duration: 0
    //           //     })
    //           //   }
    //           // } else {
    //           //   this.$notify({
    //           //     title: '完成',
    //           //     message: `第${data[i].questionId}个小实验已检测。\n\t\t更新时间：${this.formatDate(data[i].updateTime)}`,
    //           //     duration: 0
    //           //   })
    //           // }
    //         }
    //       } else {
    //         console.log('请求结果出错。')
    //       }
    //     })
    //   }
    // },
    compareTime(questionId) {
      let now = new Date()
      // let nowYear = now.getFullYear() // 当前年份
      // let nowMonth = now.getMonth() + 1 // 当前月份，需要加一
      // let nowDate = now.getDate() // 当前日期
      // let nowHour = now.getHours() // 当前小时
      // let nowMinute = now.getMinutes() // 当前分钟
      console.log('qid:', questionId)
      let targetTime = new Date(2023, 2, 6, 17, 0) // 2023年3月6日下午5:00
      if (questionId == 1 || questionId == 2) {
        targetTime = new Date(2023, 2, 6, 16, 0) // 2023年3月6日下午5:00
      }
      let targetTimeStamp = targetTime.getTime() // 转化为时间戳
      let nowTimeStamp = now.getTime() // 当前时间的时间戳
      if (nowTimeStamp < targetTimeStamp) {
        console.log('早')
        return false
        // console.log('当前时间早于2023年3月6日下午5:00')
      } else {
        console.log('晚')
        return true
        // console.log('当前时间晚于或等于2023年3月6日下午5:00')
      }
    }
  }
}
</script>
<style scoped >
.question-list {
  width: 100%;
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
}

.collapse-label {
  font-weight: bold;
}

.question-list>>>.el-collapse-item__header {
  font-size: 18px;
  text-align: center;
}

del {
  background: #ff0000bf;
  text-decoration: none;
}

ins {
  background: #00ff22c7;
  text-decoration: none;
}
</style>
