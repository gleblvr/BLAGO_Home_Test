from pathlib import Path
import json
p=Path("index.html")
s=p.read_text()
marker='    <section class="tour-why"'
assert marker in s
section='''    <section class="tour-wrap yacht-partners" id="yacht-partners" style="padding-block:48px">
      <div class="tour-heading"><div class="tour-kicker" data-i18n="yachtKicker">חוויות באילת</div><h2 data-i18n="yachtTitle">הפלגות בים האדום</h2><p data-i18n="yachtIntro">השלימו את החופשה שלכם עם חוויה בים.</p></div>
      <div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,260px),1fr));gap:20px">
        <article style="padding:24px;border:1px solid #dce6ea;border-radius:16px;background:#f5fafb"><div class="tour-kicker" data-i18n="yachtGuest">הטבה לאורחים שלנו</div><h3>Ziki Sailing</h3><p data-i18n="yachtZiki">הפלגה במפרשית בתנאים מיוחדים לאורחי BLAGO Home, בתיאום מראש.</p><a class="whatsapp-link yacht-wa" href="https://wa.me/972535466744?text=%D7%A9%D7%9C%D7%95%D7%9D!%20%D7%94%D7%92%D7%A2%D7%AA%D7%99%20%D7%93%D7%A8%D7%9A%20BLAGO%20Home.%20%D7%90%D7%A9%D7%9E%D7%97%20%D7%9C%D7%A7%D7%91%D7%9C%20%D7%A4%D7%A8%D7%98%D7%99%D7%9D%20%D7%A2%D7%9C%20%D7%94%D7%A4%D7%9C%D7%92%D7%94%20%D7%A2%D7%9D%20Ziki%20Sailing." data-yacht-partner="ziki" target="_blank" rel="noopener" style="display:inline-flex;align-items:center;gap:8px;background:#147d47;color:white;padding:12px 18px;border-radius:10px;text-decoration:none"><svg aria-hidden="true" width="20" height="20" viewBox="0 0 24 24" fill="currentColor"><path d="M17.47 14.38c-.3-.15-1.77-.87-2.05-.97-.27-.1-.47-.15-.67.15-.2.3-.77.97-.94 1.17-.17.2-.35.22-.65.07-.3-.15-1.26-.46-2.4-1.48-.89-.79-1.49-1.77-1.66-2.07-.17-.3-.02-.46.13-.61.14-.13.3-.35.45-.52.15-.17.2-.3.3-.5.1-.2.05-.37-.02-.52-.08-.15-.67-1.62-.92-2.22-.24-.58-.49-.5-.67-.51h-.57c-.2 0-.52.07-.8.37-.27.3-1.05 1.03-1.05 2.5s1.08 2.9 1.23 3.1c.15.2 2.12 3.23 5.13 4.53.72.31 1.28.49 1.72.63.72.23 1.38.2 1.9.12.58-.09 1.77-.72 2.02-1.42.25-.7.25-1.3.17-1.42-.07-.13-.27-.2-.57-.35M12 2a10 10 0 0 0-8.65 15l-1.4 5.1 5.24-1.37A10 10 0 1 0 12 2m0 18a8 8 0 0 1-4.08-1.12l-.3-.18-3.02.79.8-2.94-.2-.31A8 8 0 1 1 12 20"/></svg><span data-i18n="yachtWhatsApp">WhatsApp</span></a></article>
        <article style="padding:24px;border:1px solid #dce6ea;border-radius:16px;background:#faf8f2"><div class="tour-kicker" data-i18n="yachtPremium">חוויה יוקרתית</div><h3>My Lady · Yacht Master</h3><p data-i18n="yachtLady">הפלגות פרטיות ביאכטה יוקרתית Princess V52, לאירועים מיוחדים ולחופשה בהתאמה אישית.</p><a class="whatsapp-link yacht-wa" href="https://wa.me/972535466744?text=%D7%A9%D7%9C%D7%95%D7%9D!%20%D7%94%D7%92%D7%A2%D7%AA%D7%99%20%D7%93%D7%A8%D7%9A%20BLAGO%20Home.%20%D7%90%D7%A9%D7%9E%D7%97%20%D7%9C%D7%A7%D7%91%D7%9C%20%D7%A4%D7%A8%D7%98%D7%99%D7%9D%20%D7%A2%D7%9C%20%D7%94%D7%A4%D7%9C%D7%92%D7%94%20%D7%91-My%20Lady." data-yacht-partner="my-lady" target="_blank" rel="noopener" style="display:inline-flex;align-items:center;gap:8px;background:#147d47;color:white;padding:12px 18px;border-radius:10px;text-decoration:none"><svg aria-hidden="true" width="20" height="20" viewBox="0 0 24 24" fill="currentColor"><path d="M17.47 14.38c-.3-.15-1.77-.87-2.05-.97-.27-.1-.47-.15-.67.15-.2.3-.77.97-.94 1.17-.17.2-.35.22-.65.07-.3-.15-1.26-.46-2.4-1.48-.89-.79-1.49-1.77-1.66-2.07-.17-.3-.02-.46.13-.61.14-.13.3-.35.45-.52.15-.17.2-.3.3-.5.1-.2.05-.37-.02-.52-.08-.15-.67-1.62-.92-2.22-.24-.58-.49-.5-.67-.51h-.57c-.2 0-.52.07-.8.37-.27.3-1.05 1.03-1.05 2.5s1.08 2.9 1.23 3.1c.15.2 2.12 3.23 5.13 4.53.72.31 1.28.49 1.72.63.72.23 1.38.2 1.9.12.58-.09 1.77-.72 2.02-1.42.25-.7.25-1.3.17-1.42-.07-.13-.27-.2-.57-.35M12 2a10 10 0 0 0-8.65 15l-1.4 5.1 5.24-1.37A10 10 0 1 0 12 2m0 18a8 8 0 0 1-4.08-1.12l-.3-.18-3.02.79.8-2.94-.2-.31A8 8 0 1 1 12 20"/></svg><span data-i18n="yachtWhatsApp">WhatsApp</span></a></article>
      </div>
    </section>
'''
p.write_text(s.replace(marker,section+marker,1).replace('</body>', '''<script>
(function(){
 const messages = {he:{ziki:"שלום! הגעתי דרך BLAGO Home. אשמח לקבל פרטים על הפלגה עם Ziki Sailing.", "my-lady":"שלום! הגעתי דרך BLAGO Home. אשמח לקבל פרטים על הפלגה ב-My Lady."}, en:{ziki:"Hello! I found you through BLAGO Home. I'd like to ask about a Ziki Sailing trip.", "my-lady":"Hello! I found you through BLAGO Home. I'd like to ask about a My Lady cruise."}, ru:{ziki:"Здравствуйте! Я с сайта BLAGO Home. Интересует прогулка с Ziki Sailing.", "my-lady":"Здравствуйте! Я с сайта BLAGO Home. Интересует круиз на яхте My Lady."}};
 function sync(){const lang=document.documentElement.lang;document.querySelectorAll('[data-yacht-partner]').forEach(a=>{const partner=a.dataset.yachtPartner;a.href='https://wa.me/972535466744?text='+encodeURIComponent((messages[lang]||messages.he)[partner]);});}
 new MutationObserver(sync).observe(document.documentElement,{attributes:true,attributeFilter:['lang']});sync();
})();
</script></body>''',1))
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
    s=s.replace(marker,marker+"\n    yachtWhatsApp: "+json.dumps({"he":"כתבו ב-WhatsApp","en":"Message on WhatsApp","ru":"Написать в WhatsApp"}[lang],ensure_ascii=False)+", "+", ".join(k+": "+json.dumps(v,ensure_ascii=False) for k,v in zip(keys,vals))+",",1)
p.write_text(s)
