"""Builds the static mohyyasser.com site into /home/user/mysite.
Add a project = add an entry to PROJECTS and drop its photos in assets/img as <img>-NN.jpg."""
import os, html

import pathlib
OUT = str(pathlib.Path(__file__).resolve().parent.parent)
WA = 'https://wa.me/201018016072'
WA_TXT = '010 180 160 72'
IMG = OUT + '/assets/img/'

# Newest first: add every new project at the top, so it comes first in Selected work and All projects.
# compare = site photo against planned finish: 'slide' pairs get a drag slider (the first one leads the page),
# 'inset' pairs show the finish large with the site photo in the corner. Photos: <img>-NN.jpg and <img>-site-NN.jpg.
# 'plain' shows the photo alone, with no site photo. site = (image, caption) adds one wide site photo at the end. heading, hint and note change the wording around the photos.
# album = [(NN, 'half', 'third' or 'wide', caption)] shows the gallery uncropped with captions, for drawings and wide renders. label replaces the category word.
# text = (heading, [paragraphs]) adds the project story under the facts. facts = [(label, value)] adds extra facts. album_heading and note change the gallery title and add a line under it.
PROJECTS = [
  dict(slug='the-red-thread', img='redthread', cat='apartments', label='Apartment', name='The Red Thread', place='Economical apartment',
       kind='Apartment', compound='', year='2026', scope='Concept design', cover='16/9',
       facts=[('Area', 'About 108 m² net'), ('Bedrooms', '2, one as a study'), ('Planned materials', 'Paint, local ceramic, wood-look boards, local fabric')],
       cta=('Working with a set budget?', 'ابعتلنا مسقط شقتك على واتساب.'),
       ar='الخيط الأحمر. الاقتصادي مش لازم يبقى وحش. شقة متصممة عشان تتنفذ بخامات اقتصادية، واللي عامل شكلها اللون والفكرة. خط أحمر واحد ماشي على نفس الارتفاع في كل الغرف.',
       text=('Economical does not have to look it.', [
         'A home on a tight budget usually ends up white and beige, because those feel like the safe choice. The Red Thread starts from another place: colour.',
         'One red line runs through the whole apartment, 1.10 metres above the floor. In the entrance it holds the bags. In the living room it closes the wall panels. In the bathroom it is where the tile stops and the paint begins.',
         'Everything around it is meant for simple, local materials: plain ceramic laid in a pattern, painted timber trims, wood-look boards, and a headboard any good upholsterer can make.',
         'What makes the rooms is where the colour goes, not what the material costs.']),
       album_heading='One line, room by room',
       note='Concept project, not built. 3D renders of our design.',
       album=[('01', 'half', 'Living room'), ('02', 'half', 'Dining, open to the kitchen'), ('03', 'half', 'Kitchen'), ('04', 'half', 'Entrance'), ('05', 'wide', 'The whole apartment'),
              ('06', 'half', 'Bedroom'), ('07', 'half', 'Behind the bed'), ('08', 'half', 'Bathroom'), ('09', 'half', 'Study and guest room')]),
  dict(slug='apartment-sheikh-zayed', img='zayed', cat='apartments', name='Apartment in travertine and walnut', place='Sheikh Zayed, Egypt',
       kind='Apartment', compound='Sheikh Zayed, Egypt', year='2026', scope='Interior design', cover='16/10',
       facts=[('Area', 'About 154 m² net'), ('Bedrooms', '2, with a master suite'), ('Materials', 'Travertine, walnut, smoked glass')],
       ar='تصميم داخلي لشقة في الشيخ زايد: ترافرتين فاتح، خشب جوز غامق، وإضاءة مخفية دافية. الريسبشن مفتوح على السفرة والمطبخ، والماستر بدريسنج وحمام خاص.',
       album_heading='Room by room',
       note='3D renders of our design.',
       album=[('01', 'wide', 'Living room, travertine TV wall'), ('02', 'half', 'Dining'), ('03', 'half', 'Kitchen'),
              ('04', 'third', 'Kitchen island'), ('05', 'third', 'Entrance'), ('06', 'third', 'Corridor'),
              ('07', 'wide', 'Master bedroom'), ('08', 'half', 'Walnut wall behind the bed'), ('09', 'half', 'Master bathroom'),
              ('10', 'half', 'Master bedroom, towards the dressing room'), ('11', 'half', 'Second bedroom')]),
  dict(slug='beit-el-ezwa', img='ezwa', cat='villas', label='Family house', name='Beit El Ezwa', place='Family house, Cairo',
       kind='Family house', compound='Cairo', year='2026', scope='Concept design', cover='16/9',
       facts=[('Site', '300 m²'), ('Floor area', 'About 1,020 m², 5 levels'), ('Day one', 'Frame, stair, court and ground floor'), ('Year twenty', '5 homes filled, 3 bays open'), ('Structure', 'Concrete frame, 4.75 m bays'), ('Materials', 'Board-marked concrete, red brick, bronze, terrazzo')],
       cta=('Building for your family?', 'ابعتلنا مكان الأرض ومساحتها على واتساب.'),
       ar='بيت العزوة. الهيكل بيتبني مرة واحدة، والعيلة بتكمّله على عشرين سنة. كل جوازة، بيت جديد بيتقفل بالطوب. ولحد ما ييجي دوره، الدور الفاضي جنينة وغسيل وكورة.',
       text=('Built once. Filled over twenty years.', [
         'Many families in Cairo build one floor and leave steel bars standing on the roof for the day a child marries. The bars rust, and the house looks unfinished for years.',
         'Beit El Ezwa, the house of kin, makes the waiting part of the design. The full concrete frame is built once, on day one, with its foundations, stair and services ready. The family then fills it over twenty years. With each marriage, one more home is closed in its own red brick.',
         'The empty floors are never wasted. They are gardens, a place to dry clothes and a place to play. The bays above the entrance always stay open, so light and air reach a planted court at the centre.',
         'By year twenty, five homes are lived in and three bays are still open. The house is never finished, and never looks unfinished.']),
       album_heading='Life while it waits',
       note='Concept project, not built. Images developed from our 3D model of the building and finished with AI.',
       album=[('01', 'half', 'The street at dusk'), ('02', 'half', 'Laundry day'), ('03', 'half', 'The way in'), ('04', 'half', 'Football upstairs'), ('05', 'wide', 'Her garden'),
              ('06', 'half', 'The corner'), ('07', 'half', 'The shop window'), ('08', 'half', 'The court'), ('09', 'half', 'Year twenty')]),
  dict(slug='dar-el-nas', img='darelnas', cat='commercial', label='Community hall', name='Dar El Nas', place='Community hall, Cairo',
       kind='Community hall', compound='Cairo', year='2026', scope='Concept design', cover='16/9',
       facts=[('Site', '2,683 m²'), ('Main hall', '602 m²'), ('Capacity', '300 wedding guests'), ('Structure', 'Steel, 22 m clear span'), ('Facade', '80 brick fins'), ('Materials', 'Brick, lime plaster, timber, terrazzo')],
       cta=('Have a building in mind?', 'ابعتلنا فكرة المشروع ومكانه على واتساب.'),
       ar='دار الناس. الناس بتيجي في الفرح، ونفس الناس بتيجي في العزا. فعملنا لهم دار واحدة، ببابين.',
       text=('One house, two doors.', [
         'In Cairo, one neighbourhood hall often holds a wedding one night and a farewell the next. Dar El Nas, the people’s house, gives each its own way in.',
         'To the north, an open court leads to a tall wall of glass. To the south, a plain opening in a brick wall leads to a garden and still water. A single roof joins them, low over the garden and rising towards the court.',
         'Along the street stand eighty brick fins. Each one turns slightly more than the last. The wall begins closed and ends open.',
         'The hall between them has no columns. It belongs to neither occasion, and is ready for both.']),
       album_heading='A day at the house',
       note='Concept project, not built. Images developed from our 3D model of the building and finished with AI.',
       album=[('01', 'half', 'The dance circle'), ('02', 'half', 'The hall from the street'), ('03', 'half', 'Light through the fins'), ('04', 'half', 'Flowers before the wedding'),
              ('05', 'half', 'The quiet door'), ('06', 'half', 'Guests in the court'), ('07', 'half', 'Garden and still water'), ('08', 'half', 'The kitchen door'), ('09', 'wide', 'The hall, ready')]),
  dict(slug='rebuild-and-rise-institute', img='rise', cat='commercial', label='Public building', name='Rebuild and Rise Institute', place='Rehabilitation and training institute',
       kind='Institute', compound='', year='2018', scope='Concept design', cover='16/9',
       cta=('Have a building in mind?', 'ابعتلنا فكرة المشروع ومكانه على واتساب.'),
       ar='تصميم معماري لمعهد بيدي الناس فرصة تانية وبداية جديدة: ورش، فصول، قاعة معارض ومسرح مفتوح حوالين حوش أخضر. شكل المبنى مستوحى من رحلة الرجوع للمجتمع، خطوة بخطوة.',
       album=[('02', 'wide', 'Green wall facade'), ('03', 'half', 'Between the two buildings'), ('04', 'half', 'Folded roof'),
              ('05', 'half', 'Roof, structure and floors, layer by layer'), ('06', 'half', 'Green wall detail'),
              ('07', 'half', 'Right and back elevations'), ('08', 'half', 'Front and left elevations'), ('09', 'wide', 'Sections')]),
  dict(slug='apartment-grey-porcelain', img='grey', cat='apartments', name='Apartment in white and grey', place='New Cairo',
       kind='Apartment', compound='New Cairo', year='2026', scope='Finishing', phase='Paint, ceilings and floors', status='Paint and floors done',
       ar='شقة في القاهرة الجديدة خلصنا فيها الدهانات والأسقف والأرضيات: حوائط بيضا، سقف جبس بفاصل ظل، وبورسلين رمادي.',
       heading='More of the apartment', hint='',
       note='AI-assisted retouches of our own site photos. The floor was covered for protection, so its tile is shown indicatively.',
       compare=[('01', 'plain', 'Reception and balcony'), ('02', 'plain', 'Reception and corridor'), ('03', 'plain', 'Entrance')],
       site=('grey-site', 'The same rooms on site, before the clean-up')),
  dict(slug='apartment-phase-one', img='phase1', cat='apartments', name='Apartment in progress', place='Phase one',
       kind='Apartment', compound='', year='2026', scope='Finishing', phase='Phase one', status='Under construction',
       ar='مشروع تحت التنفيذ: تصور لشكل المرحلة الأولى. اسحب الخط على الصورة وشوف المكان دلوقتي وشكله بعد الدهان والأرضيات.',
       compare=[('01', 'slide', 'Glass block wall and arch'), ('02', 'slide', 'Arched room'),
                ('03', 'slide', 'Rounded wall recess'), ('04', 'slide', 'Bathroom'),
                ('05', 'inset', 'Reception'), ('06', 'inset', 'Corridor arch')]),
  dict(slug='commercial-mall-makkah', img='mall', cat='commercial', name='Commercial mall', place='Makkah, Saudi Arabia',
       kind='Commercial mall', compound='Makkah, Saudi Arabia', year='2026', scope='Design proposal',
       cta=('Have a commercial project?', 'ابعتلنا فكرة المشروع ومكانه على واتساب.'),
       ar='مقترح تصميمي لمول تجاري في مكة المكرمة: خطوط منحنية، واجهات زجاج، رواق مظلل، وإضاءة ترسم المبنى بالليل.'),
  dict(slug='twin-house-hyde-park', img='twin', cat='villas', name='Twin House', place='Mountain View Hyde Park, New Cairo',
       kind='Twin house (villa)', compound='Mountain View Hyde Park', year='2024', scope='Turnkey finishing',
       ar='تشطيب متكامل لتوين هاوس في ماونتن فيو هايد بارك، من المحارة حتى آخر وحدة إضاءة: رخام، خشب، حمامات كاملة، وسلم رخام أسود.',
       before=('twin-before-01', 'twin-05', 'The stair during works and finished in black marble.')),
  dict(slug='apartment-new-cairo', img='apt1', cat='apartments', name='Residential Apartment', place='New Cairo',
       kind='Apartment', compound='New Cairo', year='2026', scope='Interior design',
       ar='تصميم داخلي لشقة سكنية في القاهرة الجديدة: رخام فاتح، خشب بإضاءة مخفية، ومكتبة بإطار أسود.'),
  dict(slug='apartment-new-cairo-2', img='apt2', cat='apartments', name='Residential Apartment II', place='New Cairo',
       kind='Apartment', compound='New Cairo', year='2026', scope='Interior design',
       ar='تصميم داخلي هادئ بخطوط منحنية وأقواس، وحمام بإضاءة دافئة.'),
  dict(slug='villa-el-alamein', img='villa', cat='villas', name='Residential Villa', place='El Alamein',
       kind='Villa', compound='El Alamein', year='2022', scope='Exterior design',
       ar='تصميم واجهات فيلا سكنية في العلمين: خطوط أفقية، خشب، ومظلات خرسانية.'),
  dict(slug='anwaar-residence', img='anwaar', cat='construction', name='ANWAAR Residence', place='North Coast',
       kind='Residential development', compound='North Coast', year='2026', scope='Real estate development concept',
       ar='فكرة تطوير عقاري لمشروع سكني في الساحل الشمالي: الهوية، الموقع، والمباني.'),
  dict(slug='coffee-shop-d5', img='cafe', cat='commercial', name='Coffee shop', place='D5, Cairo',
       kind='Coffee shop', compound='D5, Cairo', year='2026', scope='Interior design',
       ar='تصميم كافيه بلون واحد دافئ من الأرضية للسقف، ورفوف بإضاءة مخفية.'),
  dict(slug='piramis-restaurant-budapest', img='resto', cat='commercial', name='Piramis restaurant', place='Budapest, Hungary',
       kind='Restaurant', compound='Budapest, Hungary', year='2021', scope='Design and fit-out',
       ar='تصميم وتنفيذ مطعم في بودابست، المجر.'),
  dict(slug='barber-shop-kuala-lumpur', img='barber', cat='commercial', name='Barber shop', place='Kuala Lumpur, Malaysia',
       kind='Barber shop', compound='Kuala Lumpur, Malaysia', year='2020', scope='Interior design',
       ar='تصميم صالون حلاقة في كوالالمبور، ماليزيا.'),
]

