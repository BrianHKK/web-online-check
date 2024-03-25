from paddleocr import PaddleOCR, draw_ocr
from flask import Flask, request, jsonify
from flask_cors import CORS  # 导入 CORS 类
import os   

app = Flask(__name__)
CORS(app)  # 启用 CORS 中间件，允许来自任何域的请求

@app.route('/ocr_pdf', methods=['POST'])
def ocr_pdf():
    file = request.json.get('file')

    ocr = PaddleOCR(use_angle_cls=True, lang="ch", page_num=0)  # need to run only once to download and load model into memory
    img_path = './files/' + file
    result = ocr.ocr(img_path, cls=True)
    for idx in range(len(result)):
        res = result[idx]
        for line in res:
            print(line)

    # 显示结果
    import fitz
    from PIL import Image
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

    # 创建新文件夹
    if not os.path.exists('./results_pdf'):
        os.makedirs('./results_pdf')

    for idx in range(len(result)):
        res = result[idx]
        image = imgs[idx]
        boxes = [line[0] for line in res]
        txts = [line[1][0] for line in res]
        scores = [line[1][1] for line in res]
        im_show = draw_ocr(image, boxes, txts, scores, font_path='doc/fonts/simfang.ttf')
        im_show = Image.fromarray(im_show)
        im_show.save('./results_pdf/result_page_{}.jpg'.format(idx))

    return jsonify({'response': result})

if __name__ == '__main__':
    app.run(debug=True, port=5011)  # 开启一个端口，默认是 5011
