// Run with node tests/interpretations.cjs from the site root.
const fs=require('node:fs'),assert=require('node:assert/strict')
const signs='Aries Taurus Gemini Cancer Leo Virgo Libra Scorpio Sagittarius Capricorn Aquarius Pisces'.split(' ')
const out={},$=id=>out[id]??={},dateText=x=>x
const {longPeriod,houseReading,specific,topics,periods,source,renderPredictions,buildForecast}=Function('signs','$','dateText',fs.readFileSync('web/forecast.js','utf8')+fs.readFileSync('web/predictions.js','utf8')+';return {longPeriod,houseReading,specific,topics,periods,source,renderPredictions,buildForecast}')(signs,$,dateText)
for(let h=1;h<=12;h++){
 for(const field of ['support','challenge','unknown']){
  for(const combined of [field,'mixed','unknown']){
   const [kind,line]=longPeriod({rules:{house:[h],field,combined}})
   assert(line&&!line.includes('undefined'))
   if(combined==='mixed'||combined==='unknown')assert.equal(kind,combined)
   else if(field==='support')assert.equal(kind,({6:'mixed',8:'caution',12:'caution'})[h]||'support')
   else assert.equal(kind,({7:'reduced',9:'reduced',10:'mixed',11:'reduced'})[h]||'challenge')
  }
 }
 for(const count_indication of ['support','challenge','unresolved','mixed_or_neutral']){
  const a=houseReading({house:h,count_indication,sign:h-1,lord:'Moon',lord_sign:3,primary:['Moon'],occupants:[],aspectors:[],planet_natures:{Moon:'support'}})
  assert(a.refs.includes('BPHS 74.14')&&a.refs.includes('BPHS 11.'+(h+1)+' ')&&a.line)
 }
}
const houses=Array.from({length:12},(_,i)=>({house:i+1,sign:i,lord:'Venus',occupants:[],aspectors:[],planet_natures:{Mars:'challenge',Saturn:'challenge',Jupiter:'support'}}))
const g={Venus:{sign:1,houses:[2],navamsa:1,dignity:'own'},Jupiter:{sign:8},Sun:{houses:[10]}}
const d={graha_details:g,chakra_bitmap:{natal:{anchors:[0]}},classical_sudarshana:{rings:[{houses}]}}
const rule=(i,h)=>specific(d,i,houses[h-1])
assert.equal(rule(1,2).kind,'support')
assert.equal(rule(4,7).kind,'support')
assert.equal(rule(5,4).kind,'support')
assert.equal(rule(6,5).kind,'open')
assert.equal(rule(7,5).kind,'open')
assert.equal(rule(8,12).kind,'absent')
houses[1].occupants=['Mars'];houses[11].occupants=['Saturn'];houses[11].aspectors=['Mars']
assert.equal(rule(8,12).kind,'absent')
houses[1].aspectors=['Saturn']
assert.equal(rule(8,12).kind,'movement')
g.Venus.houses=[6]
assert.equal(rule(1,2).kind,'challenge')
g.Venus.dignity='debilitated';houses[9].occupants=['Mars'];houses[6].occupants=['Saturn']
assert.equal(rule(0,10).kind,'challenge')
g.Venus.dignity='exalted';g.Venus.houses=[10];g.Venus.sign=9;houses[8].lord='Sun';g.Jupiter.sign=9
assert.equal(rule(0,10).kind,'support')
g.Jupiter.sign=3;houses[9].aspectors=['Jupiter']
assert.equal(rule(0,10).kind,'open')
assert.equal(rule(2,11).kind,'support')
houses[9].occupants=['Jupiter'];houses[11].occupants=['Jupiter']
assert.equal(rule(3,12).kind,'support')
console.log('Passed 108 period combinations, 48 annual count cases and placement checks.')

const chartText=fs.readFileSync('web/chart.js','utf8')
const minorOrder=Function('signs',chartText.slice(chartText.indexOf('function minorOrder('))+';return minorOrder')(signs)
const rows=fs.readFileSync('docs/padas.csv','utf8').trim().split(/\r?\n/).slice(1)
assert.equal(rows.length,108)
for(const line of rows){
 const fields=line.split(','), names=fields.slice(3,12)
 const row_bits=names.reduce((value,name,i)=>value+signs.indexOf(name)*16**i,0)
 for(let index=0;index<9;index++){
  const minor_index=(index+1)%9
  const order=names.map((name,i)=>name+(i===minor_index?' (active)':''))
  const expected=order.slice(index).concat(order.slice(0,index)).join(' → ')
  assert.equal(minorOrder({index,minor_index,row_bits,row_years:fields[12]}),expected+'. Row total: '+fields[12]+' years.')
 }
}
console.log('Passed 972 Antardaśā displays, including repeated signs.')
