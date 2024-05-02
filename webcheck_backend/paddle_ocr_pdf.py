from paddleocr import PaddleOCR, draw_ocr
from flask import Flask, request, jsonify
from flask_cors import CORS  # 导入 CORS 类
from PIL import Image
import os
import cv2
import numpy as np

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


# 处理，计算图片倾斜角度，然后旋转图片，纠正图片
def correct_skew(img):
    # 将图像转换为灰度图
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # 使用 Canny 边缘检测算法
    edges = cv2.Canny(gray, 50, 150, apertureSize=3)

    # 使用霍夫变换检测直线
    lines = cv2.HoughLinesP(edges, 1, np.pi / 180, 100, minLineLength=100, maxLineGap=10)

    # 检查是否检测到直线
    if lines is None:
        print("No lines detected. Using default angle.")
        return img

    # 计算直线角度的中位数
    angles = []
    for line in lines:
        x1, y1, x2, y2 = line[0]
        angle = np.arctan2(y2 - y1, x2 - x1) * 180.0 / np.pi
        angles.append(angle)

    # 计算直线角度的中位数
    median_angle = np.median(angles)

    # 对图像进行旋转
    rotated = rotate_image(img, median_angle)

    return rotated


# 旋转纠正图片
def rotate_image(img, angle):
    # 获取图像的中心点坐标
    height, width = img.shape[:2]
    center = (width / 2, height / 2)

    # 计算旋转矩阵
    matrix = cv2.getRotationMatrix2D(center, angle, 1.0)

    # 进行图像旋转
    rotated = cv2.warpAffine(img, matrix, (width, height), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE)

    return rotated


@app.route('/ocr_pdf', methods=['POST'])
def ocr_pdf():
    file = request.json.get('file')
    rotate = request.json.get('rotate')

    result = []
    # 显示结果
    import fitz
    imgs = []
    pdf_path = './files/' + file
    with fitz.open(pdf_path) as pdf:
        for pg in range(0, pdf.pageCount):
            page = pdf[pg]
            mat = fitz.Matrix(2, 2)
            pm = page.getPixmap(matrix=mat, alpha=False)
            # if width or height > 2000 pixels, don't enlarge the image
            if pm.width > 2000 or pm.height > 2000:
                pm = page.getPixmap(matrix=fitz.Matrix(1, 1), alpha=False)

            img = Image.frombytes("RGB", [pm.width, pm.height], pm.samples)
            img = cv2.cvtColor(np.array(img), cv2.COLOR_RGB2BGR)
            img = Image.fromarray(img)
            img_path = (
                './results_pdf/' + file +
                '_origin_page_{}.jpg'.format(pg)
            )
            img.save(img_path)
            # 启用图像倾斜校正
            if (rotate is True):
                img = cv2.imread(img_path)
                # 对图像进行倾斜纠正
                corrected_image = correct_skew(img)
                # 保存纠正后的图像
                cv2.imwrite(img_path, corrected_image)
                imgs.append(corrected_image)
            else:
                imgs.append(img)
    
    for idx in range(len(imgs)):
        image = imgs[idx]
        img_path = (
            './results_pdf/' + file +
            '_origin_page_{}.jpg'.format(idx)
        )
        ocr = PaddleOCR(
            use_angle_cls=True,
            lang="ch",
            page_num=0,
            drop_score=0.1,
            det_db_score_mode="slow",
        )  # need to run only once to download and load model into memory
        result.append(ocr.ocr(img_path, cls=True))
        # for idy in range(len(result)):
        #     res = result[idx][idy]
        #     for line in res:
        #         print(line)

    # 创建新文件夹
    if not os.path.exists('./results_pdf'):
        os.makedirs('./results_pdf')

    empty_img_path = './files/empty.png'
    for idx in range(len(imgs)):
        res = result[idx][0]
        image = imgs[idx]
        img_path = (
            './results_pdf/' + file +
            '_origin_page_{}.jpg'.format(idx)
        )

        image = Image.open(img_path).convert('RGB')
        image2 = Image.open(empty_img_path).convert('RGB')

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
        crop_image(img_path, boxes, file, idx, scores)

    return jsonify({'response': result})


if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5011)  # 开启一个端口，默认是 5011
