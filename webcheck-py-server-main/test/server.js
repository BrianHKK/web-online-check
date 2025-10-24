const http = require('http');
const url = require('url');
const server = http.createServer((req, res) => {
  let body = '';
  req.on('data', function (data) {
    body += data;
  });
  req.on('end', function () {
    const queryObject = url.parse(body, true).query;
    const html = queryObject.html;
    res.writeHead(200, { 'Content-Type': 'text/html' });
    res.end(html);
  });
});
server.listen(5530);