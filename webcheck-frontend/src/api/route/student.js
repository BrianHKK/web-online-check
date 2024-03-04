import instance from "@/api/instance/javaserver";

import { handle } from "@/utils/utils";

export default {
  async picShot(params) {
    return handle(instance.post("/html/shot", params, { timeout: 200 * 1000 }));
  },

  // 获取学生分数
  async getScoreList(params) {
    const url = `/user/get/score?userId=${params.userId}&username=${params.username}&password=${CryptoJS.MD5(params.password).toString()}`;
    return handle(instance.get(url));
  },
};