# Services: (image in assets/img/svc, English, Arabic, group, short Arabic description)
SERVICES = [
  ('01-finish', 'Turnkey finishing', 'تشطيب كامل', 'Full finishing', 'تشطيب متكامل من الاستلام على الطوب حتى التسليم بالمفتاح.'),
  ('02-item', 'Separate items', 'تشطيب بنود منفصلة', 'Full finishing', 'خد البند اللي محتاجه بس، من غير باكدج تشطيب كامل.'),
  ('03-design', 'Interior design and 3D', 'تصميم داخلي و 3D', 'Design', 'تصميم كل مساحة مع صور 3D واقعية قبل التنفيذ.'),
  ('04-plan', 'Floor plan study', 'دراسة المخطط', 'Design', 'دراسة وتعديل المخطط عشان كل متر يتستغل صح.'),
  ('05-gypsum', 'Gypsum board', 'جبس بورد', 'Finishing', 'أسقف وديكورات جبس بورد بإضاءة مخفية.'),
  ('06-paint', 'Paint and textures', 'دهانات', 'Finishing', 'دهانات وتشطيبات حوائط بخامات معتمدة.'),
  ('07-floor', 'Flooring', 'أرضيات', 'Finishing', 'رخام، بورسلين، باركيه، وتركيب بمناسيب مظبوطة.'),
  ('08-bath', 'Bathrooms', 'حمامات كاملة', 'Finishing', 'حمامات كاملة من التأسيس للأطقم والإكسسوارات.'),
  ('09-elec', 'Electrical works', 'أعمال الكهرباء', 'Electrical and smart', 'تأسيس وتشطيب كهرباء بالكامل، من الشقة للقصر.'),
  ('10-smart', 'KNX and smart home', 'KNX و Smart Home', 'Electrical and smart', 'تحكم كامل KNX، سينات إضاءة، كاميرات، إنتركم، شبكات وصوت.'),
  ('11-light', 'Lighting design', 'تصميم وتنفيذ الإضاءة', 'Electrical and smart', 'تصميم إضاءة لكل مساحة وتنفيذها.'),
  ('12-plumb', 'Plumbing', 'تأسيس السباكة', 'Plumbing, insulation and AC', 'تأسيس سباكة وصرف وتغذية بخامات مضمونة.'),
  ('13-insul', 'Waterproofing and insulation', 'العزل المائي والحراري', 'Plumbing, insulation and AC', 'عزل مائي وحراري للحمامات والمطابخ والأسطح.'),
  ('14-aircon', 'AC and ventilation', 'التكييف والتهوية', 'Plumbing, insulation and AC', 'تكييف وتهوية وشفاطات وتدفئة.'),
  ('15-kitchen', 'Kitchens', 'مطابخ', 'Kitchens and dressing', 'تصميم وتنفيذ مطابخ على المقاس.'),
  ('16-dressing', 'Dressing rooms', 'دريسنج روم', 'Kitchens and dressing', 'دريسنج روم على المقاس بإضاءة داخلية.'),
  ('17-pool', 'Swimming pools', 'حمامات سباحة', 'Outdoor and furniture', 'تنفيذ حمامات سباحة من الحفر حتى الموزاييك.'),
  ('18-windows', 'Aluminium and UPVC', 'ألوميتال و UPVC', 'Outdoor and furniture', 'شبابيك وأبواب ألوميتال و UPVC.'),
  ('19-mobjects', 'Furniture by Mobjects', 'فرش من Mobjects', 'Outdoor and furniture', 'فرش وقطع ديكور من Mobjects.'),
]
# Investment opportunities, on their own page (/opportunities/) with one small line on the home page.
# size or price left '' shows "عند الطلب". Never add the owner's name or the exact address.
# photo = image name in assets/img. concept=True keeps it small and muted and marks it as our render, not the real place; drop it once a real photo is in.
# sold=True marks it as sold and removes its button.
OPPS = [
  dict(ref='MY-01', name='أرض بالساحل الشمالي', size='', price='', photo='opp-sahel', concept=True, scope='التصميم والبناء'),
  dict(ref='MY-02', name='أرض بمدينة ٦ أكتوبر', size='٦٠٠ متر', price='', photo='opp-october', concept=True, scope='التصميم والبناء'),
  dict(ref='MY-03', name='شقة دوبلكس بمدينة ٦ أكتوبر', size='', price='', photo='opp-duplex', concept=True, scope='التصميم والتشطيب'),
  dict(ref='MY-04', name='مول تجاري بمدينة بنها', size='', price='', photo='opp-mall', concept=True, scope='التصميم والتجهيز'),
]
SEPARATE_ITEMS = ['تأسيس الكهرباء', 'تأسيس السباكة', 'شفاطات وتهوية', 'العزل المائي والحراري', 'التدفئة', 'جبس بورد', 'دهانات', 'أرضيات', 'حمامات', 'إضاءة', 'Smart Home', 'تكييف', 'مطابخ', 'دريسنج', 'ألوميتال و UPVC']
DESIGN_ITEMS = ['المطبخ', 'الدريسنج روم', 'أسقف الجبس بورد', 'بيوت النور والإضاءة المخفية', 'الحمامات', 'الريسبشن والمعيشة', 'غرف النوم', 'غرف الأطفال', 'تصميم الإضاءة', 'الواجهات', 'اللاندسكيب والحدائق', 'تعديل المخطط']
VIDEOS = ['site-05', 'site-01', 'site-02', 'site-03', 'site-04']  # assets/video/<name>.mp4 + .jpg poster, newest first

