import base64
from PIL import Image
from io import BytesIO
from connection import connect_redis
import json
import os
# 获取当前文件的路径
current_file_path = os.path.abspath(__file__)
# 获取父级目录的路径
parent_directory_path = os.path.dirname(current_file_path)

question_id = 35
question_pic_name = "exp12.png"


def read_image_to_base64(file_path):
    # 打开图像文件
    with open(file_path, 'rb') as f:
        img = Image.open(f)

        # 将图像文件转换成BytesIO对象
        img_io = BytesIO()
        img.save(img_io, format='PNG')
        img_data = img_io.getvalue()

        # 将图像数据转换成Base64编码
        img_base64 = base64.b64encode(img_data).decode()
        print(img_base64)
        return img_base64


def render_base64_to_image(base64_data):
    # 将Base64编码转换成图像数据
    img_data = base64.b64decode(base64_data)

    # 将图像数据转换成PIL Image对象
    img = Image.open(BytesIO(img_data))

    return img


def read_to_html():

    r = connect_redis()
    value = r.get("pic_question_" + str(question_id))
    json_value = json.loads(value)
    base64_str = json_value.get('base64')
    print(base64_str)

    html = f'<img src="{base64_str}" />'
    # 将HTML字符串写入到index.html文件中
    with open('index.html', 'w') as f:
        f.write(html)
    # 调用函数渲染base64值
    # render_base64_to_image(base64_str)


def set_to_redis():
    base64_str = read_image_to_base64(
        os.path.join(parent_directory_path, question_pic_name))

    r = connect_redis()
    r.set("pic_question_" + str(question_id), json.dumps(
        {"base64": "data:image/png;base64," + base64_str, "questionId": question_id}))


set_to_redis()
read_to_html()
