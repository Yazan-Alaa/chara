#!/usr/bin/env python3
"""Builds the Arabic (index.html) and English (en/index.html) pages of the CHARA TECH site.

Both pages share one layout; every visible string is written as T(ar, en).
Edit the text here, then run:  python3 scripts/build.py
Shared styles live in assets/site.css and the script in assets/site.js.
"""
import hashlib
import os
import re
from urllib.parse import quote

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PARTS = os.path.join(ROOT, 'scripts', 'parts')
SITE = 'https://yazan-alaa.github.io/chara/'
WA = '9647824470534'
EMAIL = 'yazenalaa508@gmail.com'


def part(name):
    with open(os.path.join(PARTS, name), encoding='utf-8') as f:
        return f.read()


def ver(path):
    """Short content hash, so browsers fetch the new file after each change."""
    with open(os.path.join(ROOT, path), 'rb') as f:
        return hashlib.sha1(f.read()).hexdigest()[:8]


def T(ar, en):
    return {'ar': ar, 'en': en}


def wa(text):
    return f'https://wa.me/{WA}?text={quote(text)}'


# small line icons in the brand's square style
ICONS = {
    'app': '<svg width="26" height="26" viewBox="0 0 26 26" fill="none" stroke="#FF6B2C" stroke-width="2.2" aria-hidden="true"><rect x="3" y="3" width="8" height="8" rx="2"/><rect x="15" y="3" width="8" height="8" rx="2"/><rect x="3" y="15" width="8" height="8" rx="2"/><rect x="15" y="15" width="8" height="8" rx="2" fill="#FF6B2C"/></svg>',
    'mod': '<svg width="26" height="26" viewBox="0 0 26 26" fill="none" stroke="#FF6B2C" stroke-width="2.2" stroke-linecap="round" aria-hidden="true"><path d="M4 7h12M20 7h2M4 13h4M12 13h10M4 19h10M18 19h4"/><rect x="16" y="4.5" width="4" height="5" rx="1" fill="#FF6B2C"/><rect x="8" y="10.5" width="4" height="5" rx="1" fill="#FF6B2C"/><rect x="14" y="16.5" width="4" height="5" rx="1" fill="#FF6B2C"/></svg>',
    'check': '<svg width="20" height="20" viewBox="0 0 20 20" fill="none" stroke="#FF6B2C" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 10.5l4 4 8-9"/></svg>',
    'wa': '<svg width="20" height="20" viewBox="0 0 24 24" fill="#FF6B2C" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.2-.4.2-.4.7-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.8 11.9 11.9 0 0 0 4.6 4c1.7.7 2.4.8 3.2.7a2.8 2.8 0 0 0 1.8-1.3 2.3 2.3 0 0 0 .2-1.3c-.1-.1-.3-.2-.5-.3z"/></svg>',
    'mail': '<svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#FF6B2C" stroke-width="2" aria-hidden="true"><rect x="3" y="5" width="18" height="14" rx="2"/><path d="M3 7l9 6 9-6"/></svg>',
    'arr': '<svg class="ic-arr" width="18" height="18" viewBox="0 0 18 18" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M3 9h12M10 4l5 5-5 5"/></svg>',
}

