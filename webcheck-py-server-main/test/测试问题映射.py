import json

# 读取 实验对应的校验模块列表
# # 打开文件,r是读取,encoding是指定编码格式
# with open('./data.json', 'r', encoding='utf-8') as fp:
#     print(type(fp))  # 输出结果是 <class '_io.TextIOWrapper'> 一个文件类对象
#
#     # load()函数将fp(一个支持.read()的文件类对象，包含一个JSON文档)反序列化为一个Python对象
#     data = json.load(fp)
#     print(data)

code_list = {
    '1': 'exp1-1',
    '2': 'exp1-2',
    '3': 'exp2-1',
    '4': 'exp2-2',
    '5': 'exp3-1',
    '6': 'exp3-2',
    '7': 'exp4-2', # 7是桂林山水
    '8': 'exp4-1',
    '9': 'exp4-3',
    '10': 'exp5-1', # 图像对齐方式应用
    '11': 'exp5-2'  # 图像画廊
}


with open('../data.json', encoding='utf-8') as a:
    # 读取文件
    result = json.load(a)
    print(result)

if result == code_list:
    print('yes')
else:
    print("noe")
