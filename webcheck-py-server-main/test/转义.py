import re

text = """
    let a = "abc\n"; (let b = 123);\n [1, 2, (3, 4)]; # comment
"""

pattern = r'"[^"]*"'  # 匹配引号内部的内容的正则表达式模式
result = re.findall(pattern, text)  # 使用findall方法进行匹配
# print(result)
for res in result:
    tmp = res.replace("\n", "\\n")
    text = text.replace(res, tmp)

print(text)