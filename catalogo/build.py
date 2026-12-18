import json, base64, io, os, sys, subprocess
import qrcode

D = os.path.dirname(os.path.abspath(__file__))
os.chdir(D)
prods = {p['handle']: p for p in json.load(open('productos.json'))['data']['products']['nodes']}
URL = 'tiendadebienestarbif.myshopify.com'
IG = '@tiendadebienestarbif'
WA = '+57 317 357 0881'

# handle: (subtítulo, para qué sirve, ojo)
INFO = {
 'serenos-tabletas': ('60 tabletas homeopáticas · LHA', 'Para la inquietud nerviosa, la ansiedad leve, el estrés y la dificultad para dormir.', ''),
 'pased-tabletas': ('60 tabletas · LHA', 'Plantas relajantes para el estrés, la mente acelerada y conciliar el sueño.', ''),
 'dormaquin-forte-spray': ('Spray sublingual 30 ml', 'Avena, pasiflora, hipérico y valeriana para relajarte y dormir mejor.', 'El hipérico puede interactuar con otros medicamentos.'),
 'ashwagandha': ('60 cápsulas', 'Adaptógeno para manejar el estrés, descansar mejor y tener más energía.', ''),
 'tryptophanum': ('60 cápsulas · FBH', 'Triptófano y magnesio para el estado de ánimo y un sueño reparador.', 'No combinar con antidepresivos sin consultar al médico.'),
 'tyrosinum': ('60 cápsulas · FBH', 'Tirosina, triptófano y magnesio para el ánimo y la concentración.', 'Consulta si tienes problemas de tiroides.'),
 'gelmium-gotas': ('Gotas homeopáticas 30 ml', 'Para el cansancio, el dolor de cabeza por tensión y los nervios antes de un evento.', ''),
 'pax-mentis': ('Esencia floral en spray 30 ml', 'Calma y paz mental frente a la tensión del día a día.', ''),
 'gratulatio': ('Esencia floral en spray 30 ml', 'Para un ánimo positivo y una actitud de gratitud.', ''),
 'engystol': ('Tabletas homeopáticas · Heel', 'Apoya tus defensas frente a gripas y resfriados.', ''),
 'acido-ascorbico-vitamina-c-en-cristales': ('Ácido ascórbico puro 100 g', 'Defensas, acción antioxidante, colágeno y mejor absorción del hierro.', ''),
 'cholecalciferolum-vitamina-d3': ('60 cápsulas · FBH', 'Vitamina D3 1000 UI con zinc y selenio para huesos, músculos y defensas.', ''),
 'emblica-officinalis': ('60 cápsulas · FBH', '700 mg de vitamina C por cápsula, con magnesio, para tus defensas.', ''),
 'cistus-incanus': ('30 cápsulas · FBH', 'Cistus, vitamina C y N-acetilcisteína para las defensas en temporada de gripa.', ''),
 'glutathionum': ('60 cápsulas · FBH', 'Los componentes del glutatión, el antioxidante del cuerpo, para cuidar el hígado.', ''),
 'hepar-sulfur': ('Spray oral 30 ml · D7', 'Uso tradicional en garganta irritada, molestias de oído y senos nasales, y piel con pus.', ''),
 'colagoquin': ('Spray 30 ml · 5 plantas', 'Hígado y digestión, con cardo mariano y alcachofa.', 'Contiene alcohol.'),
 'mucalen': ('Plenitud Orgánica', 'Para la acidez y la pesadez después de comer.', ''),
 'gelmintex': ('Suspensión natural 60 ml', 'Paico, alcachofa, bromelina y aloe vera para el bienestar intestinal.', ''),
 'glutaminum': ('60 cápsulas · FBH', 'Glutamina, probióticos y fibra para la flora intestinal y la digestión.', ''),
 'creatina-monohidratada': ('300 g · 100 servicios', 'Más fuerza, mejor rendimiento en el entreno y recuperación.', ''),
 'methioninum': ('60 cápsulas · FBH', 'Aminoácidos ramificados y carnitina para la recuperación muscular.', ''),
 'coenzymum-q10': ('60 cápsulas · FBH', 'Coenzima Q10, carnitina y magnesio para la energía y la actividad física.', ''),
 'magnesium-citricum': ('60 cápsulas · FBH', 'Citrato de magnesio y potasio para músculos, calambres y descanso.', ''),
 'nutra-chromonate': ('Cromo 500 mcg · 100 softgels', 'Metabolismo de carbohidratos y grasas, y apoyo al azúcar en sangre.', ''),
 'pancreas-suis': ('60 cápsulas · FBH', 'Cromo, ácido alfa-lipoico y magnesio para el manejo del azúcar.', 'Consulta si tomas medicamentos para la diabetes.'),
 'dislipidosquin-spray': ('Esencia floral 30 ml', 'Apoyo al cuidado del colesterol y los triglicéridos, junto a hábitos sanos.', ''),
 'boswellia-serrata': ('60 cápsulas · FBH', 'Boswellia y MSM para articulaciones, movilidad y rigidez en la mañana.', ''),
 'arnica-montana': ('100 cápsulas · Farmacia Homeopática del Valle', 'Golpes, morados, dolor muscular y torceduras leves.', ''),
 'ghk-cu': ('60 cápsulas · FBH', 'Aminoácidos del colágeno y vitamina C para piel, cabello y uñas.', ''),
 'vitis-vinifera': ('60 cápsulas · FBH', 'Resveratrol y ácido hialurónico para la piel y las articulaciones.', ''),
 'aceite-de-coco-ozonizado': ('Uso externo', 'Piel seca, irritaciones leves y cuidado de pies y uñas.', ''),
 'femistrogen-spray': ('Spray sublingual 30 ml', 'Para los cólicos menstruales y síntomas de la menopausia como los calores.', ''),
 'methylene-blue-4d': ('Solución oral 50 ml', 'Uso dentro de un plan homeopático indicado por tu médico.', ''),
 'verabum-gotas': ('Gotas homeopáticas 30 ml', 'Para el mareo y el mareo por movimiento.', ''),
 'centreel-tabletas': ('50 tabletas sublinguales · Heel', 'Para el cansancio persistente después de un estrés prolongado.', ''),
}
NOMBRE = {'serenos-tabletas': 'Serenos Tabletas', 'pased-tabletas': 'Pased Tabletas', 'dormaquin-forte-spray': 'Dormaquin Forte Spray',
          'acido-ascorbico-vitamina-c-en-cristales': 'Vitamina C en cristales', 'cholecalciferolum-vitamina-d3': 'Vitamina D3 (Cholecalciferolum)',
          'dislipidosquin-spray': 'Dislipidosquin Spray', 'femistrogen-spray': 'Femistrogen Spray', 'centreel-tabletas': 'Centreel Tabletas'}