def videos_section(root):
    v = ''.join(f'<video autoplay muted loop playsinline disablepictureinpicture disableremoteplayback preload="auto" poster="{root}assets/video/{n}.jpg"><source src="{root}assets/video/{n}.mp4" type="video/mp4"></video>' for n in VIDEOS)
    return f'''<section class="wrap sec" id="site">
  <div class="row between"><h2>Latest from site</h2><p class="ar" style="margin:0">لقطات من مواقع شغالين فيها دلوقتي.</p></div>
  <div class="vids">{v}</div>
</section>'''

CATS = [('all', 'All'), ('apartments', 'Apartments'), ('villas', 'Villas'), ('construction', 'Construction'), ('commercial', 'Commercial')]
CAT_LABEL = dict(CATS)
e = html.escape

def imgs(p):
    return sorted(f[:-4] for f in os.listdir(IMG) if f.startswith(p['img'] + '-') and f[len(p['img']) + 1:-4].isdigit())

def meta(p):
    one = dict(apartments='Apartment', villas='Villa', construction='Construction', commercial='Commercial')
    return ' · '.join(x for x in [p.get('label') or one[p['cat']], p['scope'], p['year']] if x)

def wa(text):
    import urllib.parse
    return WA + '?text=' + urllib.parse.quote(text)

