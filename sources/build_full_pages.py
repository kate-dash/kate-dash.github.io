"""Build a separate full-height portfolio from tracked public HTML; share all images."""
from pathlib import Path
from urllib.parse import urlsplit,urlunsplit
from PIL import Image
import re,subprocess,hashlib,json
R=Path(__file__).resolve().parents[1]
FALLBACK_GIT=Path('/Users/ekaterinazaitseva/.cache/codex-runtimes/codex-primary-runtime/dependencies/bin/fallback/git')
GIT=str(FALLBACK_GIT) if FALLBACK_GIT.exists() else 'git'
PREFIX='/full-pages'
TRACKED=subprocess.check_output([GIT,'ls-files','*.html'],cwd=R,text=True).splitlines()
PAGES=[p for p in TRACKED if p=='index.html' or re.fullmatch(r'(?:projects/[^/]+|branding|landings|multipage|shops|real-estate)/index.html',p)]
ROUTES={'/'+p.removesuffix('index.html') for p in PAGES}
SIZES={}
def href(value):
 u=urlsplit(value)
 if u.netloc and u.netloc!='kate-dash.github.io':return value
 if u.scheme and u.scheme not in ('http','https'):return value
 path=u.path
 if not path.startswith('/'):return value
 target=path if path.endswith('/') else path+'/'
 if target not in ROUTES:return value
 return urlunsplit(('','',PREFIX+target,u.query,u.fragment))
def dimensions(m):
 tag=m.group();src=re.search(r'\bsrc="([^"]+)"',tag)
 if not src or not src.group(1).startswith('/assets/'):return tag
 p=R/src.group(1).split('?')[0].lstrip('/')
 if not p.exists():return tag
 if str(p) not in SIZES:
  try:
   with Image.open(p) as im:SIZES[str(p)]=im.size
  except Exception:return tag
 w,h=SIZES[str(p)];add=''
 if not re.search(r'\bwidth\s*=',tag):add+=f' width="{w}"'
 if not re.search(r'\bheight\s*=',tag):add+=f' height="{h}"'
 return tag[:-1]+add+'>'
def build():
 before={p:hashlib.sha256((R/p).read_bytes()).hexdigest() for p in PAGES}
 for p in PAGES:
  s=(R/p).read_text()
  s=re.sub(r'\bhref="([^"]+)"',lambda m:'href="'+href(m.group(1))+'"',s)
  s=re.sub(r'<script\b[^>]*\bsrc="/assets/site\.js"[^>]*>\s*</script>','',s)
  s=re.sub(r'<div class="viewer-controls">.*?</div>','',s,flags=re.S)
  s=re.sub(r'(<div class="viewer-title">.*?</h2>)\s*<span>.*?</span>',r'\1',s,flags=re.S)
  s=s.replace('aria-label="Прокручиваемый макет:','aria-label="Макет целиком:')
  s=re.sub(r'(<div[^>]*class="(?:screen-body|phone-body)"[^>]*?)\s+tabindex="0"',r'\1',s)
  s=re.sub(r'<body\b([^>]*)>',lambda m:'<body'+(re.sub(r'class="([^"]*)"',lambda c:'class="'+c.group(1)+' full-pages-mode"',m.group(1)) if 'class=' in m.group(1) else m.group(1)+' class="full-pages-mode"')+'>',s,count=1)
  s=re.sub(r'<img\b[^>]*>',dimensions,s)
  s=re.sub(r'<meta\s+name="robots"[^>]*>','',s)
  extra='<meta name="robots" content="noindex,nofollow"><link rel="canonical" href="https://kate-dash.github.io/'+p.removesuffix('index.html')+'"><link rel="stylesheet" href="/full-pages/assets/full-pages.css?v=1">'
  s=s.replace('</head>',extra+'</head>')
  s=s.replace('</body>','<script src="/full-pages/assets/full-pages.js?v=1"></script></body>')
  out=R/'full-pages'/p;out.parent.mkdir(parents=True,exist_ok=True);out.write_text(s)
 assert all(hashlib.sha256((R/p).read_bytes()).hexdigest()==sha for p,sha in before.items()),'Original page changed'
 print(json.dumps({'pages':len(PAGES),'project_pages':sum(p.startswith('projects/') for p in PAGES),'originals_unchanged':True,'image_copies':0},ensure_ascii=False))
if __name__=='__main__':build()
