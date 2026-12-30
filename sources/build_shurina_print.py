"""Build the Shurina print case and its shareable print collection only."""
from pathlib import Path
import json, html
ROOT=Path(__file__).resolve().parents[1]
ASSETS=ROOT/'assets/shurina-print'
META=json.loads((ASSETS/'images.json').read_text())
MAX='https://max.ru/u/f9LHodD0cOJRtevNgAsPIdJZ81ak2rXsJSXaNq3_-pRSbgkGCutx2Pz0Lj0'
ARROW='<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M5 19 19 5M8 5h11v11"/></svg>'
ITEMS=[
 dict(id='symphony',title='Симфония света',kind='Книга · Виктория Шурина',copy='Концепция, дизайн, вёрстка и подготовка книги к печати. Абстрактная живопись объединяет обложку и визуальный образ издания; внутри — спокойная текстовая полоса и выразительные акценты. Вела подготовку файлов и общение с типографией.',details=['symphony-spread','symphony-wrap']),
 dict(id='mother',title='Стать мамой',kind='Книга · Виктория Шурина',copy='Контрастная обложка соединяет силуэт и живописные фрагменты. Внутренние развороты построены на сочетании текста и крупных фотографий: изображения задают паузы и поддерживают личную интонацию книги.',details=['mother-spread']),
 dict(id='muse',title='Тайна Музы за семью замками',kind='Обложка · Виктория Шурина',copy='Линейный рисунок руки, красные губы и каллиграфическое название образуют лаконичную композицию. Белое поле сохраняет акцент на жесте и названии.',details=[]),
 dict(id='library',title='Библиотека №7',kind='Книга · Виктория Шурина',copy='Архитектурная иллюстрация и красный силуэт создают образ обложки. В разворотах тонкие линии, каллиграфические заголовки и рисунки связывают текстовую вёрстку с оформлением издания.',details=['library-spread']),
 dict(id='max',title='Неопределённая стихийность',kind='Обложка · Максим Шурин',copy='Гранёная фиолетовая форма и смещённые цветовые контуры передают движение. Необычная пластика букв продолжает характер иллюстрации; белый фон удерживает композицию собранной.',details=[]),
 dict(id='series',title='Серия книжных обложек',kind='Четыре издания · Виктория Шурина',copy='Фотографические обложки, светлые поля и сочетание шрифтов объединяют четыре книги. Фотографический образ и композиция названия меняются для каждой темы.',details=[],books=['100 ключей для обдумывания','Согласие на роскошь','Как быть самодостаточной с ощущением полноты жизни','Как начать жить в богатстве']),
 dict(id='magazine',title='Люди без границ',kind='Журнал',copy='Крупная журнальная типографика, фотографические коллажи и иллюстрации формируют редакционную подачу. Многоколонная сетка связывает текстовые материалы, интервью и визуальные подборки.',details=['magazine-spread','magazine-fashion']),
 dict(id='exhibition',title='Плакат и роллап',kind='Выставочные материалы',copy='Живописный образ «Симфонии света» перенесён в плакат и три вертикальных роллапа. Масштаб изображения и текстовые зоны адаптированы к разным форматам печати.',details=['rollup-two','rollup-three']),
 dict(id='packaging',title='Упаковка и наклейка',kind='Печатные носители · SHURINA',copy='Геометрический знак и лаконичный набор SHURINA объединены на золотой наклейке. Контраст тонких линий и металлической поверхности делает её акцентом на прозрачной упаковке книги.',details=[]),
]
def image(key,alt,eager=False):
 m=META[key]; w,h=m['width'],m['height']; ss=', '.join(f'/assets/shurina-print/{f} {size}w' for size,f in m['files'])
 return f'<img src="/assets/shurina-print/{m["files"][-1][1]}" srcset="{ss}" sizes="(max-width:760px) calc(100vw - 40px), (max-width:1440px) 90vw, 1280px" width="{w}" height="{h}" alt="{html.escape(alt,quote=True)}" loading="{"eager" if eager else "lazy"}" decoding="async"'+(' fetchpriority="high"' if eager else '')+'>'
def figure(key,alt):
 return '<figure class="print-image'+(' print-rollup' if key.startswith('rollup-') else '')+'">'+image(key,alt)+'</figure>'
def links():
 return f'<div class="case-end-actions"><a href="https://t.me/kate_dash" target="_blank" rel="noopener">Написать в Telegram {ARROW}</a><a href="{MAX}" target="_blank" rel="noopener">Написать в MAX {ARROW}</a></div>'
