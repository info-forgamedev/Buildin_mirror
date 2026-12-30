# -*- coding: utf-8 -*-
"""Генератор зеркала РВИ: Buildin -> статический сайт (HTML + md)."""
import os, re, html

SITE = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

SOURCE_ORG = "https://buildin.ai/forgamedev/share/ecdecde8-f436-4664-9f56-57587869c5de"
SOURCE_FAQ = "https://buildin.ai/forgamedev/share/2aa46952-2c2d-4b1e-a7b6-aa2afa72d3b3"

def esc(s): return html.escape(s, quote=False)

CSS = """
:root{--bg:#1d1d1d;--bg2:#262626;--card:#323639;--tx:#f2f2f2;--mut:#a8a8a8;--acc:#beee00;--acc2:#aad500;--line:#3d4144}
*{margin:0;padding:0;box-sizing:border-box}
html{scroll-behavior:smooth}
body{background:var(--bg);color:var(--tx);font:16px/1.65 "Source Sans Pro","PT Sans",-apple-system,"Segoe UI",Roboto,Arial,sans-serif}
a{color:var(--acc);text-decoration:none}a:hover{text-decoration:underline}
.wrap{max-width:860px;margin:0 auto;padding:0 20px}
header.site{position:sticky;top:0;background:rgba(29,29,29,.94);backdrop-filter:blur(6px);border-bottom:1px solid var(--line);z-index:10}
header.site .wrap{display:flex;align-items:center;justify-content:space-between;height:56px;gap:12px}
.logo{font-weight:700;font-size:17px;letter-spacing:.5px;color:var(--tx);white-space:nowrap}
.logo span{color:var(--acc)}
nav.top{display:flex;gap:18px;font-size:14.5px;overflow-x:auto;scrollbar-width:none}
nav.top::-webkit-scrollbar{display:none}
nav.top a{color:var(--mut);white-space:nowrap}nav.top a:hover,nav.top a.on{color:var(--tx)}
.btn{display:inline-block;background:var(--acc);color:#1d1d1d;font-weight:700;padding:9px 18px;border-radius:8px;font-size:15px}
.btn:hover{text-decoration:none;filter:brightness(1.08)}
main{padding:40px 0 20px}
h1{font-size:clamp(28px,5vw,40px);line-height:1.15;margin:10px 0 6px}
.kick{color:var(--acc);font-weight:700;font-size:13px;letter-spacing:2px;text-transform:uppercase}
.lead{font-size:18.5px;color:#d6d6d6;margin-top:14px}
h2{font-size:clamp(22px,3.5vw,28px);margin:52px 0 14px;padding-top:8px;scroll-margin-top:76px}
main{scroll-margin-top:76px}
h3{font-size:19px;margin:22px 0 8px;color:var(--acc2)}
p{margin:0 0 13px;color:#d9d9d9}
p b,li b{color:var(--tx)}
ul.clean{list-style:none}ul.clean li{margin:0 0 11px;padding-left:18px;position:relative;color:#d9d9d9}
ul.clean li::before{content:"—";position:absolute;left:0;color:var(--acc)}
.cards{display:grid;grid-template-columns:repeat(auto-fill,minmax(240px,1fr));gap:12px;margin-top:18px}
.card{background:var(--card);border-radius:10px;overflow:hidden;display:flex;align-items:flex-start;gap:12px;padding:12px}
.card img{width:64px;height:64px;object-fit:cover;object-position:50% 18%;border-radius:50%;flex-shrink:0}
.card .pad{padding:0;min-width:0}
.card .nm{font-weight:700;font-size:14.5px;margin-bottom:2px}
.card .rl{font-size:12.5px;color:var(--mut);line-height:1.45}
.card .qt{font-style:italic;font-size:12.5px;color:#cfcfcf;margin-top:8px;line-height:1.5}
.card.quote{padding:16px}
.card.quote .rl{font-size:14px;color:#cfcfcf}
.mini{display:grid;grid-template-columns:repeat(auto-fill,minmax(150px,1fr));gap:14px;margin-top:16px}
.mini .m{background:var(--card);border-radius:10px;padding:12px;text-align:center;font-size:13px;color:#cfcfcf}
.mini .m img{max-width:120px;max-height:64px;object-fit:contain;margin:0 auto 8px;display:block;filter:brightness(1.05)}
.mats{display:grid;grid-template-columns:repeat(auto-fill,minmax(170px,1fr));gap:12px;margin-top:16px}
.mat{background:var(--card);border-radius:10px;overflow:hidden;display:flex;flex-direction:column;text-decoration:none;transition:filter .15s}
.mat:hover{filter:brightness(1.15)}
.mat img{width:100%;height:96px;object-fit:cover;display:block}
.mat .em{width:100%;height:96px;display:flex;align-items:center;justify-content:center;font-size:38px;background:var(--bg2)}
.mat span{padding:10px 12px 12px;font-size:13px;line-height:1.4;color:var(--tx);font-weight:600}
.kpi{display:grid;grid-template-columns:repeat(auto-fit,minmax(150px,1fr));gap:12px;margin:20px 0}
.kpi .k{background:var(--bg2);border:1px solid var(--line);border-radius:12px;padding:16px}
.kpi .n{font-size:30px;font-weight:800;color:var(--acc);line-height:1.1}
.kpi .l{font-size:13px;color:var(--mut);margin-top:4px}
.chart{margin:20px 0;border-radius:12px;overflow:hidden;border:1px solid var(--line)}
.chart img{width:100%;display:block}
.callout{background:linear-gradient(90deg,rgba(190,238,0,.12),rgba(190,238,0,.04));border:1px solid rgba(190,238,0,.35);border-radius:12px;padding:16px 18px;margin:22px 0}
.prj{border-left:3px solid var(--acc);padding:10px 0 10px 16px;margin:0 0 18px}
.prj .t{font-weight:700;font-size:17px;margin-bottom:4px}
details{background:var(--bg2);border:1px solid var(--line);border-radius:10px;margin:0 0 12px}
summary{cursor:pointer;padding:14px 16px;font-weight:700;font-size:16.5px}
details>div{padding:0 16px 14px;color:#d9d9d9}
footer.site{border-top:1px solid var(--line);margin-top:56px;padding:26px 0 34px;font-size:13.5px;color:var(--mut)}
footer.site .mir{background:var(--bg2);border:1px solid var(--line);border-radius:10px;padding:12px 15px;margin-bottom:14px}
footer.site a{color:var(--acc)}
.top-link{position:fixed;right:16px;bottom:16px;width:42px;height:42px;border-radius:50%;background:var(--card);color:var(--acc);display:flex;align-items:center;justify-content:center;font-size:20px;border:1px solid var(--line);opacity:.85}
main{padding-bottom:90px}
@media(max-width:640px){nav.top{display:none}body{font-size:15.5px}.kpi{grid-template-columns:1fr 1fr}.top-link{opacity:.7}}
"""

