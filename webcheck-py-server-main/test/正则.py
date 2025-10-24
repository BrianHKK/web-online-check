import re

html_code = """
<html>
<head>
    <title>Test</title>
    <script>
        console.log('Hello, world!');
    </script>
</head>
<body>
    <p>This is a test.</p>
    <script>
        alert('Hello, world!');
    </script>
    <script>console.log('<script>, world!');</script>
    
</body>
</html>
"""

regex = r"<script\b[^>]*>(.*?)</script>"
script_list = re.findall(regex, html_code, re.DOTALL)

print(script_list)

new_html_code = html_code
for script in script_list:
    new_html_code = new_html_code.replace(script,"")

print("----")
print(new_html_code)