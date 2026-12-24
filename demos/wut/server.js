const http = require("http");
http.createServer((q, r) => { let x = 0; for (let i = 0; i < 4e5; i++) x += Math.sqrt(i); r.end(String(x)); }).listen(3000);
