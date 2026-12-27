from pathlib import Path
import json
p=Path("index.html")
s=p.read_text()
marker='    <section class="tour-why"'
assert marker in s
section='''    <section class="tour-wrap yacht-partners" id="yacht-partners" style="padding-block:48px">
      <div class="tour-heading"><div class="tour-kicker" data-i18n="yachtKicker">חוויות באילת</div><h2 data-i18n="yachtTitle">הפלגות בים האדום</h2><p data-i18n="yachtIntro">השלימו את החופשה שלכם עם חוויה בים.</p></div>
      <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,260px),1fr));gap:20px">
        <article style="padding:24px;border:1px solid #dce6ea;border-radius:16px;background:#f5fafb"><div class="tour-kicker" data-i18n="yachtGuest">הטבה לאורחים שלנו</div><h3>Ziki Sailing</h3><p data-i18n="yachtZiki">הפלגה במפרשית בתנאים מיוחדים לאורחי BLAGO Home, בתיאום מראש.</p><a href="https://wa.me/972542109127" target="_blank" rel="noopener" data-i18n="yachtAsk">פרטים אצל נטלי</a></article>
        <article style="padding:24px;border:1px solid #dce6ea;border-radius:16px;background:#faf8f2"><div class="tour-kicker" data-i18n="yachtPremium">חוויה יוקרתית</div><h3>My Lady · Yacht Master</h3><p data-i18n="yachtLady">הפלגות פרטיות ביאכטה יוקרתית Princess V52, לאירועים מיוחדים ולחופשה בהתאמה אישית.</p><a href="https://yachtmaster.co.il/" target="_blank" rel="noopener" data-i18n="yachtMore">למידע נוסף</a></article>
      </div>
    </section>
'''
p.write_text(s.replace(marker,section+marker,1))
p=Path("tourist-i18n.js")
d={
"he":["חוויות באילת","הפלגות בים האדום","השלימו את החופשה שלכם עם חוויה בים.","הטבה לאורחים שלנו","הפלגה במפרשית בתנאים מיוחדים לאורחי BLAGO Home, בתיאום מראש.","פרטים אצל נטלי","חוויה יוקרתית","הפלגות פרטיות ביאכטה יוקרתית Princess V52, לאירועים מיוחדים ולחופשה בהתאמה אישית.","למידע נוסף"],
"en":["Experiences in Eilat","Sailing the Red Sea","Make your stay even more memorable with a day on the water.","Guest benefit","Sailing trips with special terms for BLAGO Home guests, by prior arrangement.","Ask Natalie","Premium experience","Private cruises aboard the luxury Princess V52 yacht, for special occasions and bespoke escapes.","Learn more"],
"ru":["Впечатления в Эйлате","Яхтенные прогулки по Красному морю","Дополните отдых незабываемыми впечатлениями на море.","Для наших гостей","Прогулки под парусом на специальных условиях для гостей BLAGO Home, по предварительной договорённости.","Узнать у Натали","Премиальный отдых","Индивидуальные круизы на роскошной яхте Princess V52 для особых событий и отдыха по индивидуальной программе.","Подробнее"]}
keys=["yachtKicker","yachtTitle","yachtIntro","yachtGuest","yachtZiki","yachtAsk","yachtPremium","yachtLady","yachtMore"]
s=p.read_text()
for lang, vals in d.items():
    marker="  "+lang+": {"
    assert marker in s
    s=s.replace(marker,marker+"\n    "+", ".join(k+": "+json.dumps(v,ensure_ascii=False) for k,v in zip(keys,vals))+",",1)
p.write_text(s)
