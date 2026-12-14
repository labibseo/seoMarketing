#!/usr/bin/env python3
"""يولّد صفحات الموقع (HTML) من البيانات أدناه.
عدّل البيانات ثم شغّل:  python3 build.py   وسيُحدّث الصفحات في المجلد الرئيسي.
(اختياري — تقدر تعدّل ملفات HTML مباشرة بدون هذا السكربت)"""
import os, html
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

SITE = dict(
  name="سيو للتسويق الإلكتروني", role="نقدم حلول متكاملة في التسويق الإلكتروني",
  intro="نبني لك نظام متكامل لجذب العملاء وتحليل نشاطك وفرص النجاح بالذكاء الاصطناعي.",
  whatsapp="https://wa.me/201221980477",   # الرقم بالصيغة الدولية بدون + أو صفر
  phones=[("01221980477","tel:+201221980477"),("01500080161","tel:+201500080161")],
  copyright="© 2015 سيو للتسويق الإلكتروني — جميع الحقوق محفوظة",
  socials=[("TikTok","https://www.tiktok.com/@seomarketingia"),("Instagram","https://www.instagram.com/seomarketingsaudi/")],
  title="سيو للتسويق الإلكتروني — حلول متكاملة في التسويق الإلكتروني",
  desc="سيو للتسويق الإلكتروني — نقدم حلول متكاملة في التسويق الإلكتروني ونبني لك نظاماً متكاملاً لجذب العملاء وتحليل نشاطك بالذكاء الاصطناعي.",
)
NAV=[("الرئيسية","index.html"),("أعمالنا","works.html"),("خدماتنا","services.html"),("مقالاتنا","articles.html")]
B="https://media.base44.com/images/public/6ac108dae5097feb6ee6a508/"
WORKS=[
 dict(id=1,title="FitAI — موقعي الرياضي",type="نظام رقمي",status="منشور",img="fb62f35d7_generated_image.png",
  about="منصة رياضية تستخدم الذكاء الاصطناعي لتحليل قياسات الجسم وتصميم جدول تدريبي مخصص لكل مستخدم.",
  goal="مساعدة المتدربين على التمرن بطريقة علمية مبنية على قياساتهم الفعلية بدل العشوائية، وتسهيل استخدام أجهزة النادي.",
  solution=["نظام تحليل قياسات الجسم وقراءة تقرير InBody","توليد جداول تدريبية مخصصة بالذكاء الاصطناعي","ميزة تصوير الأجهزة لعرض تعليمات الاستخدام الفورية","واجهة عربية متجاوبة بالكامل للجوال والحاسب"],
  url="https://fitai-site.base44.app/"),
 dict(id=2,title="EZ Fitness — موقع النادي الرياضي",type="موقع إلكتروني",status="منشور",img="144963dc5_generated_image.png",
  about="موقع تعريفي لنادٍ رياضي نسائي في مكة المكرمة يعرض البرامج والعضويات ويسهّل التواصل والحجز.",
  goal="بناء حضور رقمي احترافي للنادي يجذب العضوات ويوضح البرامج والباقات ويسهّل التواصل المباشر.",
  solution=["موقع تعريفي متجاوب للجوال والحاسب","عرض البرامج والفصول والمدربات","نظام عرض العضويات والباقات","ربط مباشر للحجز والتواصل عبر واتساب","هوية بصرية متكاملة للنادي"],
  url="https://ez-fit-makkah.base44.app/"),
 dict(id=3,title="صالون أم خالد — الموقع النسائي",type="نظام رقمي",status="منشور",img="3e3e53cc0_generated_image.png",
  about="موقع صالون نسائي في مكة المكرمة مع نظام حجز مواعيد وعروض ونظام إهداء.",
  goal="تسهيل تجربة العميلات من الحجز حتى الخدمة، وإبراز هوية الصالون الأنثوية الراقية.",
  solution=["نظام حجز المواعيد الإلكتروني","عرض الخدمات والعروض الموسمية","نظام الإهداء للخدمات","تصميم أنثوي راقٍ بهوية بصرية متكاملة"],
  url="https://um-khalid-glow.base44.app/"),
 dict(id=4,title="صفنا — المحاماة والمساعد الشخصي",type="نظام رقمي",status="منشور",hidden=True,img="72f35b472_generated_image.png",
  about="بوابة خدمات قانونية مع مساعد شخصي رقمي آمن بهوية رصينة.",
  goal="تقديم تجربة قانونية موثوقة وآمنة تجمع بين رصانة القطاع القانوني وحداثة المساعد الرقمي.",
  solution=["بوابة مصادقة آمنة للمستخدمين","مساعد شخصي رقمي متكامل","واجهة احترافية رصينة تناسب القطاع القانوني","تجربة استخدام سلسة على الجوال والحاسب"],
  url="https://safana-legal-web.base44.app/"),
 dict(id=5,title="Athletic P-VIP — نادي",type="موقع إلكتروني",status="منشور",img="4daf66f69_generated_image.png",
  about="موقع تدريب رياضي حضوري وأونلاين مع مكتبة تدريبية مجانية.",
  goal="بناء حضور رقمي للمدربة يجذب المتدربات ويوفر محتوى تدريبي قيّم ومسار اشتراك واضح.",
  solution=["مكتبة تدريبية مجانية متكاملة","نظام التدريب الحضوري والأونلاين","عرض الفروع وآلية الاشتراك والتواصل","هوية ذهبية دافئة ومميزة"],
  url="https://athletic98.base44.app/"),
 dict(id=6,title="السيارات الرقمية — جدة",type="منصة سيارات",status="منشور",cover="https://digitalcarksa.com/public/storage/dbt-alsor-4-520x380.png",
  about="منصة لشراء السيارات في جدة (حي النزهة) بالجملة والقطاعي مع عروض تمويلية من البنوك وشركات التمويل.",
  goal="تسهيل تصفح السيارات ومقارنتها والتواصل لمعرفة السعر من مكان واحد.",
  solution=["قائمة سيارات بصور وتفاصيل كل موديل","مقارنة بين السيارات وقائمة مفضلة","تصفح حسب نوع السيارة والماركة","واجهة بالعربية والإنجليزية"],
  url="https://digitalcarksa.com/public/"),
 dict(id=7,title="السيارة الرقمية — DigitalCar",type="منصة سيارات",status="منشور",cover="https://www.digitalcar.sa/images/og/default-og.png",
  about="منصة سعودية للسيارات الجديدة والمستعملة تجمع المعارض في مكان واحد مع حاسبة للتمويل.",
  goal="مساعدة المشتري على المقارنة بين المواصفات والأسعار واتخاذ قرار الشراء بثقة.",
  solution=["سيارات جديدة ومستعملة مع البحث حسب الماركة والسعر","حاسبة القسط الشهري","صفحات للمعارض الشركاء","خدمات تكميلية وعروض وأخبار"],
  url="https://www.digitalcar.sa/"),
 dict(id=8,title="دومينوز بيتزا — السعودية",type="موقع طلب طعام",status="منشور",cover="https://www.dominos.sa/assets/2026.1207.3/assets/build/images/promo/dominos_social_logo.jpg",
  about="موقع دومينوز بيتزا في السعودية لطلب الطعام أونلاين بالتوصيل أو الاستلام من الفرع.",
  goal="تمكين العميل من تصفح القائمة والعروض وإتمام طلبه بسهولة.",
  solution=["قائمة البيتزا والأطباق الجانبية والحلويات والمشروبات","قسائم وعروض","طلب بالتوصيل أو الاستلام"],
  url="https://www.dominos.sa/ar/"),
 dict(id=9,title="مطعم روما — الرياض",type="موقع مطعم",status="منشور",cover="https://www.romarestaurants.com/images/0F3A1854.jpg",
  about="موقع مطعم روما الإيطالي في الرياض، الذي يقدم الباستا والبيتزا والحلويات منذ عام 1991.",
  goal="تعريف الزوار بالمطعم وفروعه وتسهيل حجز الطاولة.",
  solution=["حجز طاولة لفرعي التحلية وبوليفارد الرياض","قائمة الطعام وساعات العمل","خرائط واتصال مباشر بالفروع","خدمة الولائم"],
  url="https://www.romarestaurants.com/ar"),
 dict(id=10,title="نصمم بروفايل تفاعلي لشركتك باحترافية",type="خدمة تسويقية",status="متاح للطلب",poster=True,button="اطلب بروفايلك",url=SITE["whatsapp"],
  about="أول انطباع عن شركتك يبدأ من بروفايلها.. خلّه انطباعاً ما ينتسي!",
  goal="تقوية حضورك الرقمي ببروفايل يعكس هوية نشاطك ويشجع العميل على التواصل.",
  solution=['تصميم عصري وجذاب', 'يعكس هوية نشاطك', 'أزرار وأقسام تفاعلية لخدماتك وأعمالك', 'تواصل مباشر مع العملاء']),
 dict(id=11,title="تصميم فيديوهات احترافية لشاشات العرض",type="خدمة تسويقية",status="متاح للطلب",poster=True,button="اطلب فيديو لشاشتك",url=SITE["whatsapp"],
  about="شاشتك ما هي للزينة.. خلّها توقف العميل وتبيع له!",
  goal="جذب انتباه العملاء وعرض منتجاتك بشكل احترافي على شاشات التلفاز وأي شاشة عرض.",
  solution=['فيديوهات بجودة عالية الدقة', 'تصميمات احترافية بهوية نشاطك', 'مقاسات أفقية وعمودية تناسب أي شاشة', 'مناسبة لجميع الأعمال']),
 dict(id=12,title="باركود تفاعلي احترافي للمطاعم",type="خدمة تسويقية",status="متاح للطلب",poster=True,button="اطلب باركود مطعمك",url=SITE["whatsapp"],
  about="مسحة واحدة.. والمنيو والحجز بين يدين عميلك!",
  goal="تجربة أسهل لعملاء مطعمك من أول ما يجلسون على الطاولة.",
  solution=['حجز الطاولات بسهولة', 'عرض المنيو والأصناف', 'الاستفسار والتواصل المباشر', 'تعزيز تجربة العميل']),
 dict(id=13,title="جاهزون بخدمات التسويق الموسمي في السعودية",type="خدمة تسويقية",status="متاح للطلب",poster=True,button="جهّز حملتك الآن",url=SITE["whatsapp"],
  about="الموسم ما ينتظر أحد.. جهّز حملتك قبل منافسك واحصد المبيعات!",
  goal="استثمار المواسم مثل رمضان واليوم الوطني لمضاعفة حضورك ومبيعاتك.",
  solution=['التسويق والاستراتيجية', 'الإعلانات المدفوعة', 'توليد العملاء', 'المحتوى الإبداعي', 'إدارة وسائل التواصل', 'تحليل الأداء وتحسين النتائج']),
]
PACKAGES=[
 dict(name="الموقع التعريفي",subtitle="موقع احترافي لمشروعك بدون أي تعقيد",
  desc="مناسب للمشاريع اللي تحتاج تبرز بشكل احترافي على الإنترنت، تعرّف العملاء بخدماتها، وتسهّل الوصول والتواصل معها.",
  features=["تصميم وبناء موقع متجاوب يتناسب مع الجوال حتى 5 صفحات أساسية","ترتيب وكتابة المحتوى الأساسي بما يتوافق مع محركات البحث","إضافة الشعار، الصور، والهوية البصرية","أزرار الواتساب، الاتصال، وحسابات التواصل الاجتماعي","ربط الموقع بالموقع الجغرافي (اللوكيشن) إذا احتجت","تحسين أساسي لمحركات البحث (SEO)","دومين مجاني لسنة كاملة","استضافة ونشر الموقع","تسليم الموقع جاهز للاستخدام"],
  price="1,000",unit="ريال سعودي",prefix=None,note="دومين السنة الأولى مشمول بالسعر",button="اطلب موقعك",extra=None),
 dict(name="بناء نظام رقمي لمشروعك",subtitle="موقع يشتغل كنظام متكامل لخدمة نشاطك",
  desc="لو مشروعك يحتاج أكثر من مجرد موقع تعريفي، نبني لك موقع فيه كل الوظائف والأنظمة اللي يحتاجها مشروعك.",
  features=["موقع إلكتروني مخصص","نظام حجوزات ومواعيد","تسجيل دخول وحسابات للعملاء","لوحة تحكم للإدارة","إدارة بيانات العملاء","نماذج وطلبات إلكترونية","ربط مع خدمات Google والخدمات الخارجية","قواعد بيانات","صلاحيات مخصصة للمستخدمين والموظفين","تقارير وإحصائيات","خصائص مصممة حسب طبيعة نشاطك"],
  price="1,500",unit="ريال",prefix="يبدأ من",note="السعر النهائي يتحدد بعد ما نعرف احتياجات النظام، وعدد الوظائف والربط المطلوب",button="ناقش مشروعك معنا",
  extra=[("يشمل في السنة الأولى","الدومين، استضافة وتشغيل النظام، إعداد المنصة، بناء الموقع والنظام، ربط الأدوات المطلوبة، وإطلاق النظام وتجهيزه للاستخدام."),
         ("بعد السنة الأولى","يستمر تشغيل النظام باشتراك سنوي يغطي تكاليف المنصة، الاستضافة، والخدمات المرتبطة فيها، مع إمكانية إضافة خدمات صيانة وتطوير حسب احتياجك.")]),
]
CATS=[("تصميم المواقع","أفكار ومبادئ تساعدك تفهم كيف يكون الموقع احترافي وتجربة المستخدم فيه ممتازة."),
 ("الحلول الرقمية","كيف نقدر نحول العمليات والخدمات لحلول رقمية أسهل وأكثر كفاءة."),
 ("الذكاء الاصطناعي","أدوات، تجارب، وأفكار عن توظيف الذكاء الاصطناعي بالشغل والمشاريع."),
 ("تجربتنا","الأشياء اللي نتعلمها ونطبقها وقت بناء المشاريع والعمل مع العملاء.")]
