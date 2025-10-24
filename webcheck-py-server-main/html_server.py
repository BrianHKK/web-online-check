# -*- coding: utf-8 -*-
import comparemodule
import http.server
import socketserver
import json
from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.chrome.options import Options

import time
import importlib
import redis
import threading

import io
import base64
from PIL import Image
import requests
import socket
from queue import Queue
from utils.connection import connect_redis, disconnect_redis
from config import base_url

# 设置连接超时时间为10秒
socket.setdefaulttimeout(90)

# 全局的Redis缓存队列
waiting_redis_list = Queue()

PIC_PREFIX = "pic_"
ANSWER_PREFIX = "answer_"
QUESTION_PREFIX = "question_"

question_size = {
    23: {
        "width": 1024,
        "height": 600
    },
    30: {
        "width": 800,
        "height": 700,
    },
    32: {
        "width": 475,
        "height": 525,
    },
    35: {
        "width": 1000,
        "height": 900,
    }
}


def getPic(html, width, height):
    try:
        # 创建 Chrome 浏览器实例(无头模式)
        options = Options()
        options.add_argument('--headless')
        # options.add_argument('--disable-gpu')
        driver = webdriver.Chrome(options=options)
        # driver = webdriver.Chrome()
        # driver.maximize_window()
        driver.get("about:blank")
        driver.execute_script(f"""document.write(`{html}`);""")
        driver.set_window_size(width, height)  # 设置浏览器窗口大小
        wait = WebDriverWait(driver, 3)
        wait.until(EC.presence_of_element_located((By.TAG_NAME, "body")))

        # 执行 JavaScript 代码
        # driver.execute_script("""
        #     document.body.innerHTML += "<div style='display:none;' class='hidden'></div>";
        # """)

        # 等待重绘结束事件的触发
        if "img" in driver.page_source:
            try:
                # 等待img元素加载完毕
                wait = WebDriverWait(driver, 15)
                img_element = wait.until(
                    EC.visibility_of_element_located((By.TAG_NAME, 'img')))
                print("check img")
            except Exception as e:
                print("图片看不到")

        time.sleep(0.2)

        # 访问网页并截图
        # driver.get('http://www.example.com')
        total_height = driver.execute_script(
            "return document.body.scrollHeight")
        print("total_height", total_height)
        offsetHeight = driver.execute_script(
            "return document.body.offsetHeight;")
        print("viewport_height", offsetHeight)

        if total_height < offsetHeight:
            driver.set_window_size(width, total_height)  # 设置浏览器窗口大小
            print(f"截图宽高 totalheight：{width} * {total_height}")
        else:
            print(
                f"截图宽高 offsetHeight {str(width)}  *  {str(offsetHeight + 1)}")
            driver.set_window_size(width, offsetHeight)  # 设置浏览器窗口大小
        # print(viewport_height)
        #
        # slices = []
        # for i in range(0, total_height, viewport_height):
        #     driver.execute_script(f"window.scrollTo(0, {i})")
        #     slices.append(driver.get_screenshot_as_png())
        # screenshot = Image.new('RGB', (driver.execute_script("return window.innerWidth"), total_height))
        # offset = 0
        # for slice in slices:
        #     img = Image.open(io.BytesIO(slice))
        #     screenshot.paste(img, (0, offset))
        #     offset += img.size[1]
        # buffer = io.BytesIO()
        # screenshot.save(buffer, format='PNG')
        # base64_str = base64.b64encode(buffer.getvalue()).decode()
        # print(base64_str)

        # print(time.time())
        # 等待 5 秒

        screenshot_base64 = "data:image/png;base64," + driver.get_screenshot_as_base64()
        print("screenshot:", screenshot_base64[:30])
        # screenshot_base64 =
        # screenshot_base64 = "data:image/png;base64," +  base64_str
        time.sleep(2)
        # 关闭浏览器
        driver.quit()
        return screenshot_base64
    except Exception as e:
        print("err:" + str(e))
        return ""


def processPic(base64_str, answer_id=None, question_id=None, similarity=None):
    try:
        assert answer_id is not None or question_id is not None
    except Exception as e:
        print("Err answer_id and question_id are None")
        return
    # answer_id = str(answer_id)
    # question_id = str(question_id)

    try:
        # 连接redis
        redis_conn = connect_redis()
        key = PIC_PREFIX
        # 将对象序列化为JSON字符串，并存储到Redis中
        obj = {'base64': base64_str}
        if answer_id is not None:
            obj['answerId'] = answer_id
            key += (ANSWER_PREFIX + str(answer_id))
        elif question_id is not None:
            obj['questionId'] = question_id
            key += (QUESTION_PREFIX + str(question_id))

        if similarity is not None:
            obj["similarity"] = similarity

        json_str = json.dumps(obj)
        redis_conn.set(key, json_str)
        print(f"set {key} success")
    except Exception as e:
        print(f"set {key} err:" + str(e))

    # 从Redis中获取JSON字符串，并反序列化为Python对象
    # json_str = redis_conn.get(f"pic_{answerId}")
    # obj = json.loads(json_str)
    # print(obj['base64'])


