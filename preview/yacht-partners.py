from pathlib import Path
import json, html, re
from urllib.parse import quote

copy = {
 "ru": {
  "nav":"Яхтинг", "title":"Под парусом или с комфортом — Красное море ждёт", "eyebrow":"Море · Эйлат", "intro":"Меня зовут Глеб, я владелец BLAGO Home. Я люблю яхтинг и хочу поделиться этой страстью с вами. Для меня выход в море — особенное удовольствие: ветер, открытый горизонт и возможность увидеть Эйлат совсем с другой стороны. Приглашаю вас разделить этот опыт со мной.",
  "short":"Я люблю яхтинг и буду рад поделиться с вами этим увлечением. Откройте Красное море под парусом или на роскошной моторной яхте.",
  "sail":"Классическая парусная яхта", "sailbody":"Почувствуйте ветер в парусах и настоящий дух морских путешествий. Прогулки с Ziki Sailing — возможность познакомиться с классическим яхтингом и насладиться Красным морем. Для гостей BLAGO Home предусмотрены специальные условия по предварительной договорённости.",
  "motor":"Роскошная моторная яхта", "motorbody":"My Lady — премиальный формат морского отдыха на большой моторной яхте. Для тех, кто ценит пространство, комфорт и особую атмосферу на борту. Индивидуальные прогулки и особые события.",
  "cta":"Обсудить прогулку в WhatsApp","back":"На главную","note":"Напишите мне, и мы подберём подходящий вариант. Стоимость и доступность уточняются индивидуально.",
  "msg1":"Здравствуйте! Я с сайта BLAGO Home. Интересует прогулка на парусной яхте.", "msg2":"Здравствуйте! Я с сайта BLAGO Home. Интересует круиз на моторной яхте My Lady."
 },
 "en": {
  "nav":"Yachting","title":"Under sail or in luxury — discover the Red Sea","eyebrow":"Sea · Eilat","intro":"I'm Gleb, the owner of BLAGO Home. Sailing is my passion, and I'd love to share it with you. For me, going out to sea means wind, open horizons and a completely different view of Eilat. I invite you to share that experience with me.",
  "short":"Yachting is my passion, and I'd love to share it with you. Discover the Red Sea under sail or aboard a luxury motor yacht.",
  "sail":"Classic sailing yacht","sailbody":"Feel the wind in the sails and the spirit of a real sailing adventure. Discover traditional yachting and the Red Sea with Ziki Sailing. Special terms for BLAGO Home guests by prior arrangement.",
  "motor":"Luxury motor yacht","motorbody":"My Lady offers a premium experience aboard a large motor yacht, for those who appreciate space, comfort and a special atmosphere on the water. Private cruises and special occasions.",
  "cta":"Discuss your cruise on WhatsApp","back":"Back to home","note":"Message me and we'll find an experience that suits you. Prices and availability are confirmed individually.",
  "msg1":"Hello! I found you through BLAGO Home. I'm interested in a sailing yacht trip.","msg2":"Hello! I found you through BLAGO Home. I'm interested in a My Lady motor yacht cruise."
 },
 "he": {
  "nav":"יאכטות","title":"מפרשים או יוקרה — בואו לגלות את הים האדום","eyebrow":"ים · אילת","intro":"אני גלב, הבעלים של BLAGO Home. שיט הוא התשוקה שלי, ואשמח לחלוק אותה איתכם. בשבילי יציאה לים היא חוויה מיוחדת של רוח, אופק פתוח והזדמנות לראות את אילת מזווית אחרת לגמרי. אני מזמין אתכם לחלוק איתי את החוויה הזאת.",
  "short":"שיט הוא התשוקה שלי, ואשמח לחלוק אותה איתכם. גלו את הים האדום במפרשית או ביאכטה מנועית יוקרתית.",
  "sail":"יאכטת מפרשים קלאסית","sailbody":"הרגישו את הרוח במפרשים ואת רוח ההרפתקה בים. הכירו את עולם השיט הקלאסי ואת הים האדום עם Ziki Sailing. תנאים מיוחדים לאורחי BLAGO Home בתיאום מראש.",
  "motor":"יאכטה מנועית יוקרתית","motorbody":"My Lady מציעה חוויית שיט יוקרתית ביאכטה מנועית גדולה, למי שמעריך מרחב, נוחות ואווירה מיוחדת על הים. הפלגות פרטיות ואירועים מיוחדים.",
  "cta":"לתיאום הפלגה ב-WhatsApp","back":"חזרה לדף הבית","note":"כתבו לי ונמצא את החוויה המתאימה לכם. המחיר והזמינות נקבעים באופן אישי.",
  "msg1":"שלום! הגעתי דרך BLAGO Home. אשמח לקבל פרטים על הפלגה במפרשית.","msg2":"שלום! הגעתי דרך BLAGO Home. אשמח לקבל פרטים על הפלגה ביאכטה My Lady."
 }
}
# Homepage teaser only, shared translations. Prerender still runs on the original app.
p=Path("index.html"); s=p.read_text(); marker='    <section class="tour-why"'; assert marker in s
teaser='''    <section class="tour-wrap" id="yacht-partners" style="padding-block:32px">
      <div style="border:1px solid #dce6ea;border-radius:16px;padding:24px;background:#f5fafb">
        <h2 data-i18n="yachtNav">יאכטות</h2><p data-i18n="yachtShort"></p>
        <a class="tour-card-link" href="/yachting/?lang=he" data-yacht-link data-i18n="yachtNav">יאכטות</a>
      </div>
    </section>
'''
p.write_text(s.replace(marker,teaser+marker,1))
p=Path("tourist-i18n.js"); s=p.read_text()
for lang,d in copy.items():
 marker="  "+lang+": {"
 assert marker in s
 s=s.replace(marker,marker+"\n    yachtNav: "+json.dumps(d["nav"],ensure_ascii=False)+", yachtShort: "+json.dumps(d["short"],ensure_ascii=False)+",",1)
