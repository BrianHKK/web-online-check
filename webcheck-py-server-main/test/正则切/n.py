import re

text = '''var content = "abc \n bcd \n" \n
var bcd = "123"\n'''

# 定义正则表达式，匹配双引号内部的换行符
pattern = r'"(.*?(\n).*?)"'

# 替换双引号内部的换行符为 \n
text = re.sub(pattern, lambda m: m.group(0).replace('\n', '\\\\n'), text)

# 输出处理后的字符串
print(text)
