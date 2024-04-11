from paddleocr import PaddleOCR, draw_ocr
from flask import Flask, request, jsonify
from flask_cors import CORS  # 导入 CORS 类
from PIL import Image
import os

app = Flask(__name__)
CORS(app)  # 启用 CORS 中间件，允许来自任何域的请求


def crop_image(image_path, boxes, file, index, scores):
    image = Image.open(image_path)
    threshold = 60
    for idx, box in enumerate(boxes):
        # 提取四个角点的坐标
        x1, y1 = box[0]
        x2, y2 = box[1]
        x3, y3 = box[2]
        x4, y4 = box[3]
        # 找到裁剪区域的最小外接矩形
        if (scores[idx] < 0.6):
            x1 -= threshold
            x2 -= threshold
            x3 += threshold
            x4 += threshold
            y1 -= threshold
            y2 -= threshold
            y3 += threshold
            y4 += threshold
        left = min(x1, x2, x3, x4)
        top = min(y1, y2, y3, y4)
        right = max(x1, x2, x3, x4)
        bottom = max(y1, y2, y3, y4)
        # 裁剪图像
        cropped_image = image.crop((left, top, right, bottom))
        # 保存图像
        save_path = f'./results_pdf/{file}_result_page_{index}_chop_{idx}.jpg'  # 使用 f-string 格式化字符串，加入索引
        cropped_image.save(save_path)


@app.route('/ocr_pdf', methods=['POST'])
def ocr_pdf():
    file = request.json.get('file')

    ocr = PaddleOCR(
        use_angle_cls=True,
        lang="ch",
        page_num=0,
        drop_score=0.1,
        det_db_box_threshm=0.1,
        det_db_score_mode="slow",
    )  # need to run only once to download and load model into memory
    img_path = './files/' + file
    result = ocr.ocr(img_path, cls=True)
    for idx in range(len(result)):
        res = result[idx]
        for line in res:
            print(line)

    # 显示结果
    import fitz
    import cv2
    import numpy as np
    imgs = []
    with fitz.open(img_path) as pdf:
        for pg in range(0, pdf.pageCount):
            page = pdf[pg]
            mat = fitz.Matrix(2, 2)
            pm = page.getPixmap(matrix=mat, alpha=False)
            # if width or height > 2000 pixels, don't enlarge the image
            if pm.width > 2000 or pm.height > 2000:
                pm = page.getPixmap(matrix=fitz.Matrix(1, 1), alpha=False)

            img = Image.frombytes("RGB", [pm.width, pm.height], pm.samples)
            img = cv2.cvtColor(np.array(img), cv2.COLOR_RGB2BGR)
            imgs.append(img)
            img = Image.fromarray(img)
            img.save('./results_pdf/' + file +
                     '_origin_page_{}.jpg'.format(pg))

    # 创建新文件夹
    if not os.path.exists('./results_pdf'):
        os.makedirs('./results_pdf')

    empty_img_path = './files/empty.png'
    for idx in range(len(result)):
        image2 = Image.open(empty_img_path).convert('RGB')

        res = result[idx]
        image = imgs[idx]
        boxes = [line[0] for line in res]
        txts = [line[1][0] for line in res]
        scores = [line[1][1] for line in res]
        im_show = draw_ocr(image,
                           boxes,
                           None,
                           None,
                           font_path='doc/fonts/simfang.ttf')
        im_show = Image.fromarray(im_show)
        im_show.save('./results_pdf/' + file +
                     '_result_page_{}.jpg'.format(idx))
        im_show2 = draw_ocr(image2,
                            boxes,
                            txts,
                            scores,
                            0.1,
                            font_path='doc/fonts/simfang.ttf')
        im_show2 = Image.fromarray(im_show2)
        im_show2.save('./results_pdf/' + file +
                      '_result2_page_{}.jpg'.format(idx))
        image_path = './results_pdf/' + file + '_origin_page_{}.jpg'.format(
            idx)
        crop_image(image_path, boxes, file, idx, scores)

    return jsonify({'response': result})


if __name__ == '__main__':
    app.run(debug=True, port=5011)  # 开启一个端口，默认是 5011
