"""Update only the public Oiva case; preserve its four final-design previews."""
from pathlib import Path
import re,sys
from PIL import Image
R=Path(__file__).resolve().parents[1]
SOURCE_DIR=Path('/Users/ekaterinazaitseva/Documents/Design/Oiva')
CONTEXT='''<!-- OIVA CONTEXT START -->
<section class="case-text wrap case-copy-section oiva-before-summary" id="before-my-work"><h2>До моей работы</h2><div class="case-text-body"><span class="case-copy-eyebrow">Исходный сайт</span><p>На старом сайте продукт подавался через перечень функций, аналитические показатели и тарифы. Я пересобрала позиционирование и сценарий страницы вокруг причин ухода пользователей, написала тексты и разработала UI в светлой и тёмной темах.</p></div></section>
<section class="case-display case-story-media oiva-before-media"><div class="case-viewers"><section class="case-viewer"><div class="viewer-title"><h2>Сайт до моей работы</h2><span>Листайте макет ↓︎</span></div><div class="screen" id="view-before"><div class="preview-frame-top"><i class="dot"></i><i class="dot"></i><i class="dot"></i></div><div class="screen-body" tabindex="0" aria-label="Прокручиваемый макет: исходный сайт Oiva до моей работы"><img src="/assets/oiva-before-1920.webp" srcset="/assets/oiva-before-960.webp 960w, /assets/oiva-before-1920.webp 1920w" sizes="(max-width:760px) calc(100vw - 32px), 900px" width="1920" height="6347" loading="lazy" decoding="async" alt="Исходный сайт Oiva до работы Екатерины: первый экран, аналитика, тарифы и форма обратной связи"></div></div></section></div></section>
<section class="case-text wrap case-copy-section oiva-live-context"><h2>От Oiva к Voxtrics</h2><div class="case-text-body"><p>После запуска клиент переименовал продукт в Voxtrics и самостоятельно обновил логотип и часть иллюстраций, сохранив основу дизайна. Вёрстку выполнял другой специалист.</p><a class="oiva-live-link" href="https://voxtrics.io/ru" target="_blank" rel="noopener noreferrer">Открыть сайт Voxtrics <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 19 19 5M8 5h11v11"/></svg></a></div></section>
<!-- OIVA CONTEXT END -->'''
LINK='''<a class="oiva-live-link" href="https://voxtrics.io/ru" target="_blank" rel="noopener noreferrer">Действующий сайт · Voxtrics <svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 19 19 5M8 5h11v11"/></svg></a>'''
def update(export=False):
 if export:
  im=Image.open(next(SOURCE_DIR.glob('Стар* Oiva.png'))).convert('RGB')
  for w in [960,1920]:
   h=round(im.height*w/im.width);im.resize((w,h),Image.Resampling.LANCZOS).save(R/f'assets/oiva-before-{w}.webp','WEBP',quality=87,method=6)
 p=R/'projects/oiva/index.html';s=p.read_text()
 old_previews=re.findall(r'<img src="(/assets/oiva-(?:1\.webp|web-dark\.webp|mobile-light\.png|mobile-dark\.png))"',s)
 assert len(old_previews)==4,'Four final-design previews must exist'
 s=re.sub(r'<!-- OIVA CONTEXT START -->.*?<!-- OIVA CONTEXT END -->','',s,flags=re.S)
 s=re.sub(r'<!-- OIVA LIVE LINK START -->.*?<!-- OIVA LIVE LINK END -->','',s,flags=re.S)
 start=s.index('<div class="project-overview-main">');end=s.index('</p>',start)+len('</p>')
 s=s[:end]+'<!-- OIVA LIVE LINK START -->'+LINK+'<!-- OIVA LIVE LINK END -->'+s[end:]
 s=s.replace('<section class="case-end-cta wrap">',CONTEXT+'<section class="case-end-cta wrap">',1)
 if '/assets/oiva-context.css' not in s:s=s.replace('</head>','<link rel="stylesheet" href="/assets/oiva-context.css?v=1"></head>')
 assert old_previews==re.findall(r'<img src="(/assets/oiva-(?:1\.webp|web-dark\.webp|mobile-light\.png|mobile-dark\.png))"',s)
 p.write_text(s)
if __name__=='__main__':update('--export' in sys.argv)