# مثال مقال: dict(date="2026-01-15",read="5 دقائق",cat="تصميم المواقع",title="عنوان",excerpt="ملخص")
ARTICLES=[]

e=lambda s: html.escape(str(s),quote=True)
AR='<svg width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M19 12H5"/><path d="m12 19-7-7 7-7"/></svg>'
ARS=AR.replace('width="18" height="18"','width="16" height="16"')
AB='<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12h14"/><path d="m12 5 7 7-7 7"/></svg>'
EXT='<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M15 3h6v6"/><path d="M10 14 21 3"/><path d="M18 13v6a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2V8a2 2 0 0 1 2-2h6"/></svg>'
MENU='<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M4 12h16M4 6h16M4 18h16"/></svg>'
rv=lambda h,d=0: f'<div class="reveal" style="transition-delay:{d}ms">{h}</div>'

def img(w,alt=True):
    if w.get("poster"):
        return f'<img src="images/works/work-{w["id"]}.jpg" alt="{e(w["title"])} — {e(w["about"])}" loading="lazy">'
    local=f"images/works/work-{w['id']}.png"
    remote=w.get("cover") or B+w["img"]
    # إن تعذّر تحميل الصورة من المصدرين يظهر اسم المشروع بدلاً منها
    err=f"if(!this.dataset.f){{this.dataset.f=1;this.src='{remote}'}}else{{this.remove()}}"
    return f'<span class="ph" aria-hidden="true">{e(w["title"])}</span><img src="{local}" onerror="{err}" alt="{e(w["title"])}" loading="lazy">'

