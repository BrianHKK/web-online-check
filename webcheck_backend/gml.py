from zhipuai import ZhipuAI
from flask import Flask, request, jsonify
from flask_cors import CORS  # 导入 CORS 类

app = Flask(__name__)
CORS(app)  # 启用 CORS 中间件，允许来自任何域的请求
client = ZhipuAI(api_key="b52216ea0664ffa58cc4f5f4d5d7b641.gNoWLM2yHSqB1F4G") # 请填写您自己的APIKey

@app.route('/send_message', methods=['POST'])
def send_message():
    content = request.json.get('content')

    response = client.chat.completions.create(
        model="glm-4",  # 填写需要调用的模型名称
        messages=[
            {"role": "user", "content": content},
        ],
        stream=True,
    )

    complete_sentences = []  # 存储完整的句子
    for chunk in response:
        # 将每个 chunk 的内容连接起来
        chunk_content = chunk.choices[0].delta.content
        complete_sentences.append(chunk_content)

    # 将所有完整的句子连接成一个字符串
    complete_text = ''.join(complete_sentences)

    return jsonify({'response': complete_text})

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)  # 开启一个端口，默认是 5000

# print(complete_text)