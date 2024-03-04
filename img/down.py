# -*- coding: utf-8 -*-

import json
import requests

data = [
  {
    "imgId": 1,
    "questionId": 2,
    "questionTitle": "实验（一）Google搜索",
    "url": "https://img-blog.csdnimg.cn/d8474331cfd64236ad776b70516835ba.png"
  },
  {
    "imgId": 3,
    "questionId": 8,
    "questionTitle": "实验（四）apple网站",
    "url": "https://source.acexy.cn/view/YPVkPSA"
  },
  {
    "imgId": 4,
    "questionId": 8,
    "questionTitle": "实验（四）apple网站",
    "url": "https://source.acexy.cn/view/YPVkQpI"
  },
  {
    "imgId": 5,
    "questionId": 8,
    "questionTitle": "实验（四）apple网站",
    "url": "https://source.acexy.cn/view/YPVkSTv"
  },
  {
    "imgId": 6,
    "questionId": 8,
    "questionTitle": "实验（四）apple网站",
    "url": "https://source.acexy.cn/view/YPVkedY"
  },
  {
    "imgId": 7,
    "questionId": 7,
    "questionTitle": "实验（四）桂林山水风景图片",
    "url": "https://img-blog.csdnimg.cn/cd1b44f41c664b91b1342a028d853ccd.jpeg"
  },
  {
    "imgId": 8,
    "questionId": 7,
    "questionTitle": "实验（四）桂林山水风景图片",
    "url": "https://img-blog.csdnimg.cn/416704d5f907451da869b1d0182b826c.jpeg"
  },
  {
    "imgId": 9,
    "questionId": 7,
    "questionTitle": "实验（四）桂林山水风景图片",
    "url": "https://img-blog.csdnimg.cn/5e6e73b8c20c49eea4ab4117ac2d1598.jpeg"
  },
  {
    "imgId": 10,
    "questionId": 7,
    "questionTitle": "实验（四）桂林山水风景图片",
    "url": "https://img-blog.csdnimg.cn/2512a28c5c1d47b5a40d47e481f85250.jpeg"
  },
  {
    "imgId": 11,
    "questionId": 10,
    "questionTitle": "实验（五）图像对齐方式的应用",
    "url": "https://img-blog.csdnimg.cn/a4eb949722164bf483cc2d38aee2d0db.png"
  },
  {
    "imgId": 12,
    "questionId": 11,
    "questionTitle": "实验（五）图像画廊",
    "url": "https://img-blog.csdnimg.cn/63e5327905f8483b9006e6e71b4313c5.jpeg"
  },
  {
    "imgId": 13,
    "questionId": 11,
    "questionTitle": "实验（五）图像画廊",
    "url": "https://img-blog.csdnimg.cn/a01046f13fe1482699f77ad87f8ddece.jpeg"
  },
  {
    "imgId": 14,
    "questionId": 11,
    "questionTitle": "实验（五）图像画廊",
    "url": "https://img-blog.csdnimg.cn/173cb4a247344102924fe6713538310d.jpeg"
  },
  {
    "imgId": 15,
    "questionId": 11,
    "questionTitle": "实验（五）图像画廊",
    "url": "https://img-blog.csdnimg.cn/908e471f41394c21bd6ef87d48a4dfa2.jpeg"
  },
  {
    "imgId": 16,
    "questionId": 11,
    "questionTitle": "实验（五）图像画廊",
    "url": "https://img-blog.csdnimg.cn/1c09a12e314748f2bfc6f690f7ce37b7.jpeg"
  },
  {
    "imgId": 17,
    "questionId": 19,
    "questionTitle": "实验（七）新闻",
    "url": "https://source.acexy.cn/view/YPFg5qJ"
  },
  {
    "imgId": 18,
    "questionId": 21,
    "questionTitle": "实验（八）木兰花令",
    "url": "https://img-blog.csdnimg.cn/a76a2b5d48204bf6af3bfde5b6a3ad9e.jpeg"
  },
  {
    "imgId": 19,
    "questionId": 22,
    "questionTitle": "实验（八）Head Line",
    "url": "https://img-blog.csdnimg.cn/676e7f5638234a7696dda2b821491618.jpeg"
  },
  {
    "imgId": 21,
    "questionId": 23,
    "questionTitle": "实验（九）欢度春节",
    "url": "https://img-blog.csdnimg.cn/696bcdb56bc0430cb8433d16645804fd.jpeg"
  },
  {
    "imgId": 22,
    "questionId": 23,
    "questionTitle": "实验（九）欢度春节",
    "url": "https://img-blog.csdnimg.cn/2f6dc3a5e9f94c68ac70c0a03c9107f8.jpeg"
  },
  {
    "imgId": 24,
    "questionId": 32,
    "questionTitle": "实验（十）CASIO计算器",
    "url": "https://img-blog.csdnimg.cn/d9b456ef404a43628989fae0644d862a.png"
  },
  {
    "imgId": 25,
    "questionId": 35,
    "questionTitle": "实验（十二）HUAWEI CONNECT",
    "url": "https://img-blog.csdnimg.cn/59864bf3d3f646f891d2473a986cee37.png"
  }
]

for i, item in enumerate(data):
    num = str(i + 1)
    img_url = item["url"]
    img_data = requests.get(img_url).content
    filename = "exp" + str(num) + "_" + str(num) + ".jpg"
    with open(filename, "wb") as f:
        f.write(img_data)
    print(filename + " downloaded.")