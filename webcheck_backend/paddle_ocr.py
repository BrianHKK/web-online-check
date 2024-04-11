from paddleocr import PaddleOCR, draw_ocr
from flask import Flask, request, jsonify
from flask_cors import CORS  # 导入 CORS 类
from PIL import Image
import os

# Paddleocr目前支持的多语言语种可以通过修改lang参数进行切换
# 例如`ch`, `en`, `fr`, `german`, `korean`, `japan`
app = Flask(__name__)
CORS(app)  # 启用 CORS 中间件，允许来自任何域的请求


def crop_image(image_path, boxes, file, scores):
    image = Image.open(image_path)
    threshold = 60
    for idx, box in enumerate(boxes):
        # 提取四个角点的坐标
        x1, y1 = box[0]
        x2, y2 = box[1]
        x3, y3 = box[2]
        x4, y4 = box[3]
        if (scores[idx] < 0.6):
            x1 -= threshold
            x2 -= threshold
            x3 += threshold
            x4 += threshold
            y1 -= threshold
            y2 -= threshold
            y3 += threshold
            y4 += threshold
        # 找到裁剪区域的最小外接矩形
        left = min(x1, x2, x3, x4)
        top = min(y1, y2, y3, y4)
        right = max(x1, x2, x3, x4)
        bottom = max(y1, y2, y3, y4)
        # 裁剪图像
        cropped_image = image.crop((left, top, right, bottom))
        # 保存图像
        save_path = f'./results/{file}_result_chop_{idx}.jpg'  # 使用 f-string 格式化字符串，加入索引
        cropped_image.save(save_path)


@app.route('/ocr', methods=['POST'])
def ocr():
    file = request.json.get('path')

    ocr = PaddleOCR(
        use_angle_cls=True,
        lang="ch",
        drop_score=0.1,
        det_db_box_threshm=0.1,
        det_db_score_mode="slow",
        use_space_char=False
    )  # need to run only once to download and load model into memory
    img_path = './files/' + file
    empty_img_path = './files/empty.png'
    result = ocr.ocr(img_path, cls=True)
    for idx in range(len(result)):
        res = result[idx]
        for line in res:
            print(line)

    # 创建新文件夹
    if not os.path.exists('./results'):
        os.makedirs('./results')

    # 显示结果
    result_img_path = './results/' + file + '_result.jpg'
    result_img_path2 = './results/' + file + '_result2.jpg'
    result = result[0]
    image = Image.open(img_path).convert('RGB')
    image2 = Image.open(empty_img_path).convert('RGB')
    boxes = [line[0] for line in result]
    txts = [line[1][0] for line in result]
    scores = [line[1][1] for line in result]
    im_show = draw_ocr(image,
                       boxes,
                       None,
                       None,
                       font_path='./fonts/simfang.ttf')
    im_show = Image.fromarray(im_show)
    im_show.save(result_img_path)
    im_show2 = draw_ocr(image2,
                        boxes,
                        txts,
                        scores,
                        0.1,
                        font_path='./fonts/simfang.ttf')
    im_show2 = Image.fromarray(im_show2)
    im_show2.save(result_img_path2)
    # im_show.show()
    crop_image(img_path, boxes, file, scores)
    print("Boxes length:", len(boxes))
    print("Txts length:", len(txts))
    print("Scores length:", len(scores))
    print("Scores length:", txts)

    return jsonify({'response': file + '_result.jpg'}, {'data': result},
                   {'array': file + '_result2.jpg'})


if __name__ == '__main__':
    app.run(debug=True, port=5010)  # 开启一个端口，默认是 5010