def svc_card(sv, root):
    img, en, ar, grp, desc = sv
    return f'''<a class="svc-card" href="{wa('السلام عليكم، محتاج استفسار عن: ' + ar)}">
  <img src="{root}assets/img/svc/{img}.jpg" alt="{e(en)}" loading="lazy">
  <div class="mono">{e(grp)}</div>
  <div class="ct">{e(en)}</div>
  <p class="ar">{e(desc)}</p>
</a>'''

def opp_row(o, root):
    ask = 'عند الطلب'
    cap = '<figcaption>تصور مبدئي</figcaption>' if o.get('concept') else ''
    alt = o['name'] + ('، تصور مبدئي' if cap else '')
    end = '<span class="sold">تم البيع</span>' if o.get('sold') else f'<a class="btn light" href="{wa("السلام عليكم، أرغب في تفاصيل الفرصة " + o["ref"] + ": " + o["name"])}">طلب التفاصيل</a>'
    return f'''<article class="opp{' sketch' if cap else ''}">
  <div class="t"><span class="ref" dir="ltr">{o['ref']}</span><h2>{e(o['name'])}</h2><p>نتولى {e(o['scope'])}</p></div>
  <dl><div><dt>المساحة</dt><dd>{e(o['size'] or ask)}</dd></div><div><dt>السعر</dt><dd>{e(o['price'] or ask)}</dd></div></dl>
  <figure><img src="{root}assets/img/{o['photo']}.jpg" alt="{e(alt)}" loading="lazy">{cap}</figure>
  {end}
</article>'''

