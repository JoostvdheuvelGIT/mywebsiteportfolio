from flask import Flask, render_template, abort
from flask import send_from_directory

app = Flask(__name__)

# Dummy posts
posts = {
    "waarom-ethical-hacking": {
        "title": "Waarom ik ethisch hacker wil worden",
        "date": "15 juli 2025",
        "content": """
Ik ben altijd al geïnteresseerd geweest in technologie en wetenschap. Echter kon ik nooit de juiste opleiding vinden die bij me paste.
Via mijn moeder hoorde ik over iemand die bij NOVI de bootcamp Ethical Hacking had gedaan en nu computerforensisch onderzoek deed voor de politie.
Dit klonk gaaf en ik ben me meer gaan verdiepen in de wereld van cybersecurity en ethical hacking.
Vervolgens besloot ik de bootcamp ook te gaan volgen. Het bleek een uitstekende match: ik ben elke dag met plezier bezig met de opleiding.
Ik lees me graag in over de huidige ontwikkelingen in cybersecurity en speel vaak met Hack The Box.
Nu wil ik graag een baan vinden in de cybersecurity, zodat ik mij verder kan ontwikkelen tijdens mijn werk in plaats van alleen in mijn vrije tijd.
"""
    },
    "hack-the-box-ervaring": {
        "title": "Mijn ervaring met Hack The Box",
        "date": "10 juli 2025",
        "content": "Hack The Box heeft me geleerd hoe je machines kraakt..."
    }
}

# Routes voor Nederlandse pagina's
@app.route('/')
def home_nl():
    return render_template('index.html', lang='nl')

@app.route('/cv')
def cv_nl():
    return render_template('cv.html', lang='nl')

@app.route('/projecten')
def projecten_nl():
    return render_template('projecten.html', lang='nl')

@app.route('/blog')
def blog_nl():
    # Blog alleen in NL
    return render_template('blog.html', posts=posts, lang='nl')

@app.route('/blog/<slug>')
def post_nl(slug):
    post = posts.get(slug)
    if not post:
        abort(404)
    return render_template('post.html', post=post, lang='nl')

@app.route('/minigame')
def minigame():
    return render_template('minigame.html', lang='nl')


# Routes voor Engelse pagina's, prefix /en
@app.route('/en/')
def home_en():
    return render_template('index_en.html', lang='en')

@app.route('/en/cv')
def cv_en():
    return render_template('cv_en.html', lang='en')

@app.route('/en/projecten')
def projecten_en():
    return render_template('projecten_en.html', lang='en')

@app.route('/robots.txt')
def robots():
    robots_text = """
User-agent: *
Allow: /

Sitemap: https://joostcyberdev.pythonanywhere.com/sitemap.xml
""".strip()
    return Response(robots_text, mimetype='text/plain')


@app.route('/sitemap.xml')
def sitemap():
    return send_from_directory('.', 'sitemap.xml')

@app.route('/google4db4a915afcff575.html')
def google_verify():
    return send_from_directory('static', 'google4db4a915afcff575.html')
# Geen Engelse blog, dus deze route niet beschikbaar


if __name__ == "__main__":
    app.run(host='0.0.0.0', port=5000, debug=True)
