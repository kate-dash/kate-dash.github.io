"""Apply the Unity application gallery to the existing case; no other page is changed."""
from pathlib import Path
import html,json,re
R=Path(__file__).resolve().parents[1]
GROUPS=[
 ('Айдентика в пространстве','Вывески, флаги, спортивные баннеры и настенная графика формируют узнаваемое пространство кэмпа. Крупные цветовые поля и линейные иконки работают на разных масштабах.',['flags','sign-close','sports','wall']),
 ('Мерч и печатные материалы','Компактный знак, тематические иконки и фирменные цвета объединяют одежду, посуду и полиграфию. Масштаб графики меняется под формат носителя.',['apparel','tableware','stationery','facade']),
 ('Экологическая коммуникация','Для сортировки отходов использованы отдельные цвета и пиктограммы категорий. Та же система продолжается в экологических баннерах кэмпа.',['bins','eco']),
 ('Графика в движении','Цвет и крупные буквы объединяют оформление лестницы, автомобиля и гидроцикла. Композиция адаптирована к форме каждого носителя.',['stairs','car','jetski'])
]
def update():
 p=R/'projects/unity-branding/index.html'; s=p.read_text()
 data={i['key']:i for i in json.loads((R/'sources/unity-applications.json').read_text())}
 def image(key,hero=False,wide=False):
  a=data[key]; v=a['versions'][-1]
  ss=', '.join(f'{x["src"]} {x["width"]}w' for x in a['versions'])
  attrs='fetchpriority="high" loading="eager"' if hero else 'loading="lazy"'
  sizes='(max-width: 760px) calc(100vw - 40px), (max-width: 1200px) 90vw, 1280px' if hero or wide else '(max-width: 760px) calc(100vw - 40px), (max-width: 1200px) 45vw, 640px'
  return f'<img class="{"brand-hero-image" if hero else "unity-application-image"}" src="{v["src"]}" srcset="{ss}" sizes="{sizes}" width="{v["width"]}" height="{v["height"]}" alt="{html.escape(a["alt"])}" {attrs} decoding="async">'
 s=re.sub(r'<!-- UNITY APPLICATIONS START -->.*?<!-- UNITY APPLICATIONS END -->','',s,flags=re.S)
 s=re.sub(r'<img class="brand-hero-image"[^>]*>',image('entrance',True),s,count=1)
 # Replace the earlier application spread with the expanded gallery; retain the identity system and website.
 s=re.sub(r'<section class="brand-section wrap"><div class="brand-section-heading"><span>01 / Айдентика в действии</span>.*?</section>','',s,count=1,flags=re.S)
 blocks=[]
 for n,(title,body,keys) in enumerate(GROUPS,1):
  figs=''.join(f'<figure class="unity-application{" unity-application-wide" if len(keys)%2 and j==len(keys)-1 else ""}">{image(k,wide=bool(len(keys)%2 and j==len(keys)-1))}</figure>' for j,k in enumerate(keys) if k in data)
  blocks.append(f'<section class="brand-section wrap unity-applications"><div class="brand-section-heading"><span>{n:02} / {title}</span><div><h2>{title}</h2><p>{body}</p></div></div><div class="unity-application-grid">{figs}</div></section>')
 content='<!-- UNITY APPLICATIONS START -->'+''.join(blocks)+'<!-- UNITY APPLICATIONS END -->'
 # The hero closes before the first remaining section or contact block.
 hero_end=s.index('</section>',s.index('<section class="brand-hero"'))+len('</section>')
 s=s[:hero_end]+content+s[hero_end:]
 s=s.replace('06 / Один бренд — несколько направлений','05 / Один бренд — несколько направлений').replace('07 / Цвет, шрифт и графика','06 / Цвет, шрифт и графика')
 s=s.replace('02 / Один бренд — несколько направлений','05 / Один бренд — несколько направлений').replace('03 / Цвет, шрифт и графика','06 / Цвет, шрифт и графика')
 if '/assets/unity-applications.css' not in s:s=s.replace('</head>','<link rel="stylesheet" href="/assets/unity-applications.css?v=1"></head>')
 p.write_text(s)
if __name__=='__main__':update()
