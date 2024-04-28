from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from flask import Flask, request, jsonify
from flask_cors import CORS  # 导入 CORS 类

import checkmodule

app = Flask(__name__)
CORS(app)  # 启用 CORS 中间件，允许来自任何域的请求

@app.route('/check', methods=['POST'])
def check():
    html = request.json.get('html')
    errs = []
    # 打开页面
    driver = checkmodule.initDriver(html)

    # 检查标题
    errs.extend(checkmodule.checkTitle(driver, "大作业"))
    # 检查登入表单
    errs.extend(checkmodule.checkIdExists(driver, "login_form"))
    errs.extend(checkmodule.checkIdExists(driver, "username_input"))
    errs.extend(checkmodule.checkIdExists(driver, "password_input"))
    errs.extend(checkmodule.checkIdExists(driver, "login_submit_button"))
    # 检查登入操作
    errs.extend(checkmodule.checkLogin(driver, "test", "123456"))
    # 检查发帖表单
    errs.extend(checkmodule.checkIdExists(driver, "post_form"))
    errs.extend(checkmodule.checkIdExists(driver, "title_input"))
    errs.extend(checkmodule.checkIdExists(driver, "content_input"))
    errs.extend(checkmodule.checkIdExists(driver, "post_submit_button"))
    # 检查发帖操作
    errs.extend(checkmodule.checkPost(driver, "testing", "Hello World!"))
    # 检查登出操作
    errs.extend(checkmodule.checkLogout(driver))

    driver.quit()

    return jsonify({'response': errs})

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5012)  # 开启一个端口，默认是 5011