const fs = require('fs');
const h = fs.readFileSync('../home.page.html', 'utf8');
const key = "window['bootstrap'] = JSON.parse(";
const i = h.indexOf(key) + key.length;
let j = i + 1;
while (!(h[j] === "'" && h[j - 1] !== String.fromCharCode(92))) j++;
const str = eval(h.slice(i, j + 1));
fs.writeFileSync('../bootstrap.json', str);
console.log(str.length);