SECCIONES = [
 ('Sueño, estrés y ánimo', 'Para dormir mejor, calmar la mente y sentirte bien',
  ['serenos-tabletas', 'pased-tabletas', 'dormaquin-forte-spray', 'ashwagandha', 'tryptophanum', 'tyrosinum', 'gelmium-gotas', 'pax-mentis', 'gratulatio']),
 ('Defensas', 'Refuerza tu sistema inmune',
  ['engystol', 'acido-ascorbico-vitamina-c-en-cristales', 'cholecalciferolum-vitamina-d3', 'emblica-officinalis', 'cistus-incanus', 'glutathionum', 'hepar-sulfur']),
 ('Digestión e hígado', 'Para una digestión liviana',
  ['colagoquin', 'mucalen', 'gelmintex', 'glutaminum']),
 ('Energía, deporte y metabolismo', 'Rinde más y cuida tu metabolismo',
  ['creatina-monohidratada', 'methioninum', 'coenzymum-q10', 'magnesium-citricum', 'nutra-chromonate', 'pancreas-suis', 'dislipidosquin-spray']),
 ('Dolor, articulaciones y piel', 'Alivio para el cuerpo',
  ['boswellia-serrata', 'arnica-montana', 'ghk-cu', 'vitis-vinifera', 'aceite-de-coco-ozonizado']),
 ('Mujer', 'Bienestar en cada etapa', ['femistrogen-spray']),
 ('Con fórmula médica', 'Se venden solo con la fórmula de tu médico',
  ['methylene-blue-4d', 'verabum-gotas', 'centreel-tabletas']),
]
NUEVOS = {'tyrosinum', 'cistus-incanus', 'glutathionum', 'glutaminum', 'methioninum', 'coenzymum-q10', 'magnesium-citricum',
          'pancreas-suis', 'ghk-cu', 'vitis-vinifera'}