def layout(body,active,title=None,desc=None):
    links=lambda cls: "".join(f'<a href="{h}"{" class=\"active\"" if h==active else ""}>{e(l)}</a>' for l,h in NAV)
    phs="".join(f'<a href="{h}" dir="ltr">{e(n)}</a>' for n,h in SITE["phones"])
    soc="".join(f'<a href="{h}" target="_blank" rel="noopener">{e(l)}</a>' for l,h in SITE["socials"])
    return f'''<!DOCTYPE html>
<html dir="rtl" lang="ar">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<meta name="theme-color" content="#021633">
<title>{e(title or SITE["title"])}</title>
<meta name="description" content="{e(desc or SITE["desc"])}">
<link rel="icon" type="image/png" href="images/favicon.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+Arabic:wght@300;400;500;600;700&family=Readex+Pro:wght@200;300;400;500;600&display=swap" rel="stylesheet">
<link rel="stylesheet" href="css/style.css">
<noscript><style>.reveal{{opacity:1;transform:none}}</style></noscript>
</head>
<body>
<div style="min-height:100vh;display:flex;flex-direction:column">
<header class="site" id="header">
  <div class="container"><div class="bar">
    <a class="logo" href="index.html" aria-label="{e(SITE["name"])}"><img src="images/logo.png" alt="{e(SITE["name"])}"></a>
    <nav class="desktop">{links("")}</nav>
    <button class="burger" id="burger" aria-label="القائمة">{MENU}</button>
  </div></div>
  <div class="mobile-menu" id="mobileMenu"><nav>{links("")}</nav></div>
</header>
<main style="flex:1">
{body}
</main>
<footer class="site"><div class="container">
  <div class="f-row"><p class="big">عندك بزنس وتحتاج نظام متكامل لجذب العملاء وفرص النجاح؟</p>
  <a class="btn btn-solid" href="{e(SITE["whatsapp"])}" target="_blank" rel="noopener">تواصل معنا واتساب</a></div>
  <div class="f-line"></div>
  <div class="f-row"><small>{e(SITE["copyright"])}</small><div class="socials">{phs}{soc}</div></div>
</div></footer>
</div>
<script src="js/main.js"></script>
</body>
</html>
'''