C = {
    'title': T('چارة | تطبيقات وتعديلات أودو', 'CHARA TECH | Custom Odoo Apps & Module Customization'),
    'desc': T('نبني تطبيقات مخصصة ونعدّل موديولات أودو حتى نختصر وقت شغلك ونحل المشاكل اللي تعطّل فريقك كل يوم.',
              'CHARA TECH builds custom Odoo apps and tailors existing modules for Odoo 17, 18 and 19, so the work that takes your team an hour takes seconds.'),
    'skip': T('انتقل للمحتوى', 'Skip to content'),
    'home': T('چارة، بداية الصفحة', 'CHARA TECH, back to top'),
    'mark': T('رمز چارة', 'CHARA mark'),
    'nav_label': T('الأقسام', 'Sections'),
    'nav': [('#work', T('شغلنا', 'Work')), ('#services', T('الخدمات', 'Services')), ('#process', T('طريقة العمل', 'Process')), ('#faq', T('الأسئلة', 'FAQ'))],
    'talk': T('احچي ويانا', "Let's talk"),
    'lang_label': T('English version', 'النسخة العربية'),
    'logo3d': T('شعار چارة ثلاثي الأبعاد', 'CHARA TECH 3D logo'),
    'pill_b': T('أودو', 'Odoo'),
    'pill': T('تطبيقات وتعديلات لـ <span class="lat">Odoo 17 · 18 · 19</span>', 'Custom apps & modules for Odoo 17 · 18 · 19'),
    'h1': T('كل مشكلة بأودو،<br>الها&nbsp;<span class="or">چارة.</span>', 'Every Odoo problem<br>has a <span class="or">CHARA.</span>'),
    'lead': T('نبني تطبيقات مخصصة ونعدّل موديولات أودو حتى نختصر وقت شغلك ونحل المشاكل اللي تعطّل فريقك كل يوم.',
              '<i>Chara</i> means “a fix” in Iraqi Arabic. We build custom Odoo apps and tailor your modules, so the manual work that slows your team down every day takes seconds.'),
    'cta1': T('شوف شغلنا', 'See our work'),
    'cta2': T('احچي ويانا', 'Talk to us'),
    'trust': [T('يدعم <span class="lat">Odoo 17 · 18 · 19</span>', 'Odoo 17 · 18 · 19'), T('<span class="lat">Community</span> و <span class="lat">Enterprise</span>', 'Community & Enterprise'),
              T('عربي وإنكليزي', 'Arabic & English'), T('متابعة بعد التسليم', 'Support after launch')],
    'stats': [
        ('20<i>s</i>', T('بدل ساعة كاملة، حتى يتحول طلب الشراء لعرض سعر.', 'To turn a purchase order into a quote, down from an hour.')),
        ('1', T('ضغطة زر وحدة تحفظ موقع الزبون وتربطه بالفاتورة.', 'One tap saves the customer’s location and links it to the invoice.')),
        ('3', T('إصدارات أودو ندعمها: 17 و18 و19، ولكل إصدار نسخة مختبرة.', 'Odoo versions supported, each with its own tested build.')),
        ('10+', T('أقسام بأودو نشتغل عليها، من المحاسبة للمخزون والتصنيع.', 'Odoo apps we work across, from Accounting to Manufacturing.')),
    ],
    'work_eb': T('دراسات حالة', 'Case studies'),
    'work_h': T('مشاكل حلّيناها', 'Problems we’ve solved'),
    'work_p': T('كل مشروع يبدي من مشكلة حقيقية تضيّع وقت الفريق. هذني مثالين، تگدر تجربهم هنا.', 'Every project starts with a real problem that eats your team’s time. Here are two of them. Try the demos.'),
    'p': T('المشكلة', 'Problem'), 's': T('الچارة', 'The fix'), 'r': T('النتيجة', 'Result'),
    'c1_tag': T('المبيعات · المشتريات', 'Sales · Purchase'),
    'c1_h': T('من طلب الشراء لعرض السعر، بأقل من 20 ثانية', 'From customer PO to quotation in under 20 seconds'),
    'c1_kpi': T('أسرع من الإدخال اليدوي', 'faster than manual entry'),
    'c1_po': T('طلب شراء الزبون', 'Customer PO'), 'from': T('من', 'From'), 'cust': T('شركة النخيل', 'Palm Networks Co.'),
    'i1': T('كيبل شبكة', 'Network cable'), 'i2': T('سويچ 24 منفذ', '24-port switch'), 'i3': T('راوتر', 'Router'),
    'prices': T('الأسعار', 'Prices'), 'needq': T('يحتاج عرض سعر', 'Needs a quote'),
    'was': T('كان ياخذ ساعة،<br> وصار أقل من', 'Used to take an hour,<br> now under'),
    'secs': T('ثانية', 'seconds'),
    'quote': T('عرض سعر بأودو', 'Odoo quotation'), 'ready': T('جاهز', 'Ready'), 'custl': T('الزبون', 'Customer'),
    'p1': T('600,000', '$420'), 'p2': T('550,000', '$380'), 'p3': T('300,000', '$210'), 'tot': T('المجموع', 'Total'), 'ptot': T('1,450,000 د.ع', '$1,010'),
    'run1': T('حوّل الطلب لعرض سعر', 'Convert PO to quotation'),
    'demo_note': T('عرض مسرّع، والبيانات تجريبية.', 'Sped-up demo with sample data.'),
    'c1_p': T('تحويل طلب الشراء اللي يجي من الزبون لعرض سعر بأودو كان ياخذ حوالي ساعة شغل يدوي لكل طلب.', 'Turning each customer purchase order into an Odoo quotation took about an hour of manual entry.'),
    'c1_s': T('تطبيق يحوّل طلب الشراء لعرض سعر جاهز، ويتعرّف على الزبون تلقائياً بعد ما تعرّفه عليه أول مرة، فما تحتاج تدخل بياناته من جديد.', 'An app that turns the PO into a ready quotation and recognises the customer after the first time, so nobody re-types their details.'),
    'c1_r': T('الشغلة اللي كانت تاخذ ساعة صارت تخلص بثواني، والفريق يتفرغ للشغل اللي يحتاجه فعلاً.', 'An hour-long task now takes seconds, and the team gets back to the work that needs them.'),
    'hour_h': T('هاي ساعة من شغل فريقك', 'This is one hour of your team’s time'),
    'hour_p': T('كل مربع دقيقة. الجزء البرتقالي هو الـ20 ثانية اللي يحتاجها الطلب هسه.', 'Each square is a minute. The orange sliver is the 20 seconds a quote takes now.'),
    'hour_aria': T('ستين مربع تمثل ستين دقيقة، وثلث مربع واحد منها برتقالي', 'Sixty squares for sixty minutes, with a third of one square in orange'),
    'c1_ask': T('عندك شغلة تاخذ ساعة مثل هاي؟', 'Got an hour-long task like this?'),
    'c1_wa': T('هلو چارة، شفت تطبيق عرض السعر وعندي شغلة مشابهة: ', 'Hi CHARA, I saw the quotation app and I have a similar task: '),
    'c2_tag': T('المبيعات · التوصيل', 'Sales · Delivery'),
    'c2_h': T('موقع الزبون بضغطة زر، ومربوط بالفاتورة', 'Customer location in one tap, printed on the invoice'),
    'c2_app': T('تطبيق', 'App'),
    'c2_kpi': T('صفر أخطاء مواقع', 'Zero location errors'),
    'map_aria': T('خريطة توضيحية عليها دبوس موقع الزبون', 'Illustrative map with the customer’s location pin'),
    'inv': T('الفاتورة', 'Invoice'), 'saved': T('الموقع محفوظ', 'Location saved'),
    'lat': T('خط العرض', 'Latitude'), 'lng': T('خط الطول', 'Longitude'), 'link': T('رابط الموقع', 'Map link'),
    'qr_aria': T('رمز QR لموقع تجريبي ببغداد', 'QR code for a sample location in Baghdad'),
    'scan': T('السائق يمسح رمز QR ويتوكل', 'The driver scans the QR code and goes'),
    'map_note': T('الخريطة والموقع للتوضيح.', 'Map and location are illustrative.'),
    'c2_p': T('المندوب كان ينشئ الزبون ويدوّر على موقعه بنفسه، فالشغلة تاخذ وقت وتطلع بيها أخطاء بالمواقع.', 'Sales reps created each customer and looked up the location by hand: slow, and full of wrong pins.'),
    'c2_s': T('بضغطة زر، موقع المندوب يصير موقع الزبون: التطبيق يملي خطوط الطول والعرض، ويسوي رابط للموقع، ويطبع رمز QR على الفاتورة.', 'One tap makes the rep’s position the customer’s location: the app fills in the coordinates, builds a map link and prints a QR code on the invoice.'),
    'c2_r': T('وقت تسجيل الزبون قلّ، وأخطاء المواقع انتهت، والسائق يمسح رمز QR ويتوكل.', 'Customers are registered faster, location errors are gone, and drivers just scan and go.'),
    'c2_ask': T('مندوبينك يعانون من المواقع؟', 'Do your reps struggle with locations?'),
    'c2_wa': T('هلو چارة، شفت تطبيق موقع الزبون وأريد مثله: ', 'Hi CHARA, I saw the customer location app and I want something similar: '),
    'wa_btn': T('راسلنا واتساب', 'Message us on WhatsApp'),
    'sv_eb': T('الخدمات', 'Services'),
    'sv_h': T('شنو نسوي؟', 'What we do'),
    'sv_p': T('نشتغل داخل أودو اللي عندك، بدون ما نغيّر طريقة شغلك.', 'We work inside the Odoo you already run, around the way your company works.'),
    's1_h': T('تطبيقات مخصصة', 'Custom Odoo apps'),
    's1_p': T('نبني تطبيق على أودو مفصّل على شغلك بالضبط، يختصر الخطوات اليدوية المكررة ويخلي المهمة اللي تاخذ ساعات تخلص بثواني.', 'Apps built around your exact workflow that cut repeated manual steps, so hours of work take seconds.'),
    's1_t': [T('أتمتة الخطوات المكررة', 'Automate repetitive steps'), T('ربط مع أنظمة وخدمات ثانية', 'Connect Odoo to other systems'), T('تقارير ومطبوعات حسب الطلب', 'Custom reports and print layouts')],
    's2_h': T('تعديلات على الموديولات', 'Module customization'),
    's2_p': T('نعدّل الموديولات الموجودة عندك حتى تمشي ويا طريقة شغل شركتك، بدل ما فريقك يتأقلم ويا نظام ما يناسبه.', 'We adapt your existing modules to how your company works, instead of making your team adapt to software that doesn’t fit.'),
    's2_t': [T('حقول وشاشات وصلاحيات جديدة', 'New fields, views and access rules'), T('تعديل بدون لمس كود أودو الأساسي', 'Changes kept out of Odoo’s core code'), T('نسخة مختبرة لكل إصدار', 'A tested build for each Odoo version')],
    'hub_h': T('بأي قسم تكون المشكلة، الها&nbsp;چارة', 'Whichever app the problem is in, there’s a fix'),
    'hub_p': T('نشتغل على كل أقسام أودو الأساسية، ونربطها ببعض حتى يمشي الشغل بدون تكرار.', 'We work across Odoo’s core apps and connect them, so data flows without double entry.'),
    'md_h': T('ومو بس أودو', 'Beyond Odoo'),
    'md_p': T('نسوي هم المحتوى اللي يعرّف الناس بشغلك.', 'We also make the content that introduces your business.'),
    'reel_aria': T('مثال ريل: ثلاث لقطات سريعة بنص كبير', 'Reel example: three quick shots with bold text'),
    'r1b': T('وگّف!', 'Stop!'), 'r1s': T('لا تقلّب', 'Don’t scroll'),
    'r2a': T('أول', 'The first'), 'r2b': T('3 ثواني', '3 sec'), 'r2c': T('هي كلشي', 'is everything'),
    'r3': T('والباقي علينا', 'We do the rest'),
    'm1_h': T('ريلزات', 'Reels'), 'm1_p': T('فيديوات قصيرة للإنستغرام والتيك توك، من الفكرة للمونتاج، تمسك المشاهد من أول ثانية.', 'Short videos for Instagram and TikTok, from idea to edit, that hook viewers in the first second.'),
    'mo_aria': T('مثال موشن: مربع برتقالي ينط ويتحول لشعار چارة', 'Motion example: an orange square bounces and becomes the CHARA mark'),
    'm2_h': T('موشن جرافيك', 'Motion graphics'), 'm2_p': T('نحرّك شعارك ومنتجك وفكرتك، حتى تنفهم بثواني بدل شرح طويل.', 'We animate your logo, product or idea so it lands in seconds, not paragraphs.'),
    'web_aria': T('مثال موقع: صفحة تنبني وتترتب من مقاس اللابتوب لمقاس الموبايل', 'Website example: a page that builds itself and reflows from laptop to phone'),
    'w_url': T('موقعك', 'your-site.com'), 'w_b': T('قهوة النخيل', 'Palm Coffee'), 'w_s': T('محمّصة اليوم، وتوصلك لباب البيت.', 'Roasted today, delivered to your door.'), 'w_e': T('اطلب هسه', 'Order now'),
    'm3_h': T('مواقع ويب', 'Websites'), 'm3_p': T('موقع يعرّف بشركتك، مرتب بالموبايل واللابتوب، ويوصّل الزبون للواتساب بضغطة.', 'A site that presents your company, works on phone and laptop, and gets customers to WhatsApp in one tap.'),
    'md_note': T('العروض المتحركة للتوضيح.', 'Animations are illustrative.'),
    'md_ask': T('عندك فكرة ريل أو موقع؟', 'Have an idea for a reel or a website?'),
    'md_wa': T('هلو چارة، أريد ريل أو موشن أو موقع: ', 'Hi CHARA, I’d like a reel, motion piece or website: '),
    'pr_eb': T('طريقة العمل', 'How we work'),
    'pr_h': T('ثلاث خطوات، مثل نقاط الچيم', 'Three steps, like the three dots in our logo'),
    'steps': [
        (T('نفهم المشكلة', 'Understand the problem'), T('نقعد وياك ونشوف شلون يمشي الشغل هسه، ووين يضيع الوقت.', 'We sit with your team, map how the work runs today and find where the time goes.')),
        (T('نسوي چارة', 'Build the fix'), T('نصمم التطبيق أو التعديل على أودو حسب شغلك بالضبط.', 'We design and build the app or customization around your exact workflow.')),
        (T('نسلّم ونتابع', 'Launch and support'), T('نشغّله وياك، ونتأكد إن فريقك مرتاح عليه.', 'We roll it out with you and stay on until your team is comfortable with it.')),
    ],
    'st_eb': T('قصتنا', 'Our story'),
    'st_h': T('من مهندس اتصالات لصانع چارات', 'From telecom engineer to fix-maker'),
    'st_p': T('چارة ما بدت كشركة. بدت من شغل يومي على أودو، ومن كل مشكلة كان لازم تنحل.', 'CHARA didn’t start as a company. It started with daily work inside Odoo, and every problem that needed solving.'),
    'line': [
        (T('هندسة اتصالات', 'Telecom engineering'), T('الأساس: أنظمة وإشارات وشبكات.', 'The foundation: systems, signals and networks.')),
        (T('IT', 'IT'), T('أول شغل، ومن هنا بدت القصة.', 'The first job, where the story began.')),
        (T('مسؤول أودو', 'Odoo administrator'), T('صار النظام مسؤوليتي.', 'The system became my responsibility.')),
        (T('إعداد وتهيئة', 'Setup & configuration'), T('تعلّمت أضبط أودو على شغل الشركة.', 'Learned to fit Odoo to how the company works.')),
        (T('تعديلات', 'Customization'), T('بديت أعدّل الموديولات حسب الحاجة.', 'Started tailoring modules to real needs.')),
        (T('تطبيقات', 'Apps'), T('هسه أبني تطبيقات توفّر الوقت وتحل المشاكل.', 'Now building apps that save time and solve problems.')),
    ],
    'fq_eb': T('أسئلة شائعة', 'FAQ'),
    'fq_h': T('قبل ما نبدي', 'Before we start'),
    'fq_p': T('ما لگيت جوابك؟ احچي ويانا مباشرة.', 'Didn’t find your answer? Just ask us.'),
    'faq': [
        (T('يا إصدارات أودو تدعمون؟', 'Which Odoo versions do you support?'),
         T('نشتغل على Odoo 17 و18 و19، بنسختي Community و Enterprise. ولكل إصدار نجهّز نسخة خاصة ونختبرها عليه، لأن التطبيق اللي يشتغل على 19 مو شرط يشتغل على 17.', 'Odoo 17, 18 and 19, on both Community and Enterprise. We prepare and test a separate build for each version, because an addon that runs on 19 won’t necessarily run on 17.')),
        (T('التعديلات راح تخرب وقت أحدّث أودو؟', 'Will customizations break when I upgrade Odoo?'),
         T('نكتب كل تعديل كموديول مستقل بدون ما نلمس كود أودو الأساسي، فالتحديث يكون أسهل وأوضح.', 'We write every change as a separate module and never edit Odoo’s core code, which keeps upgrades cleaner and more predictable.')),
        (T('شگد ياخذ المشروع؟', 'How long does a project take?'),
         T('يعتمد على حجم المشكلة. بعد أول جلسة نفهم بيها الشغل، نعطيك مدة واضحة قبل ما نبدي.', 'It depends on the problem. After a first session to understand your workflow, we give you a clear timeline before any work starts.')),
        (T('شلون تحسبون السعر؟', 'How is pricing calculated?'),
         T('حسب حجم الشغل. نرسلك عرض سعر واضح بعد ما نفهم المطلوب، وما يبدي الشغل إلا بعد موافقتك.', 'By scope. You get a clear quote once we understand what’s needed, and nothing starts until you approve it.')),
        (T('تتابعون بعد التسليم؟', 'Do you support the app after delivery?'),
         T('إي. نشغّل التطبيق وياك، ونبقى نتابع لحد ما فريقك يرتاح عليه.', 'Yes. We roll it out with you and stay on until your team is comfortable using it.')),
    ],
    'ct_h': T('عندك مشكلة بأودو؟', 'Got an Odoo problem?'),
    'ct_p': T('احچيلنا عنها، وخلي الچارة علينا.', 'Tell us about it. The fix is on us.'),
    'wa': T('واتساب', 'WhatsApp'), 'mail': T('إيميل', 'Email'),
    'f_tag': T('لكل مشكلة چارة · حلول أودو', 'A fix for every Odoo problem'),
    'f_about': T('نبني تطبيقات مخصصة ونعدّل موديولات أودو للشركات اللي تريد تختصر وقتها.', 'Custom Odoo apps and module customization for teams that want their time back.'),
    'f_site': T('الموقع', 'Site'), 'f_sv': T('الخدمات', 'Services'), 'f_ct': T('تواصل', 'Contact'),
    'f_sv_l': [T('تطبيقات مخصصة', 'Custom Odoo apps'), T('تعديلات الموديولات', 'Module customization'), T('ريلزات وموشن', 'Reels & motion'), T('مواقع ويب', 'Websites')],
    'rights': T('جميع الحقوق محفوظة.', 'All rights reserved.'),
}

