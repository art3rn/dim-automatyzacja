const fs = require('node:fs');
const path = require('node:path');
const load = name => {
  const file = path.join(__dirname, '..', name);
  expect(fs.existsSync(file)).toBe(true);
  return require(file);
};
test('sum obsługuje dodatnie, ujemne i zero', () => {
  const sum=load('sum.js'); expect(sum(2,3)).toBe(5); expect(sum(-2,2)).toBe(0); expect(sum(-2,-3)).toBe(-5);
});
test('filtr sortuje numerycznie, zachowuje tylko completed i nie zmienia wejścia', () => {
  const f=load('task-filter.js'); const x=[{id:10,title:'B',status:'completed'},{id:1,title:'X',status:'pending'},{id:2,title:'A',status:'completed'}];
  const before=JSON.stringify(x); expect(f(x)).toEqual(['A','B']); expect(JSON.stringify(x)).toBe(before); expect(f([])).toEqual([]);
});
test('config zachowuje oryginalne wartości, fallback i niezależność zwracanych obiektów', () => {
  const old=load('config.js'); const f=load('config-refactored.js');
  for(const env of ['development','testing','staging','production','unknown','toString','__proto__',undefined]) expect(f(env)).toEqual(old(env));
  const a=f('production');a.timeout=1;expect(f('production').timeout).toBe(15000);
});
test('IPv4 sprawdza granice oktetów i cały tekst', () => {
 const f=load('ipv4-validator.js'); for(const s of ['0.0.0.0','255.255.255.255','192.168.1.1','1.2.3.4']) expect(f(s)).toBe(true);
 for(const s of ['256.1.1.1','1.2.3','1.2.3.4.5','01.2.3.4','-1.2.3.4','1.2.3.4\n',' 1.2.3.4','1.2.3.4x',null]) expect(f(s)).toBe(false);
});
test('pary zachowują kolejność i powtórzenia par indeksów', () => {
 const f=load('find-pairs-optimized.js');expect(f([1,2,1,2],3)).toEqual([[1,2],[1,2],[2,1],[1,2]]);
 expect(f([2,2,2],4)).toEqual([[2,2],[2,2],[2,2]]);expect(f([-2,3,1,0],1)).toEqual([[-2,3],[1,0]]);expect(f([],1)).toEqual([]);
 const original=load('find-pairs.js');for(const [a,t] of [[[0.1,0.2,0.3],0.3],[[Number.MAX_SAFE_INTEGER,1,-1],Number.MAX_SAFE_INTEGER-1],[[1,4,2,3,2],5]]) expect(f(a,t)).toEqual(original(a,t));
});
for(const filename of ['fetch-user.js','fetch-user-documented.js']){
 test(filename+' mapuje HTTP 200 na dane użytkownika', async()=>{
  const fn=load(filename);const fetchOld=global.fetch; global.fetch=async()=>({ok:true,json:async()=>({name:'Test',email:'test@example.com',lastLoginTimestamp:0})});
  try {expect(await fn(1)).toEqual({name:'Test',email:'test@example.com',lastLogin:new Date(0)});} finally {global.fetch=fetchOld;}
 });
 test(filename+' zwraca null po HTTP 404 i błędzie sieci',async()=>{
  const fn=load(filename);const fetchOld=global.fetch;const log=jest.spyOn(console,'error').mockImplementation(()=>{});
  try{global.fetch=async()=>({ok:false,status:404});expect(await fn(1)).toBeNull();global.fetch=async()=>{throw new Error('offline');};expect(await fn(1)).toBeNull();}finally{global.fetch=fetchOld;log.mockRestore();}
 });
}