usados = [h for s in SECCIONES for h in s[2]]
falt = set(prods) - set(usados)
assert not falt, falt
assert len(usados) == len(set(usados))


def pesos(v):
    return '$' + f"{int(float(v)):,}".replace(',', '.')


def b64(path, mime):
    return f"data:{mime};base64," + base64.b64encode(open(path, 'rb').read()).decode()


def qr_uri(text):
    q = qrcode.QRCode(border=1, box_size=10)
    q.add_data(text); q.make()
    img = q.make_image(fill_color='#1f3a2b', back_color='white')
    b = io.BytesIO(); img.save(b, format='PNG')
    return 'data:image/png;base64,' + base64.b64encode(b.getvalue()).decode()


fonts = open('fonts.css').read()
for w in (400, 500, 600, 700):
    fonts = fonts.replace(f'url(fonts/poppins-{w}.woff2)', f"url({b64(f'fonts/poppins-{w}.woff2', 'font/woff2')})")

CSS = fonts + """
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:Poppins,sans-serif;color:#1d2a22;-webkit-print-color-adjust:exact;print-color-adjust:exact}
.verde{--v:#1f3a2b}
.portada{width:210mm;height:297mm;background:#1f3a2b;color:#fff;position:relative;overflow:hidden;padding:24mm 18mm 16mm}
.portada .circ{position:absolute;right:-40mm;top:-40mm;width:110mm;height:110mm;border-radius:50%;background:#2a4a37}
.portada .eti{font-size:10pt;letter-spacing:.12em;font-weight:500;position:relative}
.portada .bif{font-size:44pt;font-weight:700;line-height:1;margin-top:3mm;position:relative}
.portada h1{font-size:44pt;font-weight:700;line-height:1.05;margin-top:12mm}
.portada h1 span{font-weight:400;display:block}
.portada .sub{font-size:13pt;opacity:.85;margin-top:6mm;line-height:1.5}
.chips{display:flex;gap:4mm;margin-top:8mm}
.chip{flex:1;background:#2a4a37;border-radius:3mm;padding:4mm 4.5mm}
.chip b{display:block;font-size:13pt;font-weight:600}
.chip span{font-size:10pt;opacity:.75}
.nuevo-aviso{margin-top:8mm;background:#e9b949;color:#1f3a2b;border-radius:3mm;padding:4mm 5mm;font-size:12pt;font-weight:500}
.nuevo-aviso b{font-weight:700}
.indice{margin-top:7mm;margin-right:46mm}
.indice h3{font-size:14pt;font-weight:600;margin-bottom:2.5mm}
.indice div{display:flex;justify-content:space-between;font-size:11.5pt;border-bottom:1px solid #3c5c48;padding:1.3mm 0;opacity:.95}
.pie-port{position:absolute;left:18mm;right:18mm;bottom:14mm;display:flex;justify-content:space-between;align-items:flex-end}
.pie-port .t b{font-size:13pt;font-weight:600;display:block}
.pie-port .t span{font-size:10.5pt;opacity:.85;display:block;margin-top:1mm}
.qr{background:#fff;border-radius:2.5mm;padding:2mm;text-align:center;color:#1f3a2b}
.qr img{width:32mm;height:32mm;display:block}
.qr span{font-size:8.5pt;font-weight:600;display:block;margin-top:1mm}
.sec{break-inside:auto}
.sec h2,.sec .lema{break-after:avoid}
.sec h2{font-size:22pt;font-weight:700;color:#1f3a2b;margin-top:3mm}
.sec .lema{font-size:11pt;color:#6b7a70;margin-bottom:4mm}
.grid{display:grid;grid-template-columns:repeat(2,1fr);gap:5mm}
.card{border:1px solid #e3e8e4;border-radius:4mm;padding:4mm 5mm;display:flex;flex-direction:column;break-inside:avoid;position:relative;background:#fff}
.card .foto{height:50mm;display:flex;align-items:center;justify-content:center;margin-bottom:4mm}
.card .foto img{max-height:50mm;max-width:100%;object-fit:contain}
.badge{position:absolute;top:4mm;left:4mm;background:#1f3a2b;color:#fff;font-size:10pt;font-weight:600;border-radius:6mm;padding:1mm 3.5mm}
.badge.n{left:auto;right:4mm;background:#e9b949;color:#1f3a2b}
.card h4{font-size:15pt;font-weight:700;line-height:1.2}
.card .pres{font-size:10pt;color:#6b7a70;margin-bottom:2.5mm}
.card .pq{font-size:8.5pt;font-weight:600;letter-spacing:.06em;color:#1f3a2b}
.card p{font-size:11pt;line-height:1.4;color:#334139}
.card .ojo{color:#b2492f;font-size:9.5pt;margin-top:1.5mm}
.card .precio{margin-top:auto;padding-top:3.5mm;border-top:1px solid #eef1ee;display:flex;justify-content:space-between;align-items:baseline}
.card .precio b{font-size:19pt;font-weight:700}
.card .precio s{font-size:10.5pt;color:#9aa59e}
.card .sp{flex:1;min-height:3mm}
.cierre{margin-top:6mm;background:#1f3a2b;color:#fff;border-radius:4mm;padding:7mm 8mm;display:flex;justify-content:space-between;align-items:center;break-inside:avoid}
.cierre h3{font-size:17pt;font-weight:700}
.cierre p{font-size:11pt;opacity:.85;margin:.8mm 0 1.5mm}
.cierre .l{font-size:11pt;line-height:1.6}
.cierre .qr img{width:32mm;height:32mm}
.cierre .l b{font-weight:600}
.aviso{font-size:6.3pt;color:#8a958e;margin-top:2.5mm;line-height:1.5}
"""