HUB_EN = {'المحاسبة': 'Accounting', 'المبيعات': 'Sales', 'المخزون': 'Inventory', 'المشتريات': 'Purchase', 'التصنيع': 'Manufacturing',
          'نقطة البيع': 'Point of Sale', 'الموظفين': 'Employees', 'موقع الويب': 'Website', 'المشاريع': 'Project'}
HUB_EN_SHORT = {'Manufacturing': 'MRP', 'Point of Sale': 'POS', 'Employees': 'HR'}


def hub_svg(lang):
    s = part('hub.html')
    if lang == 'ar':
        return s
    big, small = s.split('<svg class="hr-s"', 1)
    small = '<svg class="hr-s"' + small
    for ar, en in HUB_EN.items():
        big = big.replace('>' + ar + '<', '>' + en + '<')
        small = small.replace('>' + ar + '<', '>' + HUB_EN_SHORT.get(en, en) + '<')
    big = big.replace('font-size="20"', 'font-size="17"')
    small = small.replace('font-size="16"', 'font-size="14"')
    aria_l = 'Odoo apps around the CHARA mark: ' + ', '.join(['Accounting', 'Sales', 'CRM', 'Inventory', 'Purchase', 'Manufacturing', 'Point of Sale', 'Employees', 'Website', 'Project'])
    out = big + small
    out = re.sub(r'aria-label="أقسام أودو[^"]*"', 'aria-label="' + aria_l + '"', out)
    return out