def card(w,i,small=False):
    badge=f'<span class="badge">{e(w["status"])}</span>' if (w.get("status") and not small) else ""
    if small:
        meta=f'<div class="meta" style="margin-top:1.25rem"><p class="type">{e(w["type"])}</p><h3>{e(w["title"])}</h3></div>'
    else:
        meta=f'<div class="meta"><p class="type">{e(w["type"])}</p><h2>{e(w["title"])}</h2><p class="about">{e(w["about"])}</p><span class="more">عرض المشروع {ARS}</span></div>'
    return rv(f'<a class="work" href="work-{w["id"]}.html"><div class="thumb{" poster" if w.get("poster") else ""}">{img(w)}{badge}</div>{meta}</a>',(i%2)*100)

def page_home():
    return f'''<div class="page"><section class="hero-bg"><div class="container hero">
{rv(f'<h1>{e(SITE["name"])}</h1>')}
{rv(f'<p class="role">{e(SITE["role"])}</p>',120)}
{rv(f'<p class="lead">{e(SITE["intro"])}</p>',240)}
{rv(f'<div class="actions"><a class="btn btn-outline" href="works.html">شاهد أعمالنا {AR}</a><a class="btn btn-ghost" href="{e(SITE["whatsapp"])}" target="_blank" rel="noopener">تواصل معنا</a></div>',360)}
</div></section></div>'''