def page(title,desc,body,collection=False):
 return f'''<!doctype html><html lang="ru"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="description" content="{desc}"><title>{title} | Екатерина Дашкова</title><link rel="stylesheet" href="/assets/style.css"><link rel="stylesheet" href="/assets/yaeger-direction.css"><link rel="stylesheet" href="/assets/portfolio-extensions.css"><link rel="stylesheet" href="/assets/branding-story.css"><link rel="stylesheet" href="/assets/case-system.css"><link rel="stylesheet" href="/assets/branding-review.css"><link rel="stylesheet" href="/assets/shurina-print.css"></head><body class="brand-case branding-review print-case"><header class="site-header wrap"><a class="brand" href="/">Екатерина<span>Дашкова</span></a><nav class="nav" aria-label="Основная навигация"><a href="/#works">Сайты</a><a href="/branding/">Брендинг</a><a href="/print/"{' aria-current="page"' if collection else ''}>Полиграфия</a></nav></header><main>{body}<section class="case-end-cta wrap"><h2>Есть проект? Давайте обсудим</h2>{links()}</section></main><footer class="footer wrap"><a href="/">Портфолио · Екатерина Дашкова</a><a href="/print/">Полиграфия</a></footer><script src="/assets/site.js"></script></body></html>'''
nav='<nav class="print-index" aria-label="Издания">'+''.join(f'<a href="#{x["id"]}">{x["title"]}</a>' for x in ITEMS)+'</nav>'
hero='''<section class="brand-hero"><div class="wrap"><a href="/print/" class="back">Полиграфия</a><div class="brand-hero-meta"><span>Книги · Журнал · Печатные материалы</span></div><h1>Книжный дизайн</h1><div class="project-overview"><dl class="project-overview-facts"><div><dt>Сфера</dt><dd>Издательские проекты</dd></div><div><dt>Моя работа</dt><dd><ul class="scope-list"><li>Дизайн обложек</li><li>Вёрстка изданий</li><li>Допечатная подготовка</li></ul></dd></div></dl><div class="project-overview-main"><div class="case-tags"><span class="tag">Книги</span><span class="tag">Editorial design</span><span class="tag">Полиграфия</span></div><p>Книги Виктории и Максима Шуриных, журнал «Люди без границ» и печатные материалы. От выразительной обложки до системы книжных и журнальных разворотов.</p></div></div>'''+image('symphony','Книга «Симфония света»: обложка и разворот',True)+nav+'</div></section>'
body=hero
for i,x in enumerate(ITEMS,1):
 body+=f'<section id="{x["id"]}" class="brand-section wrap print-section"><div class="brand-section-heading"><span>{i:02} / {x["kind"]}</span><div><h2>{x["title"]}</h2><p>{x["copy"]}</p>'
 if x.get('books'):body+='<ul class="print-book-list">'+''.join(f'<li>{t}</li>' for t in x['books'])+'</ul>'
 body+='</div></div><div class="print-gallery">'
 if x['id']!='symphony':body+=figure(x['id'],x['title']+' — оформление издания' if x['id']!='exhibition' else 'Плакат и роллап «Симфония света»')
 for key in x['details']:body+=figure(key,x['title']+(' — развёртка обложки' if key.endswith('wrap') else (' — страница' if key=='symphony-spread' else ' — разворот')))
 body+='</div></section>'
 if i==4:body+='<div class="review-mid-cta wrap">Нужен дизайн печатного издания? <a href="https://t.me/kate_dash" target="_blank" rel="noopener">Написать в Telegram '+ARROW+'</a></div>'
out=ROOT/'projects/shurina-print/index.html';out.parent.mkdir(parents=True,exist_ok=True);out.write_text(page('Книги и печатные издания','Книжный дизайн, обложки, журнальная вёрстка и печатные материалы для Виктории и Максима Шуриных.',body))
body='<section class="brand-hero"><div class="wrap"><a href="/" class="back">Все проекты</a><div class="brand-hero-meta"><span>Подборка работ</span></div><h1>Полиграфия</h1><p class="print-collection-lead">Книги, обложки, журнальная вёрстка и выставочные материалы.</p></div></section><section class="wrap print-cards" aria-label="Печатные проекты">'
for x in ITEMS:
 url='/projects/shurina-print/#'+x['id'];body+=f'<article class="print-card"><a class="print-card-visual" href="{url}">{image(x["id"],x["title"])}</a><p class="print-card-kind">{x["kind"]}</p><h2><a href="{url}">{x["title"]}</a></h2><a class="print-card-link" href="{url}">Смотреть проект →</a></article>'
body+='</section>'
out=ROOT/'print/index.html';out.parent.mkdir(exist_ok=True);out.write_text(page('Полиграфия — книги и печатный дизайн','Книжные обложки, вёрстка книг и журналов, плакаты и роллапы. Печатные проекты Екатерины Дашковой.',body,True))
print('Built projects/shurina-print/ and print/')
