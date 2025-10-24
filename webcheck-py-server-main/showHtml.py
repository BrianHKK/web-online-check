from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
import time
import importlib
import re

# 动态导入模块
module = importlib.import_module("exp11-1")


# 加载 HTML 代码
html = """
<!DOCTYPE html>
<html lang="en">

<head>
    <meta charset="UTF-8">
    <meta http-equiv="X-UA-Compatible" content="IE=edge">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>登录页面</title>
    <style>
        div {
            margin-bottom: 5px;
        }

        .box {
            max-width: 300px;
            text-align: left;
            line-height: 1.5rem;
            border: 1px solid blue;
        }

        .align-left {
            text-align: left;
        }

        .label-text {
            display: inline-block;
            width: 65px;
            /*要保证能放得下最长的文字，也可以设置为溢出隐藏形式 overflow: hidden;*/
            text-align: justify;
            text-align-last: justify;
            vertical-align: middle;
            /*保证文字和input框上下是对齐的*/
        }

        #up {
            display: flex;
            justify-content: center;
            align-items: center;
            margin-top: 15px;
        }
    </style>
</head>

<body>
    <form>
        <fieldset class="box">
        <span><!-- :ASd ，。，,。.：  --></span>
            <legend class="align-left">登录页面</legend> <label> <span class='label-text'>用户名：</span> <input type="text"
                    name="username" /></label> <br /> <label> <span class='label-text'> 密码：</span> <input
                    type="password" name="password" /></label> <br /> <label> <span class='label-text' name="password">
                    类型：</span>
                <div style="display: inline-block;"> <input type="radio" name="usertype"
                        value="管理员" />管理员&nbsp;&nbsp;&nbsp; <input type="radio" name="usertype" value="普通用户" />普通用户
                </div>
            </label>
            <div style="display: inline-block;margin-left: 72px;"> <input type="checkbox" name="remember" />记住密码 <input
                    type="checkbox" name="autologin" />自动登录 </div>
            <div id="up"> <input type="submit" value="提交" style="margin-right: 80px;"> <input type="reset" value="重置">
            </div>
        </fieldset>
    </form>
</body>

</html>
"""


# options = {
#     "answer_id": 2017,
#     "question_id": 23,
#     "user_id": "test",
#     "content": html
#     # "update_time": update_time,
#     # "score": score,
#     # "submit_times": submit_times
# }

# 调用模块中的函数并获取返回值
result = module.check(html, options=None)
print(result)


def remove_html_comments(html):
    # 使用正则表达式替换掉注释
    cleaned_html = re.sub(r'<!--.*?-->', '', html, flags=re.DOTALL)
    return cleaned_html


print("========================")
html = remove_html_comments(html)
result = module.check(html, options=None)

print(result)
