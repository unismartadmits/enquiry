# Builds the detailed university pages: python3 tools/schools/build.py
# Reads batch*.py + photos.json, writes site-test/assets/schools/<slug>.js and index.js (which schools are finished).
# school-dates.js belongs to the weekly deadline check: only schools missing there are added, existing dates are never touched.
import glob,hashlib,importlib.util,json,os,re,subprocess,unicodedata
from datetime import datetime
from zoneinfo import ZoneInfo
H=os.path.dirname(os.path.abspath(__file__));A=os.path.join(H,'..','..','site-test','assets');O=os.path.join(A,'schools')
node=lambda f,v:json.loads(subprocess.check_output(['node','-e',"global.window={};require(process.argv[1]);console.log(JSON.stringify(window[process.argv[2]]||{}))",os.path.abspath(f),v]))
slug=lambda t:re.sub(r'^-|-$','',re.sub(r'[^a-z0-9]+','-',unicodedata.normalize('NFD',t.lower()).encode('ascii','ignore').decode()))
QS=node(A+'/qs2027.js','QS27');QB={slug(s[0]):s for s in QS['s']}
PH=json.load(open(H+'/photos.json',encoding='utf-8'));DT=node(A+'/school-dates.js','usSchoolDates');IX={}
def lic(l):
    if l=='CC0':return 'https://creativecommons.org/publicdomain/zero/1.0/'
    m=re.match(r'CC (BY(?:-SA)?) ([\d.]+)$',l)
    if m:return f'https://creativecommons.org/licenses/{m[1].lower()}/{m[2]}/'
    assert l=='Public domain',l;return ''
def nn(d):return {k:v for k,v in d.items() if v not in (None,'')}
for bf in sorted(glob.glob(H+'/batch*.py')):
    sp=importlib.util.spec_from_file_location('b',bf);b=importlib.util.module_from_spec(sp);sp.loader.exec_module(b)
    for k,d in b.C:
        q=QB[k];x=dict(name=q[0],short=d['short'],country=q[1],route=d['route'],site=d['site'],host=re.sub(r'^https://(www\.)?|/.*$','',d['site']))
        cs=[]
        for c in d['courses']:
            c=dict(id=slug(c),n=c) if isinstance(c,str) else nn(c)
            if 'q' in c:c['rank']=q[2][str(c['q'])].rstrip('=')
            cs.append(c)
        ranked=[c for c in cs if 'q' in c]
        assert sorted(str(c['q']) for c in ranked)==sorted(q[2]),(k,'ranked courses do not match QS')
        num=lambda c:int(re.match(r'\d+',c['rank'])[0])
        x['courses']=sorted(ranked,key=num)+[c for c in cs if 'q' not in c]
        assert len({c['id'] for c in cs})==len(cs),(k,'course id twice')
        x['main']=d.get('main') or x['courses'][0]['id'];m=next(c for c in cs if c['id']==x['main'])
        x['course']=d.get('mainName') or (c0:=m['n'])
        for f in('career','aid','facts','src'):
            if f in d:x[f]=d[f]
        ps=[p for i,p in enumerate(PH.get(k,[]),1) if os.path.exists(f'{O}/img/{k}-{i}.webp')]
        if len(ps)!=len(PH.get(k,[])):print('  photos missing for',k)
        if ps:x['photos']=[dict(f=p['f'],c=p['c'],by=p['by'],l=p['l'],lu=lic(p['l'])) for p in ps]
        t=json.dumps(x,ensure_ascii=False)
        assert not re.search(r'[€£₹]|\$\d|tuition|salary',t),(k,'money')
        js=f'/* Built by tools/schools/build.py: edit the batch file, not this one. */\n(window.usSchoolData=window.usSchoolData||{{}})[{json.dumps(k)}]={t};\n'
        open(f'{O}/{k}.js','w',encoding='utf-8').write(js);IX[k]=hashlib.md5(js.encode()).hexdigest()[:8]
        if 'dates' in d and k not in DT:
            D=d['dates'];rs=[];roll=dict(roll=list(D['roll'])) if 'roll' in D else {}
            for i,r in enumerate(D.get('rounds',[]),1):
                n,r=r if isinstance(r,tuple) else (f"{D.get('name','Round')} {i}",r)
                if ' ' in r:rs.append(dict(n=n,d=datetime.strptime(r,'%Y-%m-%d %H:%M').replace(tzinfo=ZoneInfo(D['tz'])).astimezone(ZoneInfo('UTC')).strftime('%Y-%m-%dT%H:%M:00Z')))
                else:rs.append(dict(n=n,d=r+'T18:29:00Z',day=True)) # no closing time given: last minute of that day in India
            DT[k]=dict(course=x['course'],intake=D['intake'],url=D['url'],src=re.sub(r'^https://(www\.)?|/.*$','',D['url'])+', Dec 2026',checked=b.__dict__.get('READ','2026-12-22'),check=False,**roll,rounds=rs)
open(O+'/index.js','w').write('/* Finished detailed university pages: slug -> version of its data file. Built by tools/schools/build.py */\nwindow.US_SCHOOLS='+json.dumps(IX,indent=0)+';\n')
f=A+'/school-dates.js';head=open(f,encoding='utf-8').read().split('window.usSchoolDates=')[0]
J=lambda o:json.dumps(o,ensure_ascii=False)
open(f,'w',encoding='utf-8').write(head+'window.usSchoolDates={\n'+',\n'.join(f' {J(k)}:{{\n  '+','.join(f'{J(a)}:{J(v)}' for a,v in d.items() if a!='rounds')+',\n  "rounds":[\n   '+',\n   '.join(J(r) for r in d['rounds'])+']}' for k,d in DT.items())+'\n};\n')
print(len(IX),'schools,',len(DT),'with dates')