def opps_page():
    steps = [('التفاصيل', 'نرسل لك بيانات الفرصة وموقعها عند الطلب.'), ('الدراسة', 'نعاين الموقع ونقدم دراسة مبدئية للتصميم والتكلفة.'), ('التنفيذ', 'بعد الشراء نتولى التصميم والتنفيذ حتى التسليم.')]
    body = f'''
<main class="opps" lang="ar" dir="rtl">
<section class="wrap opps-top">
  <h1>فرص استثمارية</h1>
  <div><p class="intro">أراضٍ ووحدات مختارة، معروضة من أصحابها مباشرة، مع دراسة مبدئية للتصميم والتكلفة عند الطلب.</p>
  <p class="range"><span>قيمة الفرص</span><b>من ٥ إلى ٥٠ مليون جنيه</b></p></div>
</section>
<section class="wrap opp-list">{''.join(opp_row(o, '../') for o in OPPS)}</section>
<section class="wrap opp-steps"><h2>من الفرصة إلى التسليم</h2><ol>{''.join(f'<li><b>{a}</b><p>{b}</p></li>' for a, b in steps)}</ol></section>
<section class="wrap opp-own"><h2>لديك أرض أو وحدة وتريد دراستها؟</h2><a class="btn light" href="{wa('السلام عليكم، لدي أرض أو وحدة وأرغب في دراسة مبدئية لها')}">تواصل عبر واتساب</a></section>
<p class="wrap fine">{'الصور تصورات مبدئية من تصميمنا، وليست صورًا للعقار نفسه. ' if any(o.get('concept') for o in OPPS) else ''}البيانات مقدمة من أصحاب العقارات، وننصح بمراجعة المستندات مع محامٍ قبل دفع أي مبلغ.</p>
</main>'''
    return page('فرص استثمارية | Mohy Yasser Developments', 'أراضٍ ووحدات مختارة، مع دراسة مبدئية للتصميم والبناء والتشطيب.', body, '../', dark_header=True)

def opps_line():
    return '''<section class="wrap opp-line" lang="ar" dir="rtl">
  <a class="gold" href="opportunities/">فرص استثمارية</a><p>أراضٍ ووحدات مختارة، مع دراسة مبدئية للتصميم والتكلفة.</p>
</section>'''

def design_band(root):
    chips = ''.join(f'<a href="{wa("السلام عليكم، محتاج تصميم " + x)}">{e(x)}</a>' for x in DESIGN_ITEMS)
    return f'''<section class="dsn">
  <div class="wrap sec split center">
    <div class="grow1">
      <div class="mono">Design</div>
      <h2>The whole unit, or one space.</h2>
      <p class="ar">بنصمم الوحدة كاملة من المخطط لآخر تفصيلة، ومعاها صور 3D واقعية قبل التنفيذ. ولو محتاج تصميم جزء واحد بس، بنصممه لوحده كخدمة منفصلة: مطبخ، أو دريسنج روم، أو سقف جبس بورد، أو بيوت نور وإضاءة مخفية، أو أي مساحة تانية.</p>
      <div class="items"><a class="all" href="{wa('السلام عليكم، محتاج تصميم الوحدة كاملة')}">تصميم الوحدة كاملة</a>{chips}</div>
      <a class="btn darkb" href="{wa('السلام عليكم، محتاج تصميم')}">Ask about a design on WhatsApp</a>
    </div>
    <img src="{root}assets/img/svc/03-design.jpg" alt="Interior design and 3D" class="sep-img">
  </div>
</section>'''

def separate_band(root):
    chips = ''.join(f'<span>{e(x)}</span>' for x in SEPARATE_ITEMS)
    return f'''<section class="sep">
  <div class="wrap sec split center">
    <img src="{root}assets/img/svc/02-item.jpg" alt="Separate-item finishing" class="sep-img">
    <div class="grow1">
      <div class="mono">Separate-item finishing</div>
      <h2>Take only the item you need.</h2>
      <p class="ar">خدمة التشطيب المنفصل: كل بند بيتباع كخدمة لوحده. لو محتاج تأسيس كهرباء بس، أو سباكة، أو عزل، أو شفاطات، أو تدفئة، نعمله لوحده بنفس فريقنا ونفس الجودة، من غير ما تاخد باكدج تشطيب كامل.</p>
      <div class="items">{chips}</div>
      <a class="btn darkb" href="{wa('السلام عليكم، محتاج بند منفصل في التشطيب')}">Ask about one item on WhatsApp</a>
    </div>
  </div>
</section>'''

def services_page():
    groups = []
    for g in dict.fromkeys(sv[3] for sv in SERVICES):
        cards = ''.join(svc_card(sv, '../') for sv in SERVICES if sv[3] == g)
        groups.append(f'<h2 class="grp">{e(g)}</h2><div class="svc-grid">{cards}</div>')
    body = f'''
<section class="wrap sec">
  <h1>Services</h1>
  <p class="ar lead">كل البنود اللي بنعملها، من التصميم والمخطط لحد آخر قطعة فرش. دوس على أي خدمة وابعتلنا على واتساب.</p>
</section>
{design_band('../')}
{separate_band('../')}
<section class="wrap sec">{''.join(groups)}</section>
<section class="dark"><div class="wrap sec row between"><h2>Not sure what you need?</h2><a class="btn light" href="{WA}">WhatsApp {WA_TXT}</a></div></section>'''
    return page('Services | Mohy Yasser Developments', 'Every service MY Developments offers: turnkey or separate-item finishing, design, electrical and KNX smart home, plumbing, insulation, AC, kitchens, dressing rooms, pools, aluminium and UPVC.', body, '../')

def share(p):
    """Picture shown when a project link is sent: assets/img/share/<img>.jpg (1200x630) if it is there, else the cover."""
    f = f"share/{p['img']}.jpg"
    return f if os.path.exists(IMG + f) else imgs(p)[0] + '.jpg'

