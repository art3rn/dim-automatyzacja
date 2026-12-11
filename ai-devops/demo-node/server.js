const http = require('node:http');
function handler(req, res) {
  res.writeHead(200, {'Content-Type': 'application/json'});
  res.end(JSON.stringify({status: 'ok'}));
}
if (require.main === module) http.createServer(handler).listen(process.env.PORT || 3000, '0.0.0.0');
module.exports = handler;
