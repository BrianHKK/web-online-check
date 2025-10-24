import re


def remove_html_comments(html):
    # 使用正则表达式替换掉注释
    cleaned_html = re.sub(r'<!--.*?-->', '', html, flags=re.DOTALL)
    return cleaned_html


# 例子
html_with_comments = '''
<html>
    <head>
        <title>Example</title>
    </head>
    <body>
        <!-- This is a comment 
        
        ：
        
        -->
        <p>Some text</p>
        <!-- Another comment -->
    </body>
</html>
'''

cleaned_html = remove_html_comments(html_with_comments)
print(cleaned_html)
