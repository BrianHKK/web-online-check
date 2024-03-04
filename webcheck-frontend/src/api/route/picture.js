import instance from "@/api/instance/pyserver";

export default {
  // 获取html的截图（base64编码）并存储到redis里面
  async picShot(params) {
    return instance.post("/html/shot", params, { timeout: 200 * 1000 });
  },

  // 比较两个图片的相似度
  async compare(params) {
    return instance.post("/pic/comp", params, { timeout: 200 * 1000 });
  },

  // 根据单个答案的base转码及qid，获取相似度
  async answerCompare(params){
    return instance.post("/answer/comp",params,{ timeout: 200 * 1000 });
  }

  // // 上传场景图片
  // async uploadImg(params: any) {
  //   return instance.post(VIDEO_PREFIX_URL + '/uploadImg', params, {
  //     headers:{
  //       "Content-Type":'application/x-www-form-urlencoded;charset=utf-8'
  //     },
  //     timeout: 200 * 1000
  //   })
  // },
};
