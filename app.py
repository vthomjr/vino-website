from flask import Flask, render_template_string
app = Flask(__name__)
STYLE = """<meta name="viewport" content="width=device-width,initial-scale=1"><style>
*{box-sizing:border-box}body{margin:0;background:#111;color:#f4f1eb;font:16px system-ui,sans-serif}header,footer{padding:24px 6%;letter-spacing:.2em;font-size:12px}main{max-width:1000px;margin:auto;padding:40px 6% 80px}a{color:inherit;text-decoration:none}h1,h2{font-family:Georgia,serif;font-weight:400}h1{font-size:clamp(44px,9vw,90px);margin:20px 0}p{line-height:1.7;color:#c1bdb5}.mark{font:180px Georgia;text-align:center;line-height:1}.intro{text-align:center;letter-spacing:.25em;font-size:12px}.choices{display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:16px;margin-top:40px}.tile{display:block;border:1px solid #777;padding:36px 24px;transition:.2s}.tile:hover{background:#292929}.tile h2{font-size:38px;margin:10px 0}.eyebrow{font-size:11px;letter-spacing:.22em;color:#aaa}.service{display:flex;justify-content:space-between;gap:12px;padding:18px 0;border-bottom:1px solid #444}.notice{border:1px solid #777;padding:20px;margin-top:32px}footer{border-top:1px solid #333}button{font:inherit}</style>"""
def page(title, body):
    return render_template_string('<!doctype html><html lang="en"><head><meta charset="utf-8"><title>{{title}}</title>'+STYLE+'</head><body><header><a href="/">V / ST. LOUIS</a></header><main>'+body+'</main><footer>VINO &nbsp; / &nbsp; DJ vTHOM</footer></body></html>',title=title)
@app.get("/")
def home():
    return page("VINO | DJ vThom",'<div class="mark">V</div><div class="intro">TWO CRAFTS. ONE STANDARD.</div><div class="choices"><a class="tile" href="/barber"><span class="eyebrow">01 / THE BARBER EXPERIENCE</span><h2>VINO</h2><p>Precision grooming. Personal service.</p>Explore services →</a><a class="tile" href="/dj"><span class="eyebrow">02 / THE SOUND EXPERIENCE</span><h2>DJ vThom</h2><p>Turntablism. Culture. Curated sound.</p>Explore the experience →</a></div>')
@app.get("/barber")
def barber():
    services=[("Adult haircut",50,30),("Teen haircut",40,30),("Kids haircut",35,30),("Beard",30,15),("Hair wash",5,10),("Hot towel",5,10),("Enhancements",5,10)]
    rows="".join(f'<div class="service"><span>{name}<br><small>{mins} minutes</small></span><strong>${price}</strong></div>' for name,price,mins in services)
    return page("VINO | Barber",'<span class="eyebrow">THE VINO EXPERIENCE</span><h1>Sharp by design.</h1><p>Precision cuts and thoughtful finishing touches.</p>'+rows+'<p>Enhancements include skin cleaning and hot towel lining.</p><h2>Hours</h2><p>Wednesday–Friday: 4–7 PM<br>Alternating Saturdays: 9 AM–6 PM or 10 AM–3 PM</p><div class="notice">New online booking is being prepared. <a href="https://vinokutz.pythonanywhere.com/book"><u>Book through the existing website →</u></a></div>')
@app.get("/dj")
def dj():
    return page("DJ vThom",'<span class="eyebrow">ST. LOUIS / INTERNATIONAL</span><h1>DJ vThom</h1><p>Turntablist and internationally touring DJ, bringing carefully curated sound to stages, cultural institutions and private events.</p><h2>Career highlights</h2><p>1st — DMC U.S. online round<br>3rd — DMC world online round<br>SLUM Fest DJ of the Year</p><h2>Stages &amp; culture</h2><p>European tours across Copenhagen, Oslo, Amsterdam and Switzerland. Artist opening credits include Ghostface Killah, DJ Premier, Rakim, Curren$y, Big K.R.I.T., The LOX, Souls of Mischief and Slum Village.</p><p>St. Louis Blues, CITY SC, Music at the Intersection, Mardi Gras, Saint Louis Art Museum and library workshops.</p><div class="notice">DJ booking and contact forms are coming soon.</div>')
@app.get("/health")
def health():
    return {"ok":True}