def card(h):
    p = prods[h]
    sub, para, ojo = INFO[h]
    v = p['variants']['nodes'][0]
    pr, cmp = float(v['price']), None  # sin precio tachado (decisión del usuario)
    badge = ''
    tach = ''
    if cmp and float(cmp) > pr:
        badge = f"<span class='badge'>-{round((1 - pr / float(cmp)) * 100)}%</span>"
        tach = f"<s>{pesos(cmp)}</s>"
    nuevo = "<span class='badge n'>Nuevo</span>" if h in NUEVOS else ''
    ojo_html = f"<div class='ojo'>Ojo: {ojo}</div>" if ojo else ''
    img = b64(f'sm/{h}.jpg', 'image/jpeg')
    return f"""<div class='card'>{badge}{nuevo}<div class='foto'><img src='{img}'></div>
<h4>{NOMBRE.get(h, p['title'])}</h4><div class='pres'>{sub}</div>
<div class='pq'>PARA QUÉ SIRVE</div><p>{para}</p>{ojo_html}<div class='sp'></div>
<div class='precio'><b>{pesos(pr)}</b>{tach}</div></div>"""


def contenido():
    out = ''
    for t, lema, hs in SECCIONES:
        out += f"<div class='sec' data-sec='{t}'><h2>{t}</h2><div class='lema'>{lema}</div><div class='grid'>" + ''.join(card(h) for h in hs) + "</div></div>"
    out += f"""<div class='cierre'><div><h3>¿No sabes cuál elegir?</h3><p>Escríbenos y un profesional te asesora según lo que necesitas.</p>
<div class='l'><b>WhatsApp</b> {WA}<br><b>Instagram</b> {IG}<br><b>Tienda</b> {URL}</div></div>
<div class='qr'><img src='{QR}'><span>Escanea y compra</span></div></div>"""
    return out