p.write_text(s)
# Dedicated page in three languages; links retain the current language.
# Use a standalone page without application dependencies or analytics.
root=Path("yachting"); root.mkdir(exist_ok=True)
icon='<svg aria-hidden="true" width="22" height="22" viewBox="0 0 24 24" fill="currentColor"><path d="M17.47 14.38c-.3-.15-1.77-.87-2.05-.97-.27-.1-.47-.15-.67.15-.2.3-.77.97-.94 1.17-.17.2-.35.22-.65.07-.3-.15-1.26-.46-2.4-1.48-.89-.79-1.49-1.77-1.66-2.07-.17-.3-.02-.46.13-.61.14-.13.3-.35.45-.52.15-.17.2-.3.3-.5.1-.2.05-.37-.02-.52-.08-.15-.67-1.62-.92-2.22-.24-.58-.49-.5-.67-.51h-.57c-.2 0-.52.07-.8.37-.27.3-1.05 1.03-1.05 2.5s1.08 2.9 1.23 3.1c.15.2 2.12 3.23 5.13 4.53.72.31 1.28.49 1.72.63.72.23 1.38.2 1.9.12.58-.09 1.77-.72 2.02-1.42.25-.7.25-1.3.17-1.42-.07-.13-.27-.2-.57-.35M12 2a10 10 0 0 0-8.65 15l-1.4 5.1 5.24-1.37A10 10 0 1 0 12 2m0 18a8 8 0 0 1-4.08-1.12l-.3-.18-3.02.79.8-2.94-.2-.31A8 8 0 1 1 12 20"/></svg>'
css="""*{box-sizing:border-box}body{margin:0;font-family:Arial,sans-serif;color:#15313e;background:#f5f9fa;line-height:1.65}header{background:#fff;border-bottom:1px solid #dce6ea}header .wrap{display:flex;align-items:center;justify-content:space-between;gap:14px;flex-wrap:wrap;padding-block:16px}.wrap{width:min(1080px,92%);margin:auto}a{color:inherit}header a{text-decoration:none;font-weight:bold}nav{display:flex;gap:12px}nav a[aria-current]{text-decoration:underline;text-underline-offset:4px}.hero{background:linear-gradient(125deg,#082d46,#126f82);color:white;padding:64px 0}.hero h1{font-size:clamp(30px,5vw,54px);line-height:1.15;margin:12px 0 20px;max-width:850px}.hero p{max-width:780px;font-size:clamp(16px,2vw,20px);margin:0}.kicker{font-size:13px;letter-spacing:.08em;text-transform:uppercase}.cards{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,320px),1fr));gap:24px;padding-block:40px}.card{background:white;border:1px solid #dce6ea;border-radius:18px;overflow:hidden;display:flex;flex-direction:column}.card.premium{background:#fffaf0}.visual{height:180px;display:grid;place-items:center;background:linear-gradient(155deg,#c4e3e9,#397c95);color:white}.premium .visual{background:linear-gradient(155deg,#e2d1a6,#354f64)}.visual svg{width:126px;height:100px}.body{padding:26px;display:flex;flex:1;flex-direction:column;align-items:flex-start}.body h2{margin:8px 0;font-size:27px;line-height:1.2}.body p{flex:1}.wa{display:inline-flex;gap:9px;align-items:center;background:#147d47;color:white;text-decoration:none;padding:12px 18px;border-radius:10px;font-weight:bold}.note{padding:0 0 44px;text-align:center}footer{border-top:1px solid #dce6ea;padding:18px 0;background:white}"""
sail='<svg viewBox="0 0 160 110" fill="none" stroke="currentColor" stroke-width="3"><path d="M79 9v80M75 13L26 77h49zM84 21l45 56H84z" fill="currentColor" fill-opacity=".24"/><path d="M15 89h130l-18 15H36z" fill="currentColor" fill-opacity=".45"/></svg>'
motor='<svg viewBox="0 0 160 110" fill="none" stroke="currentColor" stroke-width="3"><path d="M18 79h126l-22 24H39zM44 77l13-24h62l18 24M67 53l14-18h26l12 18M33 79l8-13h22" fill="currentColor" fill-opacity=".3"/><path d="M63 61h49M78 42h26"/></svg>'
for lang,d in copy.items():
 e=html.escape
 nav=' '.join('<a href="/yachting/'+k+'/"'+(' aria-current="page"' if k==lang else '')+'>'+v+'</a>' for k,v in [('he','עברית'),('en','EN'),('ru','RU')])
 def card(kind,name,title,body,msg,visual):
  href='https://wa.me/972535466744?text='+quote(msg)
  return f'<article class="card {kind}"><div class="visual" aria-hidden="true">{visual}</div><div class="body"><div class="kicker">{e(name)}</div><h2>{e(title)}</h2><p>{e(body)}</p><a class="wa" data-yacht-partner="{kind}" href="{href}" target="_blank" rel="noopener">{icon}{e(d["cta"])}</a></div></article>'
 page=f'''<!doctype html><html lang="{lang}" dir="{'rtl' if lang=='he' else 'ltr'}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><meta name="robots" content="noindex,nofollow"><title>{e(d['nav'])} | BLAGO Home</title><style>{css}</style></head><body><header><div class="wrap"><a href="/?lang={lang}">BLAGO home</a><nav aria-label="Language">{nav}</nav><a href="/?lang={lang}">{e(d['back'])}</a></div></header><main><section class="hero"><div class="wrap"><div class="kicker">{e(d['eyebrow'])}</div><h1>{e(d['title'])}</h1><p>{e(d['intro'])}</p></div></section><div class="wrap cards">{card('ziki','Ziki Sailing',d['sail'],d['sailbody'],d['msg1'],sail)}{card('premium','My Lady · Yacht Master',d['motor'],d['motorbody'],d['msg2'],motor)}</div><p class="wrap note">{e(d['note'])}</p></main><footer><div class="wrap">BLAGO home · Eilat</div></footer></body></html>'''
 folder=root/lang;folder.mkdir(exist_ok=True);(folder/"index.html").write_text(page)
(root/"index.html").write_text('''<!doctype html><html lang="he"><head><meta charset="utf-8"><meta name="robots" content="noindex,nofollow"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Yachting | BLAGO Home</title></head><body><script>const l=new URLSearchParams(location.search).get('lang');location.replace((['he','en','ru'].includes(l)?l:'he')+'/');</script><a href="he/">עברית</a> · <a href="en/">EN</a> · <a href="ru/">RU</a></body></html>''')
