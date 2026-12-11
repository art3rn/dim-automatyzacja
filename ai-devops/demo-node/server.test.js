const test = require('node:test');
const assert = require('node:assert/strict');
const handler = require('./server');
test('zwraca status JSON i HTTP 200', () => {
 let status, headers, body;
 handler({}, {writeHead: (s, h) => {status=s;headers=h;}, end: b => {body=b;}});
 assert.equal(status,200);assert.equal(headers['Content-Type'],'application/json');assert.deepEqual(JSON.parse(body),{status:'ok'});
});