def head(title, desc, canon, extra=""):
    return f"""<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<meta name="robots" content="noindex,nofollow">
<link rel="stylesheet" href="{'..%2F' if '/faq' in canon else ''}style.css">{extra}"""

NAV = """<header class="site"><div class="wrap">
<div class="logo">РВИ</div>
<nav class="top">
<a href="/">Организация</a><a href="/faq/">FAQ</a><a href="https://forgamedev.ru">Сайт РВИ</a><a href="https://t.me/forgamedevru">Telegram</a>
</nav>
<a class="btn" href="https://bot.forgamedev.ru">Вступить в РВИ</a>
</div></header>"""

FOOTER = """<footer class="site"><div class="wrap">
<div class="mir"><b>Это зеркало.</b> Рабочая страница-источник: <a href="{src}">{src_label}</a>. При расхождении текстов источник приоритетен. Синхронизация: {sync}.</div>
<div><a href="https://forgamedev.ru">forgamedev.ru</a> · <a href="https://t.me/forgamedevru">t.me/forgamedevru</a> · Организация развития видеоигровой индустрии (РВИ)</div>
</div></footer>
<a class="top-link" href="#top" aria-label="Наверх">↑</a>"""

def page(path, title, desc, body, src, src_label, sync, canon=""):
    doc = f"""<!doctype html>
<html lang="ru">
<head>
{head(title, desc, canon)}
</head>
<body id="top">
{NAV}
<main class="wrap">{body}</main>
{FOOTER.format(src=src, src_label=src_label, sync=sync)}
</body>
</html>"""
    full = os.path.join(SITE, path or "index.html")
    os.makedirs(os.path.dirname(full), exist_ok=True)
    open(full, "w").write(doc)
    # markdown-версия рядом (для llm-агентов) — позже; сейчас HTML
    print("wrote", path)