QR = qr_uri('https://' + URL)


def portada(paginas):
    idx = ''.join(f"<div><span>{t}</span><span>pág. {paginas.get(t, '')}</span></div>" for t, _, _ in SECCIONES)
    return f"""<div class='portada'><div class='circ'></div><div class='eti'>TIENDA DE BIENESTAR</div><div class='bif'>BIF</div>
<h1>Catálogo<span>de productos</span></h1>
<div class='sub'>Homeopáticos, vitaminas y productos naturales<br>para cuidar tu salud de forma natural.</div>
<div class='chips'><div class='chip'><b>Envíos</b><span>a toda Colombia</span></div><div class='chip'><b>Asesoría</b><span>con un profesional</span></div><div class='chip'><b>Pago seguro</b><span>en la tienda en línea</span></div></div>
<div class='nuevo-aviso'><b>Nuevo:</b> llegaron 10 fórmulas FBH con citrato de magnesio. Búscalas con la etiqueta amarilla.</div>
<div class='indice'><h3>¿Qué necesitas hoy?</h3>{idx}</div>
<div class='pie-port'><div class='t'><b>Compra en {URL}</b><span>WhatsApp {WA} · Instagram {IG}</span></div>
<div class='qr'><img src='{QR}'><span>Escanea y compra</span></div></div></div>"""


FOOT = f"""<div style="font-family:sans-serif;font-size:7.5pt;color:#8a958e;width:100%;padding:0 14mm"><div style="margin-bottom:1mm">Estos productos no reemplazan el tratamiento médico. Consulta a tu médico si estás en embarazo, lactancia o tomas otros medicamentos. Precios en pesos colombianos (COP), vigentes a diciembre de 2026.</div><div style="display:flex;justify-content:space-between;font-size:8.5pt">
<span>Tienda de Bienestar BIF · {URL} · WhatsApp {WA}</span><span class="pageNumber"></span></div></div>"""


def html(body):
    return f"<!doctype html><html lang='es'><head><meta charset='utf-8'><style>{CSS}</style></head><body>{body}</body></html>"


from pypdf import PdfReader, PdfWriter
M = {'top': '12mm', 'bottom': '20mm', 'left': '14mm', 'right': '14mm'}
def topdf(body, out, margin, foot=None):
    open('tmp.html', 'w').write(html(body))
    args = ['node', 'pdf.js', 'tmp.html', out, margin]
    if foot:
        open('foot.html', 'w').write(foot); args.append('foot.html')
    subprocess.run(args, check=True, env=dict(os.environ, NODE_PATH=subprocess.run(['npm', 'root', '-g'], capture_output=True, text=True).stdout.strip()))

topdf("<div style='height:10mm;break-after:page'></div>" + contenido(), 'contenido_raw.pdf', 'm', FOOT)
txt = subprocess.run(['pdftotext', '-layout', 'contenido_raw.pdf', '-'], capture_output=True, text=True).stdout.split('\f')
paginas = {}
for t, _, _ in SECCIONES:
    for i, pt in enumerate(txt):
        if any(line.strip() == t for line in pt.splitlines()):
            paginas[t] = i + 1
            break
print(paginas)
topdf(portada(paginas), 'portada.pdf', '0')
w = PdfWriter()
w.append(PdfReader('portada.pdf'))
r = PdfReader('contenido_raw.pdf')
for p in r.pages[1:]:
    w.add_page(p)
w.add_metadata({'/Title': 'Catálogo Tienda de Bienestar BIF', '/Author': 'Tienda de Bienestar BIF'})
w.write('Catalogo_Tienda_de_Bienestar_BIF.pdf')
print('paginas', len(PdfReader('Catalogo_Tienda_de_Bienestar_BIF.pdf').pages))
