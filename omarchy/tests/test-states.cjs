// Run with Node. The actual Quickshell functions run with simulated hardware inputs.
const fs = require('node:fs'), path = require('node:path'), vm = require('node:vm')
const assert = require('node:assert/strict')
const dir = path.resolve(process.argv[2] || 'release')
const s = vm.createContext({})
vm.runInContext(fs.readFileSync(path.join(dir,'State.js'),'utf8'),s)
let count = 0
const art = new Set()
function check(actual, expected) {
  assert.equal(actual,expected)
  if (actual) {
    const b = fs.readFileSync(path.join(dir,'art',actual+'.png'))
    assert.equal(b.readUInt32BE(0),0x89504e47)
    assert.equal(b.readUInt32BE(16), actual.startsWith('app-') ? 32 : 16)
    art.add(actual)
  }
  count++
}
for (let n = 0; n <= 100; n++) {
  check(s.link('wifi',n,true), ['wifi-weak','wifi1','wifi2','wifi3','wifi4'][Math.max(0,Math.floor((n-1)/20))])
  const level = Math.floor((n+5)/10)
  check(s.power(n/100,false,false,false), 'battery'+level)
  check(s.power(n/100,true,false,false), 'charge'+level)
  check(s.power(n/100,true,true,false), 'hold'+level)
}
check(s.power(0.98,false,false,true),'battery10')
check(s.link('disconnected',0,true),'wifi0')
check(s.link('disconnected',0,false),'network-off')
check(s.link('ethernet',0,false),'ethernet')
for(let n=0;n<=150;n++) {
  const band=n>100?4:n>=67?3:n>=34?2:n>0?1:0
  check(s.sound(true,false,n/100,false),['silent','volume1','volume2','volume3','volume-boost'][band])
  check(s.sound(true,false,n/100,true),['headphones','phones1','phones2','phones3','phones4'][band])
  check(s.sound(true,true,n/100,false),'volume0')
  check(s.sound(true,true,n/100,true),'headphones-muted')
}
check(s.sound(false,false,0,false),'volume0')
check(s.radio(false,false,false),'bluetooth-off')
check(s.radio(true,false,true),'bluetooth-search')
check(s.radio(true,true,true),'bluetooth-connected')
check(s.radio(true,false,false),'bluetooth')
check(s.microphone(true,true,10),'mic-muted')
check(s.microphone(false,false,16),'mic-low')
check(s.microphone(false,false,21),'mic')
check(s.microphone(false,false,30),'mic-high')
check(s.microphone(false,true,30),'mic')
for (const [code,name] of [[0,'clear'],[1,'partly'],[3,'cloudy'],[45,'fog'],[53,'drizzle'],[57,'sleet'],[61,'rain'],[75,'snow'],[96,'storm']]) {
 check(s.sky({openMeteoWeatherCode:code,isDay:1}),name)
 check(s.sky({openMeteoWeatherCode:code,isDay:0}),code===0?'night':code===1?'partly-night':name)
}
check(s.sky(null,''),'unknown')
check(s.tray('voxtype','Listening',''),'record')
check(s.tray('voxtype','Transcribing',''),'timer')
check(s.tray('voxtype','Muted',''),'mic-muted')
check(s.tray('voxtype','Ready',''),'dictation')
check(s.tray('hex','Hex',''),'app-Hex')
check(s.tray('anomaly.hex','Hex',''),'app-Hex')
check(s.tray('opencode','Hex',''),'')
check(s.tray('chrome_status_icon_1'),'app-Chrome')
check(s.tray('chrome_status_icon_1','','ChatGPT'),'app-ChatGPT')
check(s.tray('chrome_status_icon_2','Google Chrome',' ChatGPT '),'app-ChatGPT')
check(s.tray('google-chrome','OpenAI',''),'app-ChatGPT')
check(s.tray('chromium','ChatGPT',''),'app-ChatGPT')
check(s.tray('chrome_status_icon_1','','Google Chrome'),'app-Chrome')
check(s.tray('chrome_status_icon_1','','Other site with ChatGPT in title'),'app-Chrome')
check(s.tray('1Password_status_icon_1'),'app-1Password')
check(s.tray('signal-desktop'),'app-Signal')
check(s.tray('unknown-app'),'')
for(const [key,value] of Object.entries(vm.runInContext('('+fs.readFileSync(path.join(dir,'State.js'),'utf8').split("const apps = ")[1].split("\n  const key")[0]+')',s)))check(s.tray(key),'app-'+value)
console.log(count,'cases passed with',art.size,'distinct matching sprites')