# ---------------- INDEX ----------------
founders = [
 ("machtiev","Гаджи Махтиев","основатель проекта «Канобу»","«Мы решили объединяться не по принципу компаний, а по принципу людей, которые могут (и должны), двигаясь по компаниям, приобретать и делиться своими навыками и знаниями с коллегами по индустрии. Сейчас нужны люди, которые понимают проблемы других людей»"),
 ("ovchinnikov","Василий Овчинников","генеральный директор РВИ и холдинга ИФСИ, владелец «Игромании» и «Канобу», автор книги «Невиноватая игра?»","«В индустрии неоднократно делались попытки создания индустриального объединения. Получилось именно как объединение профессионалов и людей, а не компаний… Сейчас основной задачей мы видим прежде всего сохранение отрасли с её восстановлением и развитием»"),
 ("nevsky","Сергей Невский","генеральный директор Mensa VR","«Небольшим студиям среднего размера сейчас приходится тяжелее всего, и мы считаем, что только объединяясь и помогая друг другу, мы сможем пройти этот период. Для этого мы и создали РВИ»"),
 ("gusev","Павел Гусев","управляющий партнёр холдинга Metacorp (Goose Gaming, Streamers Alliance, Outplay, MVP, BFT), евангелист стрим-культуры",""),
 ("akulov","Михаил Акулов","генеральный директор Hobby World","«Общими слаженными усилиями мы сможем не только повлиять на образ индустрии в обществе, но и сделать её привлекательной для инвесторов и господдержки»"),
 ("utochkin","Вячеслав Уточкин","сооснователь и генеральный продюсер Geeky House, главный методолог конкурса «Начни игру»","«Игровая индустрия — это не только перспективный бизнес, но и новый вид искусства… Надо объединяться и, помогая друг другу, создавать хорошие игры, соединяя усилия бизнеса, инди-разработчиков, государства и образования»"),
 ("lukin","Дмитрий Лукин","основатель F5center.com и Langame.ru","«Надеюсь, РВИ сможет подружить индустрию геймдева с компьютерными клубами — они обладают огромным потенциалом по вовлечению игроков в новые проекты»"),
 ("starodubov","Виталий Стародубов","сооснователь сервиса облачного гейминга Loudplay",""),
 ("tebuev","Александр Тебуев","генеральный директор АО «Бука»",""),
 ("nikolaev","Максим Николаев","основатель сообщества «Игроточка»",""),
]
board = [
 ("filatov","Дмитрий Филатов","фаундер и CEO Narwhal Accelerator, экс-директор Funding в Xsolla, экс-продюсер Owlcat Games и MGVC, автор ТГ-канала DogDog"),
 ("dybovsky","Николай Дыбовский","основатель студии Ice-Pick Lodge"),
 ("kudishov","Олег Кудишов","CEO ESDigital Games Ltd / COO Buka Entertainment"),
 ("lukyanov","Роман Лукьянов","управляющий партнёр Semenov&Pevzner"),
 (None,"Дмитрий Фокин","генеральный директор CarX Technologies"),
 ("nuhu","Хишам Нуху","международный эксперт по видеоиграм"),
 ("kamenyev","Данила Каменев","Head of Publishing Indie Go, со-основатель Fatpony, создатель «Стимиздата»"),
 (None,"Ян Янкелойць","директор по развитию бизнеса Overmobile"),
 ("kompanets","Александр Компанец","геймдизайнер и продюсер (ATOM TEAM, Owlcat Games)"),
]
materials = [
 ("rgdbook", None, "RGDBook (Russian GameDev Book) или «Красная книга разработчика»", "https://buildin.ai/forgamedev/share/3794d5d7-049c-4366-a659-e2c63ca25646"),
 ("pdk", "🗺️", "Пятилетняя дорожная карта развития видеоигровой индустрии (ПДК РВИ)", "https://buildin.ai/forgamedev/share/08d4f8fb-1e74-4865-8712-ce43647eae2f"),
 ("strategy", "🚩", "Стратегия развития видеоигровой индустрии в России", "https://buildin.ai/forgamedev/share/3787979c-d468-4ec1-b7fc-8c504e4fa8a4"),
 ("research", "📊", "Исследования", "https://buildin.ai/forgamedev/share/c8b67938-9d8b-46df-8e62-ce2d23ff9deb"),
 ("marketmap", None, "Карта рынка видеоигровой индустрии России", "https://buildin.ai/forgamedev/share/483ba425-4b7e-463d-9d8b-c4ae4321386b"),
 ("greenpages", "📗", "Зелёные страницы", "https://buildin.ai/forgamedev/share/9b8ec5c5-3d6f-4f9e-a1ee-21eea145533b"),
 ("projects", None, "Проекты и инициативы", "https://buildin.ai/forgamedev/share/f062cb12-4ecf-4025-9c59-fcc6ea97e9be"),
 ("investors", None, "Инвесторы и гранты на видеоигровую разработку (GameDev) + льготы в РФ", "https://buildin.ai/forgamedev/share/ebc7d873-76a7-4e12-8fa6-317691cddfbe"),
 ("epik", "🧩", "ЭПИК-strategy РВИ", "https://buildin.ai/forgamedev/share/92f15feb-e404-4960-84f6-cc7bec61323d"),
 ("calendar", "📅", "Календарь игровых событий в России и мире", "https://buildin.ai/forgamedev/share/e25ce7fd-70af-41f7-99fd-1c84d98a8a82"),
]
def materials_cards():
    out=[]
    for slug, emoji, title, url in materials:
        visual = (f'<img src="assets/img/{slug}.jpg" alt="{esc(title)}" loading="lazy">' if slug and not emoji else f'<div class="em">{emoji}</div>')
        out.append(f'<a class="mat" href="{url}">{visual}<span>{esc(title)}</span></a>')
    return "\n".join(out)