def check_code(html, title):
    code_list = {
        '1': 'exp1-1',
        '2': 'exp1-2',
        '3': 'exp2-1',
        '4': 'exp2-2',
        '实验（一）求知家园': 'exp1-1',
        '实验（一）Google搜索': 'exp1-2',
        '实验（二）自荐信': 'exp2-1',
        '实验（二）数学方程式': 'exp2-2'
    }
    data = {}
    if title in code_list.keys():
        # 动态导入模块
        module = importlib.import_module(code_list[title])
        # 调用模块中的函数并获取返回值
        result = module.check(html)
        print(result)
        data = {'message': result, 'status': 200}
    else:
        data = {'message': "实验标题不匹配", 'status': 400}
    return data


# 请求问题的html
def get_question_html(question_id):
    url = base_url + '/question/search'
    params = {'questionId': question_id}  # 替换成实际的questionId
    response = requests.get(url, params=params)

    if response.status_code == 200:
        data = response.json()
        # print(data["data"])
        return data["data"]
    else:
        print('请求失败，状态码：', response.status_code)
        return None


class Handler(http.server.SimpleHTTPRequestHandler):
    def do_OPTIONS(self):
        self.send_response(200, "OK")
        self.send_header('Access-Control-Allow-Origin', '*')
        self.send_header('Access-Control-Allow-Methods',
                         'GET, POST, PUT, DELETE, OPTIONS')
        self.send_header('Access-Control-Allow-Headers',
                         'Content-Type, Authorization, X-Requested-With')
        self.end_headers()

    def do_POST(self):
        global waiting_redis_list

        # 截图并缓存base64数据
        if self.path == '/html/shot':
            length = int(self.headers['Content-Length'])
            post_data = self.rfile.read(length).decode('utf-8')
            json_data = json.loads(post_data)
            # 获取json的参数
            html = json_data.get('html')
            answer_id = json_data.get('answerId')
            question_id = json_data.get('questionId')
            cache = json_data.get("cache")
            width = json_data.get("width")
            height = json_data.get("height")

            start_time = time.time()
            print("post data to shot: answer(" + str(answer_id) +
                  ") question(" + str(question_id) + ")")
            print(f"width:{width} ， height: {height}")
            if width is None:
                if question_size.get(question_id) == None:
                    width = 1024
                else:
                    width = question_size.get(question_id).get("width")
            if height is None:
                if question_size.get(question_id) == None:
                    height = 800
                else:
                    height = question_size.get(question_id).get("height")

            print(
                f"{str(question_id)} / {str(answer_id)} shot size : {str(width)} + {str(height)}")
            print(f"use cache? : {cache}")
            base64_str = ''
            key = PIC_PREFIX
            waiting_redis_obj = {}
            # 如果是学生的答案，就额外存储
            if answer_id is not None:
                key += (ANSWER_PREFIX + str(answer_id))
                print("stu: " + key)
                waiting_redis_obj["answerId"] = answer_id
            # 如果是实验的答案，就额外存储
            elif question_id is not None:
                key += (QUESTION_PREFIX + str(question_id))
                print("tea: " + key)
                waiting_redis_obj["questionId"] = question_id

            # 从redis处获取缓存，若无，则增加到等待队列
            similarity = None
            if cache is True:
                # 连接Redis
                redis_conn = connect_redis()
                # 查看指定key是否存在
                if redis_conn.exists(key):
                    obj = json.loads(redis_conn.get(key))
                    base64_str = obj["base64"]
                    similarity = obj.get("similarity")
                    print(f"Cached get {key} ")

                else:
                    # 渲染并截图
                    base64_str = getPic(html, width, height)
                    waiting_redis_obj["base64"] = base64_str
                    # 存到缓存
                    waiting_redis_list.put(waiting_redis_obj)

                print(f"waiting_redis_list len:{waiting_redis_list.qsize()}")

            # 如果不适用缓存
            else:
                if html is not None:
                    # 渲染并截图
                    base64_str = getPic(html, width, height)
                    waiting_redis_obj["base64"] = base64_str
                    # 存到缓存
                    waiting_redis_list.put(waiting_redis_obj)
                else:
                    print("又不用缓存，又不")

            result = {
                'code': 200,
                'result': {
                    'base64': base64_str
                }
            }
            print("end shot")

            end_time = time.time()
            execution_time = end_time - start_time  # 计算执行时间
            print(f"程序执行时长: {execution_time}秒")

            if similarity is not None:
                result["result"]["similarity"] = similarity

            # 存到缓存
            # waiting_redis_list.append({
            #     "answerId":answer_id,
            #     "base64":base64,
            #     "questionId":question_id
            # })

            # 将Python对象转换成JSON字符串
            json_str = json.dumps(result)

            # print("返回的结果：" + json_str)
            # self.send_header('Content-Type', 'application/json')
            self.send_response(200)
            self.send_header('Access-Control-Allow-Origin', '*')
            self.send_header('Access-Control-Allow-Methods', 'POST')
            self.send_header('Access-Control-Allow-Headers', 'Content-Type')
            self.end_headers()
            # 返回结果
            self.wfile.write(json_str.encode())

        # 比较两个图片的相似度
        elif self.path == '/pic/comp':
            length = int(self.headers['Content-Length'])
            post_data = self.rfile.read(length).decode('utf-8')
            json_data = json.loads(post_data)
            # 获取json的参数
            pic1 = json_data['pic1']
            pic2 = json_data['pic2']

            self.send_response(200)
            self.send_header('Access-Control-Allow-Origin', '*')
            self.send_header('Access-Control-Allow-Methods', 'POST')
            self.send_header('Access-Control-Allow-Headers', 'Content-Type')
            self.end_headers()
            data = {}
            # 构造响应体
            if pic1 is None or pic2 is None:
                data = {
                    'code': 400,
                    'message': "传入的参数为空"
                }
            else:
                similarity = comparemodule.compare(pic1, pic2)
                print("similarity:" + str(similarity))
                data = {
                    'code': '200',
                    'data': {
                        "similarity": similarity
                    }
                }

            json_data = json.dumps(data).encode('utf-8')
            self.wfile.write(json_data)

        # 根据答案的html以及对应的问题id，分析对应的相似度，并存储
        elif self.path == "/answer/comp":
            start_time = time.time()

            length = int(self.headers['Content-Length'])
            post_data = self.rfile.read(length).decode('utf-8')
            json_data = json.loads(post_data)
            # 获取json的参数
            pic1 = json_data['pic1']
            answer_id = json_data['answerId']
            question_id = json_data['questionId']
            # 获取问题的html截图
            question_picture_key = PIC_PREFIX + \
                QUESTION_PREFIX + str(question_id)
            redis_conn = connect_redis()
            pic2 = ""
            # TODO: 获取question缓存
            if redis_conn.exists(question_picture_key):
                obj = json.loads(redis_conn.get(question_picture_key))
                base64_str = obj["base64"]

                print(f"Cached get {question_picture_key} : {base64_str[:30]}")
                pic2 = base64_str
            else:
                q_html = get_question_html(question_id)
                width = 1024
                height = 800
                if question_size.get(question_id) is not None:
                    width = question_size.get(question_id).get("width")
                if question_size.get(question_id) is not None:
                    height = question_size.get(question_id).get("height")
                pic2 = getPic(q_html, width, height)
                waiting_redis_list.put({
                    "base64": pic2,
                    "questionId": question_id
                })
                print(f"waiting_redis_list len:{waiting_redis_list.qsize()}")

            disconnect_redis(redis_conn)

            self.send_response(200)
            self.send_header('Access-Control-Allow-Origin', '*')
            self.send_header('Access-Control-Allow-Methods', 'POST')
            self.send_header('Access-Control-Allow-Headers', 'Content-Type')
            self.end_headers()
            data = {}

            if pic1 is None or pic2 is None:
                print("传入的参数为空：" + str(pic1 is None) + str(pic2 is None))

            # 构造响应体
            similarity = comparemodule.compare(pic1, pic2)
            print("similarity:" + str(similarity))
            data = {
                'code': '200',
                'data': {
                    "similarity": similarity
                }
            }
            json_data = json.dumps(data).encode('utf-8')
            print(f"join {answer_id}  - {question_id} : {similarity}")
            waiting_redis_list.put({
                "answerId": answer_id,
                "base64": pic1,
                "questionId": question_id,
                "similarity": similarity
            })
            print(f"waiting_redis_list len:{waiting_redis_list.qsize()}")
            end_time = time.time()
            execution_time = end_time - start_time  # 计算执行时间
            print(f"程序执行时长: {execution_time}秒")

            self.wfile.write(json_data)
        elif self.path == '/html/check':
            length = int(self.headers['Content-Length'])
            post_data = self.rfile.read(length).decode('utf-8')
            json_data = json.loads(post_data)
            # 获取json的参数
            html = json_data['html']
            title = json_data['title']
            self.send_response(200)
            # self.send_header('Content-Type', 'text/html')
            self.end_headers()

            # 构造响应体
            data = check_code(html, title)
            json_data = json.dumps(data).encode('utf-8')
            self.wfile.write(json_data)


# 创建服务器端
PORT = 5530
Handler = Handler
socketserver.TCPServer.allow_reuse_address = True
httpd = socketserver.TCPServer(("", PORT), Handler)
print("serving at port", PORT)


# 新建线程执行做redis缓存
def check_and_process():
    global waiting_redis_list
    while True:
        # 处理需求
        try:
            req = waiting_redis_list.get()
            print("Processing request:" + str(req.get("answerId")) + " - " + str(req.get("questionId")) + " " + str(
                req.get("similarity")))
            processPic(req["base64"], req.get("answerId"),
                       req.get("questionId"), req.get("similarity"))
        except Exception as e:
            print("check_and_process error:" + str(e))


# 创建并启动线程
for i in range(2):
    t = threading.Thread(target=check_and_process)
    t.start()
    print(f"Thread {i+1} started")

httpd.serve_forever()
