import http.server
import json


class RequestHandler(http.server.SimpleHTTPRequestHandler):

    def do_GET(self):
        if self.path == '/user':
            self.send_response(200)
            self.send_header('Content-type', 'application/json')
            self.end_headers()

            # 解析 URL 中的参数
            params = self.parse_query_string(self.path)

            # 获取 user_id 参数值
            user_id = params.get('user_id')

            # 构建响应 JSON 数据
            response_data = {'user_id': user_id}

            # 将响应数据转换为 JSON 字符串
            response_json = json.dumps(response_data)

            # 发送响应数据
            self.wfile.write(response_json.encode())
        else:
            self.send_response(404)
            self.end_headers()

    def parse_query_string(self, query_string):
        query_dict = {}
        if '?' in query_string:
            query_string = query_string.split('?')[1]
        for query in query_string.split('&'):
            query_key, query_val = query.split('=')
            query_dict[query_key] = query_val
        return query_dict


if __name__ == '__main__':
    httpd = http.server.HTTPServer(('localhost', 8000), RequestHandler)
    print('Server started at http://localhost:8000')
    httpd.serve_forever()