def page(title, desc, body, root, dark_header=False, image='hero.jpg'):
    logo = 'logo-white.png' if dark_header else 'logo-dark.png'
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:image" content="https://mohyyasser.com/assets/img/{image}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{root}assets/img/logo-dark.png">
<link rel="stylesheet" href="{root}assets/style.css">
</head>
<body>
<header class="top{' over' if dark_header else ''}">
  <a href="{root}"><img src="{root}assets/img/{logo}" alt="Mohy Yasser Developments" class="logo"></a>
  <nav>
    <a href="{root}projects/">Projects</a><a href="{root}services/">Services</a><a href="{root}#about">About</a><a href="{root}#contact">Contact</a>
    <a class="pill" href="{WA}">WhatsApp {WA_TXT}</a>
  </nav>
</header>
{body}
<footer>
  <div class="wrap row">
    <img src="{root}assets/img/logo-white.png" alt="Mohy Yasser Developments" class="logo">
    <div class="row gap"><span>mohyyasser.com</span><a href="https://www.instagram.com/my_developments">Instagram @my_developments</a><a href="{WA}">+20 101 801 6072</a></div>
  </div>
</footer>
<a class="wa-float" href="{WA}" aria-label="WhatsApp {WA_TXT}"><svg viewBox="0 0 24 24" width="28" height="28" aria-hidden="true"><path fill="currentColor" d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm0 18.2a8.2 8.2 0 0 1-4.2-1.1l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8s-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.3-.4.2-.4.7-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.7 11.8 11.8 0 0 0 4.5 4c1.7.7 2.3.8 3.2.6a2.7 2.7 0 0 0 1.8-1.2 2.2 2.2 0 0 0 .2-1.3c-.1-.1-.3-.2-.5-.3z"/></svg></a>
</body>
</html>
'''

def status(p):
    return f'<span class="tag l">{e(p["status"])}</span>' if p.get('status') else ''

NOTE = 'Planned finish images are AI-assisted visualisations made from our own site photos. Lighting and final finishes may differ. We will replace them with real photos when this phase is done.'

def compare(p, c, root, lazy=True):
    n, mode, cap = c
    done, site = f"{root}assets/img/{p['img']}-{n}.jpg", f"{root}assets/img/{p['img']}-site-{n}.jpg"
    lz = ' loading="lazy"' if lazy else ''
    if mode == 'plain':
        return f'<figure class="cmp"><div class="inset"><img src="{done}" alt="{e(cap)}"{lz}></div><figcaption>{e(cap)}</figcaption></figure>'
    if mode == 'slide':
        return f'''<figure class="cmp"><div class="slide">
  <img src="{done}" alt="{e(cap)}, planned finish"{lz} draggable="false">
  <img class="s" src="{site}" alt="{e(cap)}, on site now"{lz} draggable="false">
  <span class="tag l">On site now</span><span class="tag r">Planned finish</span><i></i>
  <input type="range" min="0" max="100" value="50" aria-label="{e(cap)}: compare the site now with the planned finish">
</div><figcaption>{e(cap)}</figcaption></figure>'''
    return f'''<figure class="cmp"><div class="inset">
  <img src="{done}" alt="{e(cap)}, planned finish"{lz}>
  <span class="tag r">Planned finish</span>
  <button type="button" aria-expanded="false" aria-label="{e(cap)}: show the site now"><img src="{site}" alt=""{lz}><span class="tag l">On site now</span></button>
</div><figcaption>{e(cap)}</figcaption></figure>'''

COMPARE_JS = '''<script>
document.querySelectorAll('.slide').forEach(box => {
  const input = box.querySelector('input');
  const set = v => { v = Math.max(0, Math.min(100, v)); input.value = v; box.style.setProperty('--p', v + '%'); };
  const at = ev => { const r = box.getBoundingClientRect(); set((ev.clientX - r.left) / r.width * 100); };
  input.addEventListener('input', () => set(+input.value));
  box.addEventListener('pointerdown', ev => { if (ev.button) return; box.setPointerCapture(ev.pointerId); if (ev.pointerType === 'mouse') at(ev); });
  box.addEventListener('pointermove', ev => { if (box.hasPointerCapture(ev.pointerId)) at(ev); });
});
document.querySelectorAll('.inset button').forEach(b => b.addEventListener('click', () => b.setAttribute('aria-expanded', b.classList.toggle('open'))));
</script>'''

def compare_page(p, facts, root):
    first, rest = p['compare'][0], p['compare'][1:]
    site = ''
    if p.get('site'):
        img, cap = p['site']
        site = f'<figure class="cmp wide"><a href="{root}assets/img/{img}.jpg"><img src="{root}assets/img/{img}.jpg" alt="{e(cap)}" loading="lazy"></a><figcaption>{e(cap)}</figcaption></figure>'
    return f'''
<section class="wrap sec0">
  <a class="mono" href="{root}projects/">← All projects</a>
  <div class="lead2">
    {compare(p, first, root, lazy=False)}
    <div>
      <span class="tag st">{e(p['status'])}</span>
      <h1>{e(p['name'])}<span class="sub">{e(p['place'])}</span></h1>
      <p class="ar lead">{e(p['ar'])}</p>
      <div class="facts">{facts}</div>
      <p class="muted note">{e(p.get("note", NOTE))}</p>
    </div>
  </div>
</section>
<section class="wrap sec">
  <div class="row between"><h2>{e(p.get("heading", "Now and next"))}</h2><p class="muted">{e(p.get("hint", "Drag to compare, or tap the small photo."))}</p></div>
  <div class="cmps">{''.join(compare(p, c, root) for c in rest)}</div>{site}
</section>
{COMPARE_JS}'''

def card(p, root):
    cover = imgs(p)[0]
    return f'''<a class="card" href="{root}projects/{p['slug']}/" data-cat="{p['cat']}">
  <div class="ci"><img src="{root}assets/img/{cover}.jpg" alt="{e(p['name'])}" loading="lazy">{status(p)}</div>
  <div class="mono">{e(meta(p))}</div>
  <div class="ct">{e(p['name'])}</div>
  <div class="cp">{e(p['place'])}</div>