def page(lang):
    t = lambda v: v[lang]
    ar = lang == 'ar'
    other = '' if ar else '../'
    here = SITE if ar else SITE + 'en/'
    alt_href = 'en/' if ar else '../'
    brand = part('brand.html')
    if not ar:
        brand = brand.replace('aria-label="رمز چارة"', 'aria-label="CHARA mark"')
    hour = part('hour.html').replace('ستين مربع تمثل ستين دقيقة، وثلث مربع واحد منها برتقالي', t(C['hour_aria']))
    mp = part('map.html').replace('خريطة توضيحية عليها دبوس موقع الزبون', t(C['map_aria']))
    qr = part('qr.html').replace('رمز QR لموقع تجريبي ببغداد', t(C['qr_aria']))
    motion = part('motion.html').replace('مثال موشن: مربع برتقالي ينط ويتحول لشعار چارة', t(C['mo_aria']))
    og_img = SITE + ('og.png' if ar else 'og-en.png')

    def psr(p, s, r):
        return (f'<div class="psr"><div><h4><i>1</i>{t(C["p"])}</h4><p class="mut">{t(p)}</p></div>'
                f'<div><h4><i>2</i>{t(C["s"])}</h4><p class="mut">{t(s)}</p></div>'
                f'<div><h4><i>3</i>{t(C["r"])}</h4><p class="mut">{t(r)}</p></div></div>')

    nav = ''.join(f'<a href="{h}">{t(x)}</a>' for h, x in C['nav'])
    trust = ''.join(f'<li>{ICONS["check"]}<span>{t(x)}</span></li>' for x in C['trust'])
    stats = ''.join(f'<div class="stat-c rv d{i}"><span class="n">{n}</span><p>{t(x)}</p></div>' for i, (n, x) in enumerate(C['stats']))
    ticks = lambda xs: ''.join(f'<li>{t(x)}</li>' for x in xs)
    steps = ''.join(
        f'<li class="step rv d{i}"><span class="dots" aria-hidden="true">{"".join("<i class=on></i>" if k <= i else "<i></i>" for k in range(3))}</span>'
        f'<span class="sq" aria-hidden="true">{i + 1}</span><h3>{t(h)}</h3><p class="mut">{t(p)}</p></li>'
        for i, (h, p) in enumerate(C['steps']))
    line = ''.join(f'<li><b{" class=or" if i == 5 else ""}>{t(h)}</b><span class="mut">{t(p)}</span></li>' for i, (h, p) in enumerate(C['line']))
    faq = ''.join(f'<details><summary>{t(q)}</summary><p>{t(a)}</p></details>' for q, a in C['faq'])
    faq_ld = ','.join('{"@type":"Question","name":%s,"acceptedAnswer":{"@type":"Answer","text":%s}}' % (jsq(t(q)), jsq(t(a))) for q, a in C['faq'])
    navlinks = ''.join(f'<li><a href="{h}">{t(x)}</a></li>' for h, x in C['nav'])
    svlinks = ''.join(f'<li><a href="#services">{t(x)}</a></li>' for x in C['f_sv_l'])

    return f'''<!doctype html>
<html lang="{lang}" dir="{'rtl' if ar else 'ltr'}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{t(C['title'])}</title>
<meta name="description" content="{t(C['desc'])}">
<meta name="theme-color" content="#0B0B0B">
<link rel="icon" href="{other}favicon.svg" type="image/svg+xml">
<link rel="canonical" href="{here}">
<link rel="alternate" hreflang="ar" href="{SITE}">
<link rel="alternate" hreflang="en" href="{SITE}en/">
<link rel="alternate" hreflang="x-default" href="{SITE}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="CHARA TECH">
<meta property="og:locale" content="{'ar_IQ' if ar else 'en_US'}">
<meta property="og:locale:alternate" content="{'en_US' if ar else 'ar_IQ'}">
<meta property="og:title" content="{t(C['title'])}">
<meta property="og:description" content="{t(C['desc'])}">
<meta property="og:url" content="{here}">
<meta property="og:image" content="{og_img}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cairo:wght@400;700;900&amp;family=Space+Grotesk:wght@500;600&amp;display=swap">
<link rel="stylesheet" href="{other}assets/site.css?v={ver('assets/site.css')}">
<script type="application/ld+json">{{"@context":"https://schema.org","@graph":[{{"@type":"Organization","name":"CHARA TECH","url":"{SITE}","logo":"{SITE}favicon.svg","email":"{EMAIL}","telephone":"+{WA}","sameAs":[]}},{{"@type":"FAQPage","inLanguage":"{lang}","mainEntity":[{faq_ld}]}}]}}</script>
</head>
<body>
<a class="skip" href="#main">{t(C['skip'])}</a>
<div class="topbar"><div class="in nav">
<a class="brand" href="#top" aria-label="{t(C['home'])}">{brand}</a>
<nav aria-label="{t(C['nav_label'])}">{nav}</nav>
<div class="tools"><a class="lang" href="{alt_href}" hreflang="{'en' if ar else 'ar'}" lang="{'en' if ar else 'ar'}" aria-label="{t(C['lang_label'])}">{'EN' if ar else 'عربي'}</a><a class="btn" href="#contact">{t(C['talk'])}</a></div>
</div></div>

<header class="hero" id="top">
<div class="cv"><canvas data-logo3d="1" role="img" aria-label="{t(C['logo3d'])}" style="position:absolute;inset:0;width:100%;height:100%;display:block"></canvas></div>
<div class="in hero-tx">
<span class="pill"><b>{t(C['pill_b'])}</b><span>{t(C['pill'])}</span></span>
<h1 class="h1">{t(C['h1'])}</h1>
<p class="lead">{t(C['lead'])}</p>
<div class="row"><a class="btn" href="#work">{t(C['cta1'])} {ICONS['arr']}</a><a class="btn q" href="#contact">{t(C['cta2'])}</a></div>
</div>
<ul class="in trust" style="padding-inline:0">{trust}</ul>
</header>

<main id="main">
<section class="in sec" style="padding-bottom:0" aria-label="{t(C['work_eb'])}">
<div class="stats">{stats}</div>
</section>

<section id="work" class="in sec">
<div class="head rv"><div><span class="eyebrow">{t(C['work_eb'])}</span><h2 class="h2">{t(C['work_h'])}</h2></div><p class="lead mut" style="max-width:440px">{t(C['work_p'])}</p></div>

<article class="case rv">
<div class="case-top"><div><span class="tag">{t(C['c1_tag'])}</span><h3 class="h3">{t(C['c1_h'])}</h3></div><div class="kpi"><b>180×</b><span>{t(C['c1_kpi'])}</span></div></div>
<div class="stage" data-demo="quote">
<div class="conv">
<div class="paper">
<div class="hd"><span>{t(C['c1_po'])}</span><span class="lat">PO-1042</span></div>
<div class="ln"><span>{t(C['from'])}</span><b>{t(C['cust'])}</b></div>
<div class="ln"><span>{t(C['i1'])}</span><b>4</b></div>
<div class="ln"><span>{t(C['i2'])}</span><b>2</b></div>
<div class="ln"><span>{t(C['i3'])}</span><b>5</b></div>
<div class="ln"><span>{t(C['prices'])}</span><span>{t(C['needq'])}</span></div>
</div>
<div class="mid">
<div class="mut">{t(C['was'])}</div>
<div class="num" data-num="1">20</div>
<div style="font-size:22px;font-weight:700" data-unit="1">{t(C['secs'])}</div>
<svg class="arr" width="72" height="28" viewBox="0 0 72 28" fill="none" stroke="#FF6B2C" stroke-width="4" aria-hidden="true"><path d="M70 14H4M16 3L4 14l12 11"></path></svg>
</div>
<div class="paper">
<div class="hd"><span>{t(C['quote'])}</span><span class="stat" data-stat="1">{t(C['ready'])}</span></div>
<div class="ln"><span>{t(C['custl'])}</span><b class="v">{t(C['cust'])}</b></div>
<div class="ln"><span>{t(C['i1'])} × 4</span><b class="v">{t(C['p1'])}</b></div>
<div class="ln"><span>{t(C['i2'])} × 2</span><b class="v">{t(C['p2'])}</b></div>
<div class="ln"><span>{t(C['i3'])} × 5</span><b class="v">{t(C['p3'])}</b></div>
<div class="ln" style="font-size:17px"><b>{t(C['tot'])}</b><b class="v">{t(C['ptot'])}</b></div>
</div>
</div>
<div class="foot"><button type="button" class="btn" data-run="1">{t(C['run1'])}</button><span class="mut" style="font-size:15px">{t(C['demo_note'])}</span></div>
</div>
{psr(C['c1_p'], C['c1_s'], C['c1_r'])}
<div class="hour">
<div><h4 class="h3" style="font-size:22px">{t(C['hour_h'])}</h4><p class="mut" style="margin-top:8px;font-size:15px">{t(C['hour_p'])}</p></div>
{hour}
</div>
<div class="ask"><b>{t(C['c1_ask'])}</b><a class="btn" href="{wa(t(C['c1_wa']))}">{ICONS['wa'].replace('#FF6B2C', '#111')} {t(C['wa_btn'])}</a></div>
</article>

<article class="case rv">
<div class="case-top"><div><span class="tag">{t(C['c2_tag'])}</span><h3 class="h3">{t(C['c2_h'])}</h3><p class="mut">{t(C['c2_app'])} <span class="lat">Set My Location</span></p></div><div class="kpi"><b>0</b><span>{t(C['c2_kpi'])}</span></div></div>
<div class="loc" data-demo="loc">
<div class="map">
{mp}
<button type="button" class="btn" data-run="1"><span class="lat">Set My Location</span></button>
</div>
<div class="paper">
<div class="hd"><span>{t(C['inv'])}</span><span class="stat" data-stat="1">{t(C['saved'])}</span></div>
<div class="ln"><span>{t(C['lat'])}</span><b class="v lat">33.3152</b></div>
<div class="ln"><span>{t(C['lng'])}</span><b class="v lat">44.3661</b></div>
<div class="ln"><span>{t(C['link'])}</span><b class="v">{t(C['ready'])}</b></div>
<div class="v" style="display:flex;flex-wrap:wrap;align-items:center;gap:16px;padding-top:14px">{qr}<span style="flex:1 1 90px;font-weight:700">{t(C['scan'])}</span></div>
</div>
</div>
<p class="note">{t(C['map_note'])}</p>
{psr(C['c2_p'], C['c2_s'], C['c2_r'])}
<div class="ask"><b>{t(C['c2_ask'])}</b><a class="btn" href="{wa(t(C['c2_wa']))}">{ICONS['wa'].replace('#FF6B2C', '#111')} {t(C['wa_btn'])}</a></div>
</article>
</section>

<section id="services" class="in sec" style="padding-top:0">
<div class="head rv"><div><span class="eyebrow">{t(C['sv_eb'])}</span><h2 class="h2">{t(C['sv_h'])}</h2></div><p class="lead mut" style="max-width:440px">{t(C['sv_p'])}</p></div>
<div class="bento">
<div class="card b-3 rv"><div class="ico">{ICONS['app']}</div><h3 class="h3">{t(C['s1_h'])}</h3><p class="mut">{t(C['s1_p'])}</p><ul class="ticks">{ticks(C['s1_t'])}</ul></div>
<div class="card b-3 rv d1"><div class="ico">{ICONS['mod']}</div><h3 class="h3">{t(C['s2_h'])}</h3><p class="mut">{t(C['s2_p'])}</p><ul class="ticks">{ticks(C['s2_t'])}</ul></div>
<div class="card b-6 rv hub"><div><h3 class="h3">{t(C['hub_h'])}</h3><p class="mut">{t(C['hub_p'])}</p></div><div>{hub_svg(lang)}</div></div>
</div>
</section>

<section id="media" class="in sec media" style="padding-top:0">
<div class="head rv"><div><span class="eyebrow">{t(C['md_h'])}</span><h2 class="h2">{t(C['md_p'])}</h2></div></div>
<div class="show">
<div class="card rv">
<div class="reel" role="img" aria-label="{t(C['reel_aria'])}">
<div class="sc sc1"><b class="p1">{t(C['r1b'])}</b><span class="p2">{t(C['r1s'])}</span></div>
<div class="sc sc2"><span class="p1">{t(C['r2a'])}</span><b class="p2">{t(C['r2b'])}</b><span class="p3">{t(C['r2c'])}</span></div>
<div class="sc sc3">{part('reelmark.html')}<span class="p2">{t(C['r3'])}</span></div>
<div class="bar"><i></i><i></i><i></i></div>
</div>
<div><h3 class="h3">{t(C['m1_h'])}</h3><p class="mut">{t(C['m1_p'])}</p></div>
</div>
<div class="card rv d1">
{motion}
<div><h3 class="h3">{t(C['m2_h'])}</h3><p class="mut">{t(C['m2_p'])}</p></div>
</div>
<div class="card rv d2">
<div class="desk" role="img" aria-label="{t(C['web_aria'])}"><div class="win"><div class="chr"><i></i><i></i><i></i><span>{t(C['w_url'])}</span></div><div class="pgx"><b class="w1">{t(C['w_b'])}</b><span class="w2">{t(C['w_s'])}</span><em class="w3">{t(C['w_e'])}</em><div class="til"><i class="w4"></i><i class="w5"></i><i class="w6"></i></div></div></div></div>
<div><h3 class="h3">{t(C['m3_h'])}</h3><p class="mut">{t(C['m3_p'])}</p></div>
</div>
</div>
<p class="note">{t(C['md_note'])}</p>
<div class="ask"><b>{t(C['md_ask'])}</b><a class="btn" href="{wa(t(C['md_wa']))}">{ICONS['wa'].replace('#FF6B2C', '#111')} {t(C['wa_btn'])}</a></div>
</section>

<section id="process" class="in sec" style="padding-top:0">
<div class="head rv"><div><span class="eyebrow">{t(C['pr_eb'])}</span><h2 class="h2">{t(C['pr_h'])}</h2></div></div>
<ol class="steps">{steps}</ol>
</section>

<section id="story" style="background:var(--ink2);border-block:1px solid var(--line)">
<div class="in sec story">
<div class="rv" style="display:flex;flex-direction:column;gap:14px;position:sticky;top:120px"><span class="eyebrow">{t(C['st_eb'])}</span><h2 class="h2">{t(C['st_h'])}</h2><p class="lead mut">{t(C['st_p'])}</p></div>
<ol class="line rv d1">{line}</ol>
</div>
</section>

<section id="faq" class="in sec faq">
<div class="rv" style="display:flex;flex-direction:column;gap:14px"><span class="eyebrow">{t(C['fq_eb'])}</span><h2 class="h2">{t(C['fq_h'])}</h2><p class="lead mut">{t(C['fq_p'])}</p></div>
<div class="rv d1">{faq}</div>
</section>
</main>

<section id="contact" class="in" style="padding-bottom:24px">
<div class="talk rv">
<div><h2 class="h2">{t(C['ct_h'])}</h2><p>{t(C['ct_p'])}</p></div>
<div class="links">
<a href="https://wa.me/{WA}"><span>{ICONS['wa']}{t(C['wa'])}</span><span class="lat">+964 782 447 0534</span></a>
<a href="mailto:{EMAIL}"><span>{ICONS['mail']}{t(C['mail'])}</span><span class="lat">{EMAIL}</span></a>
</div>
</div>
</section>

<footer class="in site-foot">
<div class="fgrid">
<div style="display:flex;flex-direction:column;gap:16px;max-width:340px"><a class="brand" href="#top" aria-label="{t(C['home'])}">{brand}</a><p class="mut" style="font-size:15px">{t(C['f_about'])}</p></div>
<div><h4>{t(C['f_site'])}</h4><ul>{navlinks}</ul></div>
<div><h4>{t(C['f_sv'])}</h4><ul>{svlinks}</ul></div>
<div><h4>{t(C['f_ct'])}</h4><ul><li><a href="https://wa.me/{WA}">{t(C['wa'])}</a></li><li><a href="mailto:{EMAIL}">{t(C['mail'])}</a></li><li><a href="{alt_href}" lang="{'en' if ar else 'ar'}">{'English' if ar else 'العربية'}</a></li></ul></div>
</div>
<div class="fbot"><span>© <span data-year class="lat">2026</span> CHARA TECH. {t(C['rights'])}</span><span>{t(C['f_tag'])}</span></div>
</footer>

<script src="https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js" integrity="sha384-CI3ELBVUz9XQO+97x6nwMDPosPR5XvsxW2ua7N1Xeygeh1IxtgqtCkGfQY9WWdHu" crossorigin="anonymous"></script>
<script src="{other}assets/site.js?v={ver('assets/site.js')}"></script>
</body>
</html>
'''


def jsq(s):
    import json
    return json.dumps(re.sub(r'<[^>]+>', '', s), ensure_ascii=False)


if __name__ == '__main__':
    with open(os.path.join(ROOT, 'index.html'), 'w', encoding='utf-8') as f:
        f.write(page('ar'))
    os.makedirs(os.path.join(ROOT, 'en'), exist_ok=True)
    with open(os.path.join(ROOT, 'en', 'index.html'), 'w', encoding='utf-8') as f:
        f.write(page('en'))
    print('built index.html and en/index.html')