friends = [ ("indiego","Indie GO","Сообщество независимых разработчиков игр: обмен опытом, помощь в поиске спонсоров и паблишеров."),
 ("port","PORT","Флагманский проект фонда «Креспектива»: связывает разработчиков, инвесторов, образование и студентов (Калининград)."),
 ("igrotick","Игроточка","Чат для представителей индустрии видеоигр, работающих или ведущих бизнес в России."),
 ("soyuzlit","Союз литераторов России","Общероссийская общественная организация профессиональных литераторов."),
 ("indicator","Индикатор","Помощь начинающим разработчикам игр, содействие развитию игровой индустрии в России."),
 ("indimaker","Индимейкер","Онлайн-нетворкинг-пространство для российских инди-разработчиков."),
 ("gen","GameDev Events Network","Организаторы GameDev CityFest — конференции для разработчиков игр (Новосибирск)."),
]

principles = [
 ("Поддержка профессионального сообщества","Содействовать продвижению РВИ и её инициатив, поддерживать коллег и придерживаться конструктивной и уважительной критики."),
 ("Личная вовлечённость","Участвовать в отраслевых мероприятиях, экспертной работе и реализации совместных проектов, в том числе на добровольной основе (pro bono)."),
 ("Совместные инициативы","Предлагать общественно значимые идеи, делиться экспертизой и участвовать в реализации проектов, полезных для всей индустрии."),
 ("Профессиональная этика","Соблюдать принципы взаимного уважения, не допускать травли, дискриминации и публичной дискредитации коллег."),
 ("Открытость и обмен информацией","Делиться значимой для индустрии информацией с соблюдением требований конфиденциальности."),
 ("Представление общих интересов","Поддерживать РВИ как площадку для консолидации и представления согласованной позиции отрасли во взаимодействии с государством, бизнесом и обществом."),
 ("Уверенность в будущем индустрии","Сохранять конструктивный и созидательный подход даже в сложных условиях, поддерживать устойчивость отрасли."),
]
opportunities = [
 ("Доступ к отраслевой информации и событиям","Узнавать о значимых новостях, инициативах и мероприятиях в числе первых, получать приглашения к участию в государственных, общественных и деловых проектах."),
 ("Влияние на развитие индустрии","Участие в подготовке стратегических документов, отраслевых инициатив и предложений по совершенствованию законодательства."),
 ("Поддержка профессионального сообщества","Экспертная и организационная поддержка РВИ и её участников для реализации собственных проектов и бизнес-инициатив."),
 ("Развитие экспертного статуса","Возможность выступать отраслевым экспертом, участвовать в дискуссиях, исследованиях и консультациях."),
 ("Информационная поддержка и продвижение","Освещение видеоигр, студий, продуктов и инициатив через ресурсы РВИ и партнёрские каналы."),
 ("Помощь в решении отраслевых проблем","Привлечение РВИ и сообщества к поиску решений, включая взаимодействие с государственными органами."),
 ("Сильное профессиональное окружение","Общение с единомышленниками, обмен опытом, новые партнёрства и совместная работа над будущим индустрии."),
]
projects = [
 ("Зал Славы видеоигровой индустрии России","https://legends.forgamedev.ru/","Проект о лучших из лучших в российском геймдеве со времён его зарождения. В Зал Славы ежегодно включаются те, чьи заслуги признаны сообществом через открытое голосование."),
 ('RGDBook — «Красная книга разработчика»',"https://rgdbook.forgamedev.ru/","Сборник всех ключевых законов и правил, регулирующих видеоигровую индустрию, а также информации о рынке, трендах и мерах поддержки — в одном месте, изложенный юристами и экспертами просто и понятно."),
 ("«Зелёные страницы»","https://greenbook.forgamedev.ru/","Бесплатный практический гайд по нарративному дизайну, направление «Красной книги». Главный редактор — Ася Чащинская, нарративный директор Black Caviar Games. 23 автора, 46 статей на момент запуска."),
 ("«Гейминг в России 2026»","https://gaminginrussia.forgamedev.ru/","Масштабное социологическое исследование рынка, выпущенное РВИ совместно с ИФСИ и НАФИ: в видеоигры в России играют 106–110 млн человек старше 7 лет (до 81% населения), объём рынка оценивается примерно в $2,3 млрд."),
 ("Стратегия развития видеоигровой индустрии России","https://buildin.ai/forgamedev/share/3787979c-d468-4ec1-b7fc-8c504e4fa8a4","Подготовлена РВИ с участниками рынка и экспертами, представлена на ПМЭФ. Определяет семь ключевых направлений развития отрасли и набор мер до 2035 года."),
 ("Пятилетняя дорожная карта (ПДК РВИ)","https://buildin.ai/forgamedev/share/08d4f8fb-1e74-4865-8712-ce43647eae2f","Приглашение ко всем, кто готов инвестировать усилия в развитие индустрии: дополняйте карту своими инициативами или поддерживайте задачи, представленные в ДК."),
 ("Исследования","https://buildin.ai/forgamedev/share/c8b67938-9d8b-46df-8e62-ce2d23ff9deb","Сбор актуальных общеиндустриальных исследований с отметками: что важно, что противоречиво, на что обратить внимание. Комментарии открыты для всех."),
]

