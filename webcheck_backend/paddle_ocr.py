from paddleocr import PaddleOCR, draw_ocr
from flask import Flask, request, jsonify
from flask_cors import CORS  # 导入 CORS 类
import os   

# Paddleocr目前支持的多语言语种可以通过修改lang参数进行切换
# 例如`ch`, `en`, `fr`, `german`, `korean`, `japan`
app = Flask(__name__)
CORS(app)  # 启用 CORS 中间件，允许来自任何域的请求

@app.route('/ocr', methods=['POST'])
def ocr():
    file = request.json.get('path')

    ocr = PaddleOCR(use_angle_cls=True, lang="ch")  # need to run only once to download and load model into memory
    img_path = './files/' + file
    result = ocr.ocr(img_path, cls=True)
    for idx in range(len(result)):
        res = result[idx]
        for line in res:
            print(line)

    # 创建新文件夹
    if not os.path.exists('./results'):
        os.makedirs('./results')

    # 显示结果
    from PIL import Image
    result_img_path = './results/' + file + '_result.jpg'
    result = result[0]
    image = Image.open(img_path).convert('RGB')
    boxes = [line[0] for line in result]
    txts = [line[1][0] for line in result]
    scores = [line[1][1] for line in result]
    im_show = draw_ocr(image, boxes, txts, scores, font_path='./fonts/simfang.ttf')
    im_show = Image.fromarray(im_show)
    im_show.save(result_img_path)
    # im_show.show()
    
    return jsonify({'response': file + '_result.jpg'}, {'data': result})

if __name__ == '__main__':
    app.run(debug=True, port=5010)  # 开启一个端口，默认是 5010
