export const MyFilter = {
  dateFormat: (time) => {
    // 如果传入毫秒级时间戳
    if (typeof time === "number") {
      return MyFilter.timestampToTime(time);
    } else {
      console.log("time before:", time);
      time = time.replace(/-/, "年");
      time = time.replace(/-/, "月");
      time = time.replace(/T/, "日");
      let times = time.split(".");
      return times[0];
    }
  },
  timestampToTime: (timestamp) => {
    timestamp = timestamp - 8 * 60 * 60 * 1000; //（本地时间）东八区减去8小时
    const date = new Date(timestamp) ;
    const year = date.getFullYear();
    const month = MyFilter.addZero(date.getMonth() + 1);
    const day = MyFilter.addZero(date.getDate());
    const hour = MyFilter.addZero(date.getHours());
    const minute = MyFilter.addZero(date.getMinutes());
    const second = MyFilter.addZero(date.getSeconds());
    return `${year}年${month}月${day}日${hour}:${minute}:${second}`;
  },
  addZero: (num) => {
    return num < 10 ? `0${num}` : num;
  },
};