def fcards(items, quote_card=False):
    out=[]
    for it in items:
        img, nm, rl, q = (it+("",))[:4] if len(it)==3 else it
        pic = f'<img src="assets/img/{img}.jpg" alt="{esc(nm)}" loading="lazy" width="128" height="128">' if img else '<div style="width:64px;height:64px;border-radius:50%;background:var(--bg2);display:flex;align-items:center;justify-content:center;color:#5a5f62;font-size:15px;font-weight:800;flex-shrink:0">РВИ</div>'
        qhtml = f'<p class="qt">{esc(q)}</p>' if q else ""
        out.append(f'<div class="card">{pic}<div class="pad"><div class="nm">{esc(nm)}</div><div class="rl">{esc(rl)}</div>{qhtml}</div></div>')
    return "\n".join(out)

body = f"""
<div class="callout"><b>Публичная информация.</b> Это дополнительные подробности в продолжение информации, опубликованной на <a href="https://forgamedev.ru">forgamedev.ru</a> и других ресурсах: ответы на вопросы (<a href="/faq/">FAQ по вопросам участия в РВИ</a>) и другое.</div>
<p class="kick">Организация развития видеоигровой индустрии</p>
<h1>Организация РВИ</h1>
<p class="lead">Первая в России профильная ассоциация видеоигровых разработчиков: более 400 представителей рынка — разработчики, издатели, инвесторы, образовательные и технологические компании, отраслевые эксперты.</p>

<p>Организация развития видеоигровой индустрии (РВИ) — первая в России профильная ассоциация, объединяющая более 400 представителей видеоигрового рынка, включая разработчиков, издателей, инвесторов, образовательные организации, технологические и сервисные компании, а также отраслевых экспертов. Основная задача РВИ — создание благоприятных условий для устойчивого развития российской видеоигровой индустрии, консолидация профессионального сообщества и представление интересов отрасли в диалоге с государством. Организация занимается вопросами совершенствования законодательства, развития механизмов саморегулирования, привлечения инвестиций, поддержки отечественных разработчиков, расширения экспортных возможностей и формирования позитивного восприятия видеоигр в обществе.</p>

<p>РВИ выступает инициатором и участником системных отраслевых проектов. В 2026 году организация представила <a href="https://buildin.ai/forgamedev/share/3787979c-d468-4ec1-b7fc-8c504e4fa8a4">Стратегию развития видеоигровой индустрии России до 2035 года</a>, подготовила <a href="https://buildin.ai/forgamedev/share/14e3b4e2-6761-4355-96d0-e084cc810d32">проект отраслевого меморандума</a> с предложениями по саморегулированию и развитию рынка, а также совместно с партнёрами провела масштабное исследование <a href="https://buildin.ai/forgamedev/share/c8b67938-9d8b-46df-8e62-ce2d23ff9deb">«Гейминг в России 2026»</a>. Среди ключевых инициатив РВИ — «Зал Славы видеоигровой индустрии России», «Красная книга разработчика», образовательный проект «Зелёные страницы», международные бизнес-миссии и программы поддержки независимых студий.</p>

<div class="callout">Присоединяйтесь к РВИ — <b>ТГ-бот <a href="https://bot.forgamedev.ru">@forgamedev_bot</a></b>. После подтверждения заявки администратором вы получите приглашение в закрытые каналы с актуальными новостями и коммьюнити РВИ.</div>

<h2>Принципы участия в РВИ</h2>
<p>Что потребуется от участника, помимо разделения ценностей и желания развивать видеоигровую индустрию в России:</p>
<ul class="clean">{''.join(f'<li><b>{esc(t)}.</b> {esc(d)}</li>' for t,d in principles)}</ul>

<h2>Возможности и преимущества участия в РВИ</h2>
<ul class="clean">{''.join(f'<li><b>{esc(t)}.</b> {esc(d)}</li>' for t,d in opportunities)}</ul>
<p>Полная версия: <a href="https://buildin.ai/forgamedev/share/ecdecde8-f436-4664-9f56-57587869c5de">Правила адмиссии в РВИ</a> (PDF на странице-источнике).</p>

<h2>Сообщество РВИ</h2>
<div class="kpi">
<div class="k"><div class="n">400+</div><div class="l">участников, включая 89 отраслевых экспертов и 12 основателей</div></div>
<div class="k"><div class="n">71</div><div class="l">город: 53 российских и 18 зарубежных</div></div>
<div class="k"><div class="n">80%</div><div class="l">участников состоят в сообществе более двух лет</div></div>
<div class="k"><div class="n">56</div><div class="l">новых представителей индустрии за последний год</div></div>
</div>
<div class="chart"><img src="assets/img/geo-chart.jpg" alt="География участников РВИ: Москва и Московская область — 41%, Санкт-Петербург — 13%, другие регионы России — 36%, зарубежные города" loading="lazy"></div>
<h3>Интересы и запросы участников</h3>
<p>Основные вопросы, которые волнуют участников РВИ: привлечение инвестиций (29%), подготовка кадров (23%), государственное регулирование (21%), выход на международные рынки (19%) и продвижение игровых проектов (12%).</p>
<p>Главная ценность участия в РВИ — профессиональные связи и новые возможности для развития: общение с коллегами, обмен опытом, поиск партнёров и инвесторов, обучение и поддержка собственных проектов.</p>
<p style="color:var(--mut);font-size:13px">Данные на 29 сентября 2026 года. Источник: анализ базы участников РВИ.</p>

<h2>Проекты и инициативы</h2>
{''.join(f'<div class="prj"><div class="t"><a href="{esc(u)}">{esc(t)}</a></div><p style="margin:0">{esc(d)}</p></div>' for t,u,d in projects)}

<h2>Учредители организации</h2>
<p>Люди, которые готовы от лица объединения быть его публичными представителями, вкладывать время, нервы и средства не только в свой бизнес, но и в общеиндустриальные дела.</p>
<div class="cards">{fcards(founders)}</div>

<h2>Наблюдательный совет РВИ</h2>
<p>Независимая экспертная площадка для анализа и поддержки развития видеоигровой индустрии: мониторинг состояния отрасли, выявление трендов и рисков, подготовка экспертных рекомендаций, участие в формировании стратегии и отраслевых стандартов.</p>
<div class="cards">{fcards(board)}</div>

<h2>Дружественные объединения</h2>
<div class="mini">{''.join(f'<div class="m"><img src="assets/img/{i}.jpg" alt="{esc(t)}" loading="lazy"><b>{esc(t)}</b><br>{esc(d)}</div>' for i,t,d in friends)}</div>

<div class="callout">Есть вопросы об участии? Смотрите <a href="/faq/">FAQ по вопросам участия в РВИ</a> или пишите в <a href="https://bot.forgamedev.ru">ТГ-бот @forgamedev_bot</a>.</div>

<h2>Материалы РВИ</h2>
<p><b><a href="https://buildin.ai/forgamedev/share/fb2d8479-9c8c-4d28-8f11-b83a4c450027">Отчёты о проделанной работе</a>.</b> Открытость и прозрачность — одни из ключевых принципов работы РВИ. По мере развития организации растут масштаб её проектов, число партнёров и направлений деятельности. Поэтому для нас важно регулярно рассказывать о проделанной работе, достигнутых результатах и задачах, которые ещё предстоит решить.</p>
<p>Обложки страниц-источников: <a href="https://buildin.ai/forgamedev/share/fb2d8479-9c8c-4d28-8f11-b83a4c450027">Отчёты о проделанной работе</a>.</p>
<div class="mats">{materials_cards()}</div>
"""