</a>'''

def home():
    feat = PROJECTS[:6]  # Selected work: the six newest, two rows of three
    body = f'''
<section class="hero">
  <div class="hero-grid">{''.join(f'<div><img src="assets/img/banner/b{i:02d}.jpg" alt="Interior design inspiration"></div>' for i in range(1, 11))}</div>
  <div class="shade"></div>
  <div class="wrap hero-in">
    <div class="grow">
      <h1>Design, finishing<br>and construction.</h1>
      <p class="ar">تصميم وتشطيب وتنفيذ متكامل للشقق والفيلات، من الفكرة حتى التسليم.</p>
    </div>
    <div class="row gap">
      <a class="btn light" href="projects/">See our projects</a>
      <a class="btn line" href="{WA}">Talk to us on WhatsApp</a>
    </div>
  </div>
</section>
<section class="wrap stats">
  <div><b>{len(PROJECTS)}<sup class="blue">+</sup></b><span>projects in the portfolio</span></div>
  <div><b>3<sup class="red">+</sup></b><span>countries: Egypt, Hungary, Malaysia</span></div>
  <div><b>2020</b><span>first project delivered</span></div>
  <div><b>A–Z</b><span>from the plan to the keys</span></div>
</section>
<section class="wrap sec">
  <div class="row between">
    <h2>Selected work</h2>
    <div class="row gap8">
      <a class="chip" href="projects/#apartments">Apartments</a><a class="chip" href="projects/#villas">Villas</a>
      <a class="chip" href="projects/#construction">Construction</a><a class="chip on" href="projects/">All projects</a>
    </div>
  </div>
  <div class="grid">{''.join(card(p, '') for p in feat)}</div>
</section>
{videos_section('')}
<section id="services" class="dark">
  <div class="wrap sec">
    <div class="row between">
      <h2>One team,<br>every trade.</h2>
      <p class="ar" style="margin:0">فريق واحد مسؤول عن كل مرحلة، وتقدر تاخد الخدمة كاملة أو بند واحد بس.</p>
    </div>
    <div class="svc-mini">{''.join(f'<a href="services/"><img src="assets/img/svc/{sv[0]}.jpg" alt="{e(sv[1])}" loading="lazy"><b>{e(sv[1])}</b></a>' for sv in SERVICES[:10])}</div>
    <a class="btn light" href="services/" style="margin-top:28px">All {len(SERVICES)} services</a>
  </div>
</section>
{design_band('')}
{separate_band('')}
<section id="about" class="wrap sec split center">
  <div class="about-img"><img src="assets/img/mohy.webp" alt="Mohy Yasser, architect"></div>
  <div class="grow1">
    <div class="mono">About</div>
    <h2>Mohy Yasser, architect.</h2>
    <p>MY Developments designs and builds homes across New Cairo, the North Coast and beyond. Every project is drawn, priced and supervised by the same architect, so what you approve on paper is what you get on site.</p>
    <p class="ar">نشتغل حالياً في ماونتن فيو هايد بارك، ماونتن فيو آي سيتي، وشاليا تاج سيتي. تقدر تزور مشاريعنا الحالية وتشوف الشغل بنفسك.</p>
  </div>
</section>
{opps_line()}
<section class="band">
  <div class="wrap row gap big">
    <span class="mono">Compounds we work in</span><b>Mountain View Hyde Park</b><b>Mountain View iCity</b><b>Shalya, Taj City</b>
  </div>
</section>
<section id="contact" class="wrap sec cta">
  <h2 class="xl">Start your project.</h2>
  <p class="ar">ابعتلنا المخطط على واتساب ونرجعلك بدراسة مبدئية.</p>
  <a class="btn darkb" href="{WA}">WhatsApp {WA_TXT}</a>
  <p class="ig"><a href="https://www.instagram.com/my_developments">Instagram @my_developments</a></p>
</section>'''
    return page('Mohy Yasser Developments | Design, finishing and construction',
                'Portfolio of MY Developments: apartments, villas and construction projects in New Cairo, the North Coast and beyond. WhatsApp 010 180 160 72.',
                body, '', dark_header=True)

def projects_page():
    chips = ''.join(f'<button type="button" class="chip" data-f="{k}">{v} <span>{len(PROJECTS) if k == "all" else sum(p["cat"] == k for p in PROJECTS)}</span></button>' for k, v in CATS)
    body = f'''
<section class="wrap sec">
  <h1>Projects</h1>
  <p class="ar lead">كل مشاريعنا في مكان واحد، القديم والجديد. اختار النوع وافتح أي مشروع.</p>
  <div class="row gap8 filters" role="group" aria-label="Filter projects">{chips}</div>
  <div class="grid" id="list">{''.join(card(p, '../') for p in PROJECTS)}</div>