def page_works():
    cards="".join(card(w,i) for i,w in enumerate([w for w in WORKS if not w.get("hidden")]))
    return f'''<div class="page">
<section class="container page-head">{rv('<p class="eyebrow">معرض الأعمال</p>')}{rv('<h1>أعمالنا</h1>',120)}{rv('<p class="sub">هنا نشارك معكم نماذج من أعمالنا في تسويق وتصميم وبناء نظام متكامل، مع توضيح فكرة كل مشروع والهدف من تصميمه.</p>',240)}</section>
<section class="container pb-sec"><div class="grid-2">{cards}</div></section>
<section class="cta"><div class="container">{rv(f'<div style="display:flex;flex-direction:column;align-items:center"><h2>ودك نتعاون سوا؟</h2><p>إذا مشروعك يحتاج جلب عملاء وتسويق احترافي وحضور في عالم التسويق، تواصل معنا.</p><a class="btn btn-solid" href="{e(SITE["whatsapp"])}" target="_blank" rel="noopener">تواصل معنا واتساب</a></div>')}</div></section>
</div>'''

def page_work(w):
    others=[x for x in WORKS if x["id"]!=w["id"] and not x.get("hidden")][:2]
    sol="".join(f'<li><span class="n">{i+1:02d}</span><span>{e(s)}</span></li>' for i,s in enumerate(w["solution"]))
    rel=""
    if others:
        rel=f'<section class="related"><div class="container">{rv("<h2 class=\"t\">مشاريع أخرى</h2>")}<div class="grid-2">{"".join(card(o,i,True) for i,o in enumerate(others))}</div></div></section>'
    return f'''<div class="page">
<section class="container" style="padding-top:3rem"><a class="back" href="works.html">{AB} العودة إلى الأعمال</a></section>
<section class="container" style="padding-top:2.5rem;padding-bottom:2.5rem">{rv(f'<p class="eyebrow" style="margin-bottom:1.25rem">{e(w["type"])} · {e(w["status"])}</p>')}{rv(f'<h1 class="detail-title">{e(w["title"])}</h1>',100)}</section>
<section class="container" style="padding-bottom:4rem">{rv(f'<div class="hero-img{" poster" if w.get("poster") else ""}">{img(w)}</div>')}</section>
<section class="container" style="padding-bottom:5rem"><div class="detail-grid">
<div>{rv(f'<div class="block"><h2>عن المشروع</h2><p>{e(w["about"])}</p></div>')}{rv(f'<div class="block"><h2>الهدف</h2><p>{e(w["goal"])}</p></div>',120)}</div>
<div>{rv(f'<div class="solution"><h2>الحل</h2><ul class="num-list" style="margin-bottom:2rem">{sol}</ul><a class="btn btn-solid" style="padding:.75rem 1.5rem" href="{e(w["url"])}" target="_blank" rel="noopener">{e(w.get("button","زيارة الموقع"))} {EXT}</a></div>',120)}</div>
</div></section>
{rel}
</div>'''

