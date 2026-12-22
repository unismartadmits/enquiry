# Saves the photos listed in photos.json into site-test/assets/schools/img as WebP: <slug>-<n>.webp (1280 px) and <slug>-<n>s.webp (640 px).
# Runs in GitHub Actions (.github/workflows/school-photos.yml). Photos already saved are skipped; delete the files to fetch them again.
import io,json,os,sys,time,urllib.parse,urllib.request
from PIL import Image,ImageOps
H=os.path.dirname(os.path.abspath(__file__));OUT=os.path.join(H,'..','..','site-test','assets','schools','img');os.makedirs(OUT,exist_ok=True)
bad=0
for slug,ps in json.load(open(os.path.join(H,'photos.json'),encoding='utf-8')).items():
    for n,p in enumerate(ps,1):
        big=os.path.join(OUT,f'{slug}-{n}.webp');small=os.path.join(OUT,f'{slug}-{n}s.webp')
        if os.path.exists(big) and os.path.exists(small):continue
        u='https://commons.wikimedia.org/wiki/Special:FilePath/'+urllib.parse.quote(p['f'].replace(' ','_'))+'?width=1280'
        for t in range(4):
            try:
                raw=urllib.request.urlopen(urllib.request.Request(u,headers={'User-Agent':'static-site-photo-fetch/1.0 (one-time copy, low rate)'}),timeout=60).read()
                im=ImageOps.exif_transpose(Image.open(io.BytesIO(raw))).convert('RGB');break
            except Exception as e:
                err=e;im=None;time.sleep(6*(t+1))
        if im is None:print('FAILED',slug,n,p['f'],err);bad+=1;continue
        for w,f,q in((1280,big,74),(640,small,72)):
            i=im.copy();i.thumbnail((w,w));i.save(f,'WEBP',quality=q,method=6)
        print('ok',slug,n,im.size);time.sleep(1.5)
sys.exit(1 if bad else 0)