page("", "Организация РВИ",
     "РВИ — первая в России ассоциация видеоигровых разработчиков: 400+ участников, Стратегия развития индустрии до 2035 года, исследование «Гейминг в России 2026», Красная книга разработчика.",
     body, SOURCE_ORG, "Организация РВИ", "черновик-тест")

# ---------------- FAQ ----------------
faq = [
 ("Может ли юридическое лицо стать учредителем организации или членом объединения?",
  "Пока нет. Сейчас многие работают не в одной студии и не всегда в российских компаниях, меняют студии с иностранной на российскую, бывают работниками одной компании и фаундерами другой. Юридическое лицо — форма, необходимая, чтобы принимать деньги и платить налоги, получать отсрочку от армии. Многие студии имеют разные юрлица для оптимизации налогов или проектного финансирования с долями фаундеров и инвесторов."),
 ("Что даёт членство в организации?",
  "После прохождения адмиссии вам направят ссылки в закрытый канал (только для членов организации) и закрытый чат, где транслируется всё, что делает РВИ. Но членство не только даёт, но и обязывает. Если мы будем проводить мероприятия и делать скидки для участников, они будут работать персонально для участников. Организации, в которых работают члены объединения, мы будем рады видеть в качестве партнёров и спонсоров."),
 ("В чём отличие простых членов от учредителей (участников) организации?",
  "Учредители — такие же члены организации, но это люди, которые скидываются дополнительно и добровольно на деятельность и проекты организации, в случае необходимости. Учредители выбирают директора, следят за расходованием денег, формируют другие органы организации. Отражаются в ежегодных отчётах в Минюсте (члены скрыты от публичности). Принимают новых людей в состав учредителей."),
 ("Сколько будет стоить участие члену и учредителю?",
  "Идея пока такая: учредители ежегодно вносят по 120 тыс. рублей (плюс по необходимости), с членов планируется от 1 до 12 тыс. в год — пока взносы не принимаются. Те из членов, кто участвуют в экспертизе проектов и отвечают на запросы организации 2–3 раза в месяц, будут получать продление членства или 50% скидку на взнос на следующий период. Считаем важным, что взносы какие-то были и что экспертная контрибуция в организацию должна так или иначе вознаграждаться."),
]
faq_body = f"""
<p class="kick">Организация РВИ</p>
<h1>FAQ по вопросам участия в РВИ</h1>
<p class="lead">Ответы на частые вопросы о членстве, учредителях и взносах.</p>
<div style="margin-top:26px">
{''.join(f'<details><summary>{esc(q)}</summary><div>{esc(a)}</div></details>' for q,a in faq)}
</div>
<div class="callout">Остались вопросы — пишите в <a href="https://bot.forgamedev.ru">ТГ-бот @forgamedev_bot</a>.</div>
"""
page("faq/index.html", "FAQ по вопросам участия в РВИ",
     "Ответы на частые вопросы о членстве в РВИ: юрлица, членство, учредители, взносы.",
     faq_body, SOURCE_FAQ, "FAQ", "черновик-тест")

# ---------------- Служебные файлы ----------------
open(os.path.join(SITE, "robots.txt"), "w").write(
"""# Черновое зеркало РВИ — закрыто от индексации до публикации
User-agent: *
Disallow: /
""")
open(os.path.join(SITE, ".nojekyll"), "w").write("")
open(os.path.join(SITE, "style.css"), "w").write(CSS)
print("service files done")
