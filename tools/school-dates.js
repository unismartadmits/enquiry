// Weekly deadline check helper: node tools/school-dates.js [path to a school-dates.js]
// Prints the dates each school page will show, in IST, and exits 1 on a bad file. Changes nothing.
const fs=require('fs'),path=require('path'),vm=require('vm');
const file=process.argv[2]||path.join(__dirname,'..','site-test','assets','school-dates.js'),ctx={window:{}};
vm.runInNewContext(fs.readFileSync(file,'utf8'),ctx);
let bad=0;const no=m=>{bad++;console.log('  <-- '+m)};
for(const [k,s] of Object.entries(ctx.window.usSchoolDates)){
  console.log('\n'+k+' | '+s.course+' | '+s.intake+' | '+s.url+' | last read '+s.checked+(s.check?' | CHECK OFFICIAL SITE':''));
  if(!/^https:/.test(s.url||''))no('url missing');
  if(!s.course||!s.intake||!s.src||!/^\d{4}-\d\d-\d\d$/.test(s.checked||'')||typeof s.check!=='boolean'||!Array.isArray(s.rounds)||!(s.rounds.length||s.roll)){no('a field is missing');continue}
  if(s.roll){console.log('  no dated rounds: '+s.roll.join(' | '));if(s.roll.length!==2||!s.roll.every(x=>x)||s.rounds.length)no('roll needs a short line and a sentence, and no rounds')}
  let last=0;
  for(const r of s.rounds){
    const t=Date.parse(r.d),ok=/^\d{4}-\d\d-\d\dT\d\d:\d\d:00Z$/.test(r.d)&&new Date(t).toISOString().slice(0,16)===r.d.slice(0,16)&&t>last;last=t;
    console.log('  '+r.n+': '+(ok?new Date(t).toLocaleString('en-IN',{timeZone:'Asia/Kolkata',dateStyle:'medium',timeStyle:r.day?undefined:'short'})+' IST'+(t>Date.now()?' (open)':' (closed)'):r.d));
    if(!ok)no('bad date or wrong order');
  }
}
process.exit(bad?1:0);