</section>
{videos_section('../')}
<section class="dark"><div class="wrap sec row between"><h2>Like what you see?</h2><a class="btn light" href="{WA}">WhatsApp {WA_TXT}</a></div></section>
<script>
{{
  const chips = document.querySelectorAll('[data-f]'), cards = document.querySelectorAll('#list .card');
  const show = (f) => {{
    if (!chips.length || ![...chips].some(c => c.dataset.f === f)) f = 'all';
    chips.forEach(c => {{ c.classList.toggle('on', c.dataset.f === f); c.setAttribute('aria-pressed', c.dataset.f === f); }});
    cards.forEach(c => {{ c.hidden = f !== 'all' && c.dataset.cat !== f; }});
  }};
  chips.forEach(c => c.addEventListener('click', () => {{ history.replaceState(null, '', c.dataset.f === 'all' ? location.pathname : '#' + c.dataset.f); show(c.dataset.f); }}));
  addEventListener('hashchange', () => show(location.hash.slice(1)));
  show(location.hash.slice(1));
}}
</script>'''
    return page('Projects | Mohy Yasser Developments', 'All MY Developments projects: apartments, villas, construction and commercial.', body, '../')

def project_page(i, p):
    root = '../../'
    ims = imgs(p)
    nxt = PROJECTS[(i + 1) % len(PROJECTS)]
    facts = [('Type', p['kind']), ('Phase', p.get('phase')), ('Location', p['compound'] or ('' if p.get('phase') or p.get('label') else p['place'])), ('Year', p['year']), ('Scope', p['scope'])] + p.get('facts', [])
    facts = ''.join(f'<div><span class="mono">{a}</span><b>{e(b)}</b></div>' for a, b in facts if b)
    ba = ''
    cta_en, cta_ar = p.get('cta', ('Want this for your home?', 'ابعتلنا اسم الكمبوند والمساحة على واتساب.'))
    gallery = [x for x in ims[1:]]
    if p.get('before'):
        b, a, cap = p['before']
        ba = f'''
<section class="wrap sec">
  <div class="row between"><h2>Before and after</h2><p class="muted">{e(cap)} Drag to compare.</p></div>
  <div class="ba" style="--p:50%">
    <img src="{root}assets/img/{a}.jpg" alt="After">
    <img class="b" src="{root}assets/img/{b}.jpg" alt="Before">
    <span class="tag l">Before</span><span class="tag r">After</span><i></i>
  </div>
  <label class="mono" for="ba">Compare</label>
  <input id="ba" type="range" min="0" max="100" value="50">
</section>
<script>{{const s=document.getElementById('ba'),b=document.querySelector('.ba');s.addEventListener('input',()=>b.style.setProperty('--p',s.value+'%'));}}</script>'''
        extra = sorted(f[:-4] for f in os.listdir(IMG) if f.startswith(p['img'] + '-before-'))
        gallery += [x for x in extra if x != b]
    gal = ''.join(f'<a href="{root}assets/img/{x}.jpg"><img src="{root}assets/img/{x}.jpg" alt="{e(p["name"])}" loading="lazy"></a>' for x in gallery)
    gal_sec = f'<section class="wrap sec"><h2>Gallery</h2><div class="gal">{gal}</div></section>' if gal else ''
    story = ''
    if p.get('text'):
        head, paras = p['text']
        story = f'<section class="wrap sec story"><h2>{e(head)}</h2><div>{"".join(f"<p>{e(x)}</p>" for x in paras)}</div></section>'
    if p.get('album'):
        note = f'<p class="muted note">{e(p["note"])}</p>' if p.get('note') else ''
        figs = ''.join(f'<figure class="{size}"><a href="{root}assets/img/{p["img"]}-{n}.jpg"><img src="{root}assets/img/{p["img"]}-{n}.jpg" alt="{e(cap)}" loading="lazy"></a><figcaption>{e(cap)}</figcaption></figure>' for n, size, cap in p['album'])
        gal_sec = f'<section class="wrap sec"><h2>{e(p.get("album_heading", "Renders and drawings"))}</h2><div class="album">{figs}</div>{note}</section>'
    top = compare_page(p, facts, root) if p.get('compare') else f'''
<section class="wrap sec0">
  <a class="mono" href="{root}projects/">← All projects</a>
  <div class="row between end">
    <h1>{e(p['name'])}<span class="sub">{e(p['place'])}</span></h1>
    <p class="ar lead w">{e(p['ar'])}</p>
  </div>
  <img class="cover"{f' style="aspect-ratio:{p["cover"]}"' if p.get('cover') else ''} src="{root}assets/img/{ims[0]}.jpg" alt="{e(p['name'])}">
  <div class="facts{' many' if p.get('facts') else ''}">{facts}</div>
</section>
{story}{ba}
{gal_sec}'''
    body = f'''{top}
<section class="dark"><div class="wrap sec row between">
  <div><h2>{e(cta_en)}</h2><p class="ar">{e(cta_ar)}</p></div>
  <a class="btn light" href="{WA}">WhatsApp {WA_TXT}</a></div></section>
<section class="wrap sec0 row between"><a href="{root}projects/"><b>← All projects</b></a><a href="{root}projects/{nxt['slug']}/"><b>Next: {e(nxt['name'])} →</b></a></section>'''
    return page(f"{p['name']}, {p['place']} | Mohy Yasser Developments", f"{p['scope']} by MY Developments. {p['place']}.", body, root, image=share(p))

def w(path, s):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    open(path, 'w', encoding='utf-8').write(s)

w(OUT + '/index.html', home())
w(OUT + '/projects/index.html', projects_page())
w(OUT + '/services/index.html', services_page())
w(OUT + '/opportunities/index.html', opps_page())
for i, p in enumerate(PROJECTS):
    w(f"{OUT}/projects/{p['slug']}/index.html", project_page(i, p))
w(OUT + '/404.html', page('Page not found | Mohy Yasser Developments', 'Page not found', '<section class="wrap sec cta"><h1>Page not found.</h1><p><a class="btn darkb" href="/">Go to the home page</a></p></section>', '/'))
w(OUT + '/CNAME', 'mohyyasser.com\n')
w(OUT + '/robots.txt', 'User-agent: *\nAllow: /\nSitemap: https://mohyyasser.com/sitemap.xml\n')
urls = ['', 'projects/', 'services/', 'opportunities/'] + [f"projects/{p['slug']}/" for p in PROJECTS]
w(OUT + '/sitemap.xml', '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + ''.join(f'<url><loc>https://mohyyasser.com/{u}</loc></url>' for u in urls) + '</urlset>\n')
print('built', len(PROJECTS), 'projects')