def page_services():
    out=""
    for i,p in enumerate(PACKAGES):
        feats="".join(f'<li><span>{e(f)}</span></li>' for f in p["features"])
        pre=f'<span class="pre">{e(p["prefix"])}</span>' if p["prefix"] else ""
        note=f'<p class="pnote">{e(p["note"])}</p>' if p["note"] else ""
        ex=""
        if p["extra"]:
            ex='<div class="extra">'+"".join(f'<div><b>{e(t)}</b><span>{e(x)}</span></div>' for t,x in p["extra"])+'</div>'
        out+=rv(f'''<div class="plan"><div class="top"><span class="idx">{i+1:02d}</span><h2>{e(p["name"])}</h2></div>
<p class="subtitle">{e(p["subtitle"])}</p><p class="desc">{e(p["desc"])}</p><p class="incl">يشمل</p><ul>{feats}</ul>
<div class="foot"><div class="price">{pre}<span class="amt">{e(p["price"])}</span><span class="unit">{e(p["unit"])}</span></div>{note}{ex}
<a class="btn btn-solid full" href="{e(SITE["whatsapp"])}" target="_blank" rel="noopener">{e(p["button"])} {AR}</a></div></div>''',i*120)
    return f'''<div class="page">
<section class="container page-head">{rv('<p class="eyebrow">الباقات</p>')}{rv('<h1>باقات تسويقية احترافية لبناء ماكينة جذب العملاء</h1>',120)}{rv('<p class="sub">سيو للتسويق الإلكتروني والحلول الرقمية، نقدم حلول متكاملة في التسويق الإلكتروني ونبني لك نظام متكامل لجذب العملاء وتحليل نشاطك وفرص النجاح بالذكاء الاصطناعي.</p>',240)}</section>
<section class="container pb-sec"><div class="grid-2" style="gap:2rem">{out}</div></section>
</div>'''

def page_articles():
    cats="".join(rv(f'<div><h3>{e(n)}</h3></div>',(i%2)*100) for i,(n,d) in enumerate(CATS))
    if ARTICLES:
        arts='<div style="border-top:1px solid var(--border)">'+"".join(rv(f'<article class="article"><div class="side"><span style="font-family:var(--font-mono)">{e(a["date"])}</span><span>{e(a["read"])} قراءة</span></div><div style="flex:1"><span class="cat">{e(a["cat"])}</span><h2>{e(a["title"])}</h2><p>{e(a["excerpt"])}</p></div></article>',i*80) for i,a in enumerate(ARTICLES))+'</div>'
    else:
        arts=rv('<div class="empty">مقالات جديدة تُضاف تباعاً — تابعوا القسم قريباً.</div>')
    return f'''<div class="page">
<section class="container page-head" style="padding-bottom:4rem">{rv('<p class="eyebrow">المدونة</p>')}{rv('<h1>مقالاتنا</h1>',120)}{rv('<p class="sub">مقالات وأفكار عن العالم الرقمي</p>',240)}</section>
<section class="container" style="padding-bottom:4rem">{rv('<div class="cats-head"><h2>تصنيفات المقالات</h2><span>مستقبلاً</span></div>')}<div class="cats">{cats}</div></section>
<section class="container" style="padding-bottom:6rem">{arts}</section>
</div>'''

def page_404():
    return '<div class="page"><div class="notfound"><h1>الصفحة غير موجودة</h1><p>الرابط غير صحيح أو تم نقل الصفحة.</p><a class="btn btn-outline" href="index.html">العودة للرئيسية</a></div></div>'

def w(name,content):
    open(os.path.join(ROOT,name),"w",encoding="utf8").write(content)

w("index.html",layout(page_home(),"index.html"))
w("works.html",layout(page_works(),"works.html",f'أعمالنا — {SITE["name"]}'))
w("services.html",layout(page_services(),"services.html",f'خدماتنا — {SITE["name"]}'))
w("articles.html",layout(page_articles(),"articles.html",f'مقالاتنا — {SITE["name"]}'))
w("404.html",layout(page_404(),"","الصفحة غير موجودة"))
for x in WORKS:
    w(f"work-{x['id']}.html",layout(page_work(x),"works.html",f'{x["title"]} — {SITE["name"]}',x["about"]))
print("تم توليد",5+len(WORKS),"صفحة")
