import re, json, pathlib, sys, html as H
sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
SRC = pathlib.Path(__file__).resolve().parent
OUT = SRC.parent / 'site'
NAME = 'Tile Rummy Solver'
DOMAIN = 'https://tilerummysolver.com'
EMAIL = 'support@tilerummysolver.com'
GA_ID = 'G-PW17YF4ZTV'   # Google Analytics 4 measurement ID
GA = f'''<script async src="https://www.googletagmanager.com/gtag/js?id={GA_ID}"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());gtag('config','{GA_ID}');</script>
'''
import hashlib
# Version tags so browsers fetch site.css / site.js again whenever they change
VER = {f: hashlib.md5((OUT / f).read_bytes()).hexdigest()[:8] for f in ('site.css', 'site.js')}
TODAY = '2026-11-13'
NAV = [('index.html', 'Solver'), ('how-to-play.html', 'Rules'), ('strategy.html', 'Strategy'), ('puzzles.html', 'Puzzles'), ('faq.html', 'FAQ')]
GUIDES = [('how-to-play.html', 'How to play'), ('first-meld.html', 'First meld'), ('jokers.html', 'Jokers'), ('scoring.html', 'Scoring'),
          ('strategy.html', 'Strategy tips'), ('puzzles.html', 'Practice puzzles'), ('faq.html', 'FAQ'), ('about.html', 'About'), ('privacy.html', 'Privacy policy')]

# English page <-> Spanish page (for hreflang links and the language switch)
ES_PAIRS = {'index.html': 'es/index.html', 'how-to-play.html': 'es/como-jugar.html', 'first-meld.html': 'es/primera-jugada.html',
            'jokers.html': 'es/comodines.html', 'privacy.html': 'es/privacidad.html'}
ALT = {**ES_PAIRS, **{v: k for k, v in ES_PAIRS.items()}}

def clean(file):
    if file.endswith('index.html'):
        return DOMAIN + '/' + file[:-len('index.html')]
    return DOMAIN + '/' + file.replace('.html', '')

def head(file, title, desc, extra='', lang='en'):
    assert len(title) <= 60, (file, len(title), title)
    assert len(desc) <= 155, (file, len(desc))
    t, d = H.escape(title), H.escape(desc)
    alts = ''
    if file in ALT:
        en, es = (file, ALT[file]) if lang == 'en' else (ALT[file], file)
        alts = (f'\n<link rel="alternate" hreflang="en" href="{clean(en)}">'
                f'\n<link rel="alternate" hreflang="es" href="{clean(es)}">'
                f'\n<link rel="alternate" hreflang="x-default" href="{clean(en)}">')
    img_alt = f'{NAME}: find the best move in tile rummy' if lang == 'en' else f'{NAME}: encuentra la mejor jugada'
    return f'''<meta charset="utf-8">
{GA}<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{t}</title>
<meta name="description" content="{d}">
<link rel="canonical" href="{clean(file)}">{alts}
<meta property="og:type" content="website">
<meta property="og:site_name" content="{NAME}">
<meta property="og:locale" content="{'en_US' if lang == 'en' else 'es_ES'}">
<meta property="og:title" content="{t}">
<meta property="og:description" content="{d}">
<meta property="og:url" content="{clean(file)}">
<meta property="og:image" content="{DOMAIN}/og-image.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{img_alt}">
<meta name="twitter:card" content="summary_large_image">
<meta name="theme-color" content="#2f5d50">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="icon" href="/favicon-32.png" sizes="32x32" type="image/png">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="manifest" href="/manifest.webmanifest">
<link rel="stylesheet" href="/site.css?v={VER['site.css']}">{extra}
'''

NAV_ES = [('index.html', 'Solucionador'), ('como-jugar.html', 'Reglas'), ('primera-jugada.html', 'Primera jugada')]
GUIDES_ES = [('como-jugar.html', 'Cómo jugar'), ('primera-jugada.html', 'Primera jugada'), ('comodines.html', 'Comodines'), ('privacidad.html', 'Privacidad'),
             ('../strategy.html', 'Strategy (inglés)'), ('../puzzles.html', 'Puzzles (inglés)'), ('../faq.html', 'FAQ (inglés)')]

def topbar(cur, lang='en'):
    cur_attr = ' aria-current="page"'
    if lang == 'en':
        links = ''.join(f'<a href="{h}"{cur_attr if h == cur else ""}>{t}</a>' for h, t in NAV)
        other = ALT.get(cur, 'es/index.html')
        links += f'<a href="{other}" hreflang="es" lang="es" title="Español">ES</a>'
        home = 'index.html'
    else:
        name = cur.split('/', 1)[1]
        links = ''.join(f'<a href="{h}"{cur_attr if h == name else ""}>{t}</a>' for h, t in NAV_ES)
        other = '../' + ALT.get(cur, 'index.html')
        links += f'<a href="{other}" hreflang="en" lang="en" title="English">EN</a>'
        home = 'index.html'
    return f'''<header class="topbar"><div class="topbar-in">
  <a class="brand" href="{home}"><span class="brand-tile" aria-hidden="true">7</span>{NAME}</a>
  <nav class="nav" aria-label="{'Main' if lang == 'en' else 'Principal'}">{links}</nav>
</div></header>'''

FOOT = f'''<footer class="sitefoot"><div class="sitefoot-in">
  <nav class="guides" aria-label="Guides">{''.join(f'<a href="{h}">{t}</a>' for h, t in GUIDES)}<a href="es/index.html" hreflang="es" lang="es">Español</a></nav>
  <span>© <span data-year>2026</span> {NAME} · by Carlo J · <a href="mailto:{EMAIL}">{EMAIL}</a></span>
  <a class="tip" data-kofi href="#" hidden>☕ Support this project</a>
  <span class="tm">Works with Rummikub® and other tile rummy games. Rummikub® is a registered trademark of its owner. {NAME} is an independent fan-made tool and is not affiliated with or endorsed by the trademark owner.</span>
</div></footer>
<script src="/site.js?v={VER['site.js']}"></script>'''

FOOT_ES = f'''<footer class="sitefoot"><div class="sitefoot-in">
  <nav class="guides" aria-label="Guías">{''.join(f'<a href="{h}">{t}</a>' for h, t in GUIDES_ES)}<a href="../index.html" hreflang="en" lang="en">English</a></nav>
  <span>© <span data-year>2026</span> {NAME} · por Carlo J · <a href="mailto:{EMAIL}">{EMAIL}</a></span>
  <a class="tip" data-kofi href="#" hidden>☕ Apoya este proyecto</a>
  <span class="tm">Funciona con Rummikub® y otros juegos de rummy con fichas. Rummikub® es una marca registrada de su propietario. {NAME} es una herramienta independiente hecha por un aficionado, sin relación ni respaldo del propietario de la marca.</span>
</div></footer>
<script src="/site.js?v={VER['site.js']}"></script>'''

def page(file, title, desc, body, extra='', lang='en'):
    (OUT / file).parent.mkdir(parents=True, exist_ok=True)
    (OUT / file).write_text(f'''<!DOCTYPE html>
<html lang="{lang}">
<head>
{head(file, title, desc, extra, lang)}</head>
<body>
{topbar(file, lang)}
<main class="prose">
{body}
</main>
{FOOT if lang == 'en' else FOOT_ES}
</body>
</html>
''')

def tl(spec):
    m = {'R': 'r', 'B': 'b', 'K': 'k', 'O': 'o'}
    out = []
    for x in spec.split():
        if x == 'J':
            out.append('<span class="t j" aria-label="joker">☺</span>')
        else:
            out.append(f'<span class="t {m[x[0]]}">{x[1:]}</span>')
    return '<span class="tiles-inline">' + ''.join(out) + '</span>'

def ld(obj):
    return '\n<script type="application/ld+json">' + json.dumps(obj) + '</script>'

# ---------------- Solver page ----------------
puzzles = json.load(open(SRC / 'puzzles.json'))
pz_js = json.dumps([{k: p[k] for k in ('id', 'table', 'rack', 'tj', 'rj', 'initial')} for p in puzzles])
t = open(SRC / 'template.html').read()
t = t.replace('/*PUZZLES*/', pz_js)
home_title = 'Tile Rummy Solver: Find the Best Move (Rummikub-Style)'
home_desc = 'Free tile rummy solver for Rummikub-style games. Enter the table and your rack to see the move that plays the most tiles, with jokers.'
app_ld = ld({"@context": "https://schema.org", "@type": "WebApplication", "name": NAME, "url": DOMAIN + "/",
             "applicationCategory": "GameApplication", "operatingSystem": "Any (web browser)",
             "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
             "description": home_desc, "author": {"@type": "Person", "name": "Carlo J"}})
t = re.sub(r'<meta charset="utf-8">.*?<style>', lambda m: head('index.html', home_title, home_desc, app_ld) + '<style>', t, count=1, flags=re.S)
t = t.replace('<h1>Rummikub Solver</h1>', f'<h1>{NAME}</h1>')
t = t.replace('<p class="lede">Tap your tiles. Get the best move.</p>', '<p class="lede">Tap your tiles. Get the best move. Works with Rummikub-style games.</p>')
t = t.replace('<br>Made by Carlo J.</p>', '</p>')
t = t.replace('<body>\n<main>', '<body>\n' + topbar('index.html') + '\n<main>')
t = t.replace('</main>\n\n<script src="solver.js', '</main>\n' + FOOT + '\n\n<script src="solver.js', 1)
assert 'class="topbar"' in t and 'class="sitefoot"' in t and 'fonts.googleapis' not in t and '/*PUZZLES*/' not in t
(OUT / 'index.html').write_text(t)
(OUT / 'solver.js').write_text(open(SRC / 'solver.js').read())

# ---------------- Solver page in Spanish (/es/) ----------------
from es import SOLVER_ES
te = open(SRC / 'template.html').read().replace('/*PUZZLES*/', pz_js)
for en_txt, es_txt in SOLVER_ES:
    assert en_txt in te, ('Spanish translation: English text not found in template.html', en_txt)
    te = te.replace(en_txt, es_txt)
es_title = 'Solucionador de Rummikub: encuentra la mejor jugada'
es_desc = 'Solucionador gratis para Rummikub y juegos de rummy con fichas. Marca la mesa y tu atril y ve la jugada que baja más fichas, con comodines.'
es_ld = ld({"@context": "https://schema.org", "@type": "WebApplication", "name": NAME, "url": DOMAIN + "/es/", "inLanguage": "es",
            "applicationCategory": "GameApplication", "operatingSystem": "Cualquiera (navegador web)",
            "offers": {"@type": "Offer", "price": "0", "priceCurrency": "USD"},
            "description": es_desc, "author": {"@type": "Person", "name": "Carlo J"}})
te = re.sub(r'<meta charset="utf-8">.*?<style>', lambda m: head('es/index.html', es_title, es_desc, es_ld, 'es') + '<style>', te, count=1, flags=re.S)
te = te.replace('<html lang="en">', '<html lang="es">', 1)
te = te.replace('<h1>Rummikub Solver</h1>', '<h1>Solucionador de Rummikub</h1>')
te = te.replace('<br>Made by Carlo J.</p>', '</p>')
te = te.replace('<body>\n<main>', '<body>\n' + topbar('es/index.html', 'es') + '\n<main>')
te = te.replace('</main>\n\n<script src="/solver.js', '</main>\n' + FOOT_ES + '\n\n<script src="/solver.js', 1)
assert 'lang="es"' in te and 'class="sitefoot"' in te and "Worker('/solver.js" in te
(OUT / 'es').mkdir(exist_ok=True)
(OUT / 'es' / 'index.html').write_text(te)

# ---------------- How to play ----------------
page('how-to-play.html', 'How to Play Rummikub: Rules Explained Simply',
 'The rules of Rummikub-style tile rummy in plain words: runs, groups, the 30-point first meld, jokers, rearranging the table and scoring.',
f'''<h1>How to play</h1>
<p class="intro">The rules of Rummikub and similar tile rummy games, explained in plain words. It takes about five minutes to learn.</p>

<h2>What's in the box</h2>
<p>There are 106 tiles: the numbers 1 to 13 in four colors (red, blue, black and orange), two copies of each, plus 2 jokers. The game is for 2 to 4 players.</p>

<h2>Goal</h2>
<p>Be the first to play every tile from your rack onto the table.</p>

<h2>Setup</h2>
<ol>
  <li>Turn all tiles face down and mix them.</li>
  <li>Each player takes 14 tiles and stands them on their rack so nobody else can see them.</li>
  <li>Each player draws one tile. The highest number goes first, then play passes to the left. Put those tiles back in the pool.</li>
</ol>

<h2>The two kinds of sets</h2>
<h3>Run</h3>
<p>Three or more numbers in a row, all the same color: {tl('R4 R5 R6')} or {tl('B9 B10 B11 B12')}. A run can't wrap around from 13 back to 1.</p>
<h3>Group</h3>
<p>Three or four tiles with the same number, each a different color: {tl('R8 B8 K8')} or {tl('R2 B2 K2 O2')}. A group can't have two tiles of the same color.</p>

<h2>Your first move: the 30-point meld</h2>
<p>Before you can do anything else, you must put down one or more sets from your own rack worth at least 30 points in total. For example, {tl('R10 R11 R12')} is worth 33. You can't use tiles already on the table. The <a href="first-meld.html">first meld guide</a> covers this in detail.</p>

<h2>A normal turn</h2>
<p>After your first meld, on each turn you either:</p>
<ul>
  <li><strong>Play</strong> one or more tiles from your rack, or</li>
  <li><strong>Draw</strong> one tile from the pool if you can't (or don't want to) play. Your turn then ends.</li>
</ul>
<p>Many groups play with a time limit of one minute per turn.</p>

<h2>Rearranging the table</h2>
<p>This is what makes the game fun. On your turn you can move tiles already on the table, as long as every set is valid when you finish and you've played at least one tile from your rack. You can:</p>
<ul>
  <li><strong>Add</strong> to a set: put {tl('R7')} on the end of {tl('R4 R5 R6')}.</li>
  <li><strong>Take</strong> a tile from a set of four or more to use somewhere else.</li>
  <li><strong>Split</strong> a long run: {tl('B3 B4 B5 B6 B7 B8')} becomes {tl('B3 B4 B5')} and {tl('B6 B7 B8')}, or you can insert a tile in the middle.</li>
  <li><strong>Combine</strong> tiles from several sets into new ones.</li>
</ul>
<p>Finding these moves is the hard part, and it's exactly what the <a href="index.html">solver</a> does when you're practicing. Try the <a href="puzzles.html">practice puzzles</a> to see each kind of move.</p>

<h2>Jokers</h2>
<p>A joker can stand in for any tile. If you hold the exact tile a joker on the table stands for, you can swap it in and take the joker, but you must use the joker again on the same turn. See the <a href="jokers.html">joker guide</a>.</p>

<h2>Winning and scoring</h2>
<p>The first player to empty their rack wins the round. Everyone else loses the value of the tiles left on their rack, and a joker left over costs 30. The <a href="scoring.html">scoring guide</a> has a full example.</p>

<div class="callout"><strong>House rules vary.</strong> Some groups use a different first-meld total or turn timer. Agree before you start.</div>

<a class="cta" href="index.html">Try the solver</a>''')

# ---------------- First meld ----------------
page('first-meld.html', 'Rummikub First Meld: The 30-Point Rule Explained',
 'How the 30-point initial meld works in Rummikub-style games: what counts, jokers, examples, common mistakes and how to find your opening play.',
f'''<h1>The first meld (30 points)</h1>
<p class="intro">Your opening play has its own rule. Until you make it, you can't touch the table at all.</p>

<h2>The rule</h2>
<p>Your first play must be one or more valid sets, all from your own rack, worth at least <strong>30 points</strong> in total. Each tile is worth its number. You add up every set you lay down that turn.</p>
<ul>
  <li>{tl('R10 R11 R12')} = 33 points. That's enough on its own.</li>
  <li>{tl('B5 K5 O5')} = 15 and {tl('O7 O8 O9')} = 24. Together that's 39, which is enough.</li>
  <li>{tl('R1 B1 K1')} = 3. Low tiles barely help.</li>
</ul>

<h2>What you can't do on the first meld</h2>
<ul>
  <li>Use tiles that are already on the table, or add to other players' sets.</li>
  <li>Rearrange the table. That's allowed from your next turn onward.</li>
  <li>Count tiles that aren't in a finished, valid set.</li>
</ul>
<p>Once your first meld is down, some groups let you keep playing on that same turn, and others make you wait a turn. Agree before the game.</p>

<h2>Jokers in the first meld</h2>
<p>A joker counts as the number it stands for. In {tl('R9 J R11')}, the joker is a 10, so the run is worth 30.</p>

<h2>If you can't make 30</h2>
<p>Draw one tile and your turn ends. That's common in the first few rounds. Keep your high tiles together, because they get you to 30 fastest.</p>

<h2>Tips</h2>
<ul>
  <li>Look for high runs and groups first (10s to 13s).</li>
  <li>Two small sets can add up. Don't stop at the first set you see.</li>
  <li>If you make 30 with tiles to spare, think about holding some back so you have options next turn.</li>
</ul>

<h2>Let the solver check</h2>
<p>In the <a href="index.html">solver</a>, mark your rack in step 2 and tick <em>First meld</em>. It finds the highest-scoring opening play from your own tiles, or tells you to draw if you can't reach 30. Try <a href="index.html#puzzle-6">this example</a>.</p>

<div class="callout"><strong>House rules:</strong> some groups play with a 50-point first meld or no minimum at all. The solver uses the standard 30.</div>''')

# ---------------- Jokers ----------------
page('jokers.html', 'Rummikub Joker Rules: How to Play and Take Jokers',
 'How jokers work in Rummikub-style tile rummy: what they can stand for, how to take one from the table, the 30-point penalty and smart ways to use them.',
f'''<h1>Joker rules and tips</h1>
<p class="intro">There are only two jokers, and they're the most powerful tiles in the game.</p>

<h2>What a joker can do</h2>
<p>A joker stands in for any tile you need to finish a set: {tl('R6 J R8')} is a red run with the joker as red 7, and {tl('B11 K11 J')} is a group with the joker as red or orange 11.</p>

<h2>Taking a joker from the table</h2>
<p>If a joker is on the table and you hold the exact tile it stands for, you can swap your tile in and take the joker. In {tl('R6 J R8')}, a player holding {tl('R7')} can take the joker.</p>
<ul>
  <li>You must use the joker again <strong>on the same turn</strong>, in a new or existing set, together with at least one tile from your rack.</li>
  <li>In a group of three, the joker could be either missing color. Players usually allow either one to take it.</li>
  <li>Many groups require you to have made your first meld before taking a joker.</li>
</ul>

<h2>The 30-point penalty</h2>
<p>A joker left on your rack when someone else goes out costs you <strong>30 points</strong>. Holding one until the very end is a gamble.</p>

<h2>Smart joker play</h2>
<ul>
  <li><strong>Play it where it's safe.</strong> A joker standing for a tile whose two copies are already on the table can't be taken.</li>
  <li><strong>Don't waste it early.</strong> A joker that completes a big rearrangement later is worth more than one spent on an easy set now.</li>
  <li><strong>Get rid of it when the round is ending.</strong> When someone is down to two or three tiles, play your joker before it costs you 30.</li>
</ul>

<h2>Jokers in the solver</h2>
<p>Use the + buttons next to each grid to add jokers on the table and in your rack. The solver decides what each joker should stand for and shows it as ☺ in the answer. Try the <a href="index.html#puzzle-5">joker puzzle</a>.</p>
<p><strong>Save my jokers</strong> is on by default. The solver then keeps the jokers in your rack unless playing them lets you empty your rack and win the round, so you don't hand an opponent a free joker. Untick it to see every move that uses your jokers.</p>''')

# ---------------- Scoring ----------------
page('scoring.html', 'Rummikub Scoring: How to Count Points at the End',
 'How scoring works in Rummikub-style tile rummy: penalty points, the joker 30, a worked example, what happens when the pool runs out, and keeping score.',
f'''<h1>How scoring works</h1>
<p class="intro">A game is usually several rounds. Here's how to count points at the end of each one.</p>

<h2>When a round ends</h2>
<p>The round ends as soon as one player plays their last tile. That player wins the round.</p>

<h2>Counting the points</h2>
<ol>
  <li>Every other player adds up the numbers on the tiles still on their rack.</li>
  <li>A joker left on a rack counts as <strong>30</strong>.</li>
  <li>Each of those players writes their total as a <strong>minus</strong> score.</li>
  <li>The winner scores the <strong>sum of everyone else's totals</strong> as a plus score.</li>
</ol>

<h2>Example</h2>
<p>Ana goes out. The others have:</p>
<ul>
  <li>Ben: {tl('R3 K9')} = −12</li>
  <li>Cara: {tl('B12 J')} = −42</li>
  <li>Dev: {tl('O1 O2')} = −3</li>
</ul>
<p>Ana scores +57 (12 + 42 + 3). The scores for the round always add up to zero.</p>

<h2>If the pool runs out</h2>
<p>If the pool is empty and nobody can play, the round ends. The player with the lowest total on their rack wins, and everyone counts the difference between their total and the winner's total.</p>

<h2>Keeping score across rounds</h2>
<p>Write each round's scores in a column per player. Play a set number of rounds, or until someone passes a target, and the highest total wins.</p>

<h2>Scoring tips</h2>
<ul>
  <li>Late in a round, get rid of high tiles and jokers first. A 13 left on your rack costs more than a 2.</li>
  <li>When an opponent is down to a few tiles, playing two high tiles beats drawing.</li>
</ul>
<p>The <a href="index.html">solver</a> breaks ties by playing higher tiles, so it already leans toward moves that cut your penalty.</p>

<div class="callout"><strong>House rules:</strong> some groups score only the winner's points, or count the joker as 50. Agree before you start.</div>''')

# ---------------- Strategy ----------------
page('strategy.html', 'Rummikub Strategy: 8 Tips to Play More Tiles',
 'Practical Rummikub-style strategy: when to hold tiles, how to find hidden moves by splitting runs, using jokers well and avoiding big penalties.',
f'''<h1>Strategy tips</h1>
<p class="intro">Ways to play more tiles, spot hidden moves and lose fewer points.</p>
<ol class="tips">
  <li><h3>Make your first meld early</h3><p>Until you've put down 30 points you can't touch the table at all, so every turn without a meld is a turn spent drawing. If you have a valid meld, it's usually worth playing it soon. See <a href="first-meld.html">first meld</a>.</p></li>
  <li><h3>Don't empty your rack too fast</h3><p>Playing every tile you can as soon as you can leaves you with nothing to work with later. Hold a few tiles that fit almost anywhere, such as middle numbers like 5 to 9, to unlock rearrangements on later turns.</p></li>
  <li><h3>Look at long runs first</h3><p>A run of six or more tiles can often split into two runs, and a run of four can lend its end tile. When you're stuck, look for the longest runs on the table: that's where hidden moves usually are. For example, {tl('O2 O3 O4 O5 O6 O7')} can take an {tl('O4')} in the middle by becoming {tl('O2 O3 O4')} and {tl('O4 O5 O6 O7')}.</p></li>
  <li><h3>Groups of four are spare parts</h3><p>A four-color group can give up any one tile and still be valid. Treat every group of four as a source of tiles for your other sets.</p></li>
  <li><h3>Track the second copies</h3><p>Every tile exists exactly twice. If both copies of a tile you need are already on the table and locked in sets you can't take apart, stop waiting for it and plan around it.</p></li>
  <li><h3>Play the joker carefully</h3><p>A joker on the table can be taken by anyone who holds the tile it stands for. It's safer in a set where both copies of that tile are already played. Holding one until the end costs 30 if someone else goes out first. More in the <a href="jokers.html">joker guide</a>.</p></li>
  <li><h3>Watch the other racks</h3><p>When an opponent gets down to two or three tiles, the round is about to end. Get rid of your high tiles and any joker first so a loss costs you less. See <a href="scoring.html">scoring</a>.</p></li>
  <li><h3>Review your games</h3><p>After a game, enter a few tricky positions in the <a href="index.html">solver</a> and compare its answer with what you played, or work through the <a href="puzzles.html">practice puzzles</a>. You'll start seeing those moves on your own.</p></li>
</ol>
<div class="callout"><strong>Fair play:</strong> use the solver to practice and to review games, not during a real game against other people. Online Rummikub apps and tournaments don't allow outside help.</div>''')

# ---------------- Puzzles ----------------
CL = 'RBKO'
def tiles_from_grid(g):
    return ' '.join(f'{CL[c]}{v}' for c in range(4) for v in range(1, 14) for _ in range(g[c][v]))
def answer_html(a):
    out = []
    for s in a['sets']:
        tiles = ''.join(
            f'<span class="t {"j" if t["j"] else "rbko"[t["c"]]}{" new" if t["r"] else ""}">{"☺" if t["j"] else t["v"]}</span>'
            for t in s['tiles'])
        out.append(f'<span class="tiles-inline">{tiles}</span>')
    return '<div class="sets">' + ''.join(out) + '</div>'
cards = []
for i, p in enumerate(puzzles, 1):
    table = p['tableSpec'] + (' J' * p['tj'])
    rack = p['rackSpec'] + (' J' * p['rj'])
    a = p['answer']
    cards.append(f'''<section class="puzzle" id="{p['id']}">
  <span class="lvl">Puzzle {i} · {p['level']}{' · First meld' if p['initial'] else ''}</span>
  <h2>{p['title']}</h2>
  <div class="row"><b>Table</b>{' '.join(tl(x) for x in p['tableSets']) if table.strip() else '<span class="updated">Empty: this is your opening play.</span>'}</div>
  <div class="row"><b>Rack</b>{tl(rack.strip())}</div>
  <details><summary>Hint</summary><p>{H.escape(p['hint'])}</p></details>
  <details><summary>Show the answer</summary>
    <p>Play <strong>{a['count']} tile{'s' if a['count'] != 1 else ''}</strong> ({a['value']} points). The table ends up as (your tiles outlined):</p>
    {answer_html(a)}
  </details>
  <div class="actions"><a class="cta" href="index.html#{p['id']}">Open in the solver</a></div>
</section>''')
page('puzzles.html', 'Rummikub Practice Puzzles: Find the Hidden Move',
 'Six practice puzzles for Rummikub-style tile rummy, from easy to hard: extend runs, split runs, borrow tiles, rebuild the table and free the joker.',
f'''<h1>Practice puzzles</h1>
<p class="intro">Each puzzle shows a table and a rack. Find the move that plays the most tiles, then check the answer or open it in the solver.</p>
{''.join(cards)}
<p>Made up your own? Enter any position in the <a href="index.html">solver</a>. More tips are on the <a href="strategy.html">strategy page</a>.</p>''')

# ---------------- FAQ ----------------
faqs = [
 ('Is Tile Rummy Solver free?', 'Yes. The solver and all the guides are free to use, with no account and no download.'),
 ('Does it work with Rummikub?', 'Yes. It follows the standard Rummikub rules: 4 colors, numbers 1 to 13, two copies of each tile, 2 jokers, runs and groups, and a 30-point first meld. It works with other tile rummy games that use the same tiles.'),
 ('Is using the solver cheating?', 'It is if you use it during a game against other people, and online apps and tournaments don\'t allow it. It\'s meant for practice: reviewing a game afterwards, settling an argument about whether a move existed, or working through the practice puzzles.'),
 ('How does it find the best move?', 'It checks every legal way to arrange the table tiles plus your rack into runs and groups, using a method called dynamic programming. The answer is the move that plays the most tiles from your rack, with higher tiles breaking ties. The About page explains more.'),
 ('Why does it say a tile doesn\'t fit any set?', 'The tiles you marked as on the table can\'t all be arranged into valid sets, which usually means a tile was missed or tapped by mistake. The tiles that don\'t fit are outlined in red. If you solve anyway, they\'re set aside and listed in the answer.'),
 ('How do I enter two copies of the same tile?', 'Tap the tile twice. The two dots under the number show how many copies you\'ve marked. A third tap clears it, and a grey dot means that copy is already marked in the other grid.'),
 ('Can it handle jokers?', 'Yes. Add jokers with the + buttons next to the table and the rack. The solver decides what each joker should stand for. With Save my jokers ticked (the default), it only plays a joker from your rack when that wins you the round, since a joker on the table can be taken by an opponent.'),
 ('Does it save my board?', 'Yes, on your own device. Your last board is kept in your browser so it\'s still there next time, and Back and Forward let you step through your changes. Start over clears everything. Nothing is sent to a server.'),
 ('Does it work on my phone?', 'Yes. On a phone the grids show one color at a time with bigger tiles: use the Red, Blue, Black and Orange tabs to switch.'),
 ('Can it find my first meld?', 'Yes. Mark your rack, tick First meld, and it finds the highest-scoring opening play from your own tiles, or tells you to draw if you can\'t reach 30.'),
]
faq_ld = ld({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
    {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]})
page('faq.html', 'Tile Rummy Solver FAQ: Common Questions Answered',
 'Answers about Tile Rummy Solver: is it free, does it work with Rummikub, is it cheating, jokers, saving your board, phones and the first meld.',
 '<div class="faq">\n<h1>Frequently asked questions</h1>\n<p class="intro">Quick answers about the solver and the game.</p>\n'
 + ''.join(f'<h2>{H.escape(q)}</h2>\n<p>{H.escape(a)}</p>\n' for q, a in faqs)
 + f'<p>Still stuck? Email <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>\n<a class="cta" href="index.html">Open the solver</a>\n</div>', faq_ld)

# ---------------- About ----------------
page('about.html', 'About Tile Rummy Solver',
 'Who made Tile Rummy Solver, how the solver finds the best move in Rummikub-style games, and how to use it fairly.',
f'''<h1>About</h1>
<p class="intro">{NAME} is a free tool that shows the best move in Rummikub and other tile rummy games. It's made by Carlo J.</p>

<h2>Why it exists</h2>
<p>The hardest part of tile rummy is seeing how to rebuild the table to fit your tiles in. Most players miss moves that were there all along. This tool shows you those moves so you can learn to spot them yourself.</p>

<h2>How the solver works</h2>
<p>You mark which tiles are on the table and which are in your rack. The solver then checks every legal way to arrange those tiles into runs and groups. It uses a method called dynamic programming: it goes through the numbers from 1 to 13, keeps track of which runs are still open, and remembers the best result for each situation so it never has to repeat work.</p>
<p>Because it checks every possibility, the answer is the true best move: the one that plays the most tiles from your rack, with higher-value tiles breaking ties. It runs in your browser in a background thread, so the page stays responsive even on a crowded table. Nothing is sent to a server.</p>

<h2>Use it fairly</h2>
<p>This is a training and review tool. Please don't use it during games against other people, online or in person.</p>

<h2>Support the project</h2>
<p>The solver is free and supported by ads. If it helped you, a small tip helps pay for new features like scanning tiles with your camera.</p>
<p><a class="tip" data-kofi href="#" hidden>☕ Support this project</a></p>

<h2>Contact</h2>
<p>Questions, bug reports or ideas: <a href="mailto:{EMAIL}">{EMAIL}</a>. I read every message.</p>''')

# ---------------- Privacy ----------------
page('privacy.html', 'Privacy Policy · Tile Rummy Solver',
 'Privacy policy for Tile Rummy Solver: what is stored on your device, how Google AdSense ads and cookies work, and your choices.',
f'''<h1>Privacy policy</h1>
<p class="updated">Last updated: November 27, 2026</p>

<h2>Summary</h2>
<p>{NAME} ({DOMAIN.replace('https://', '')}) has no accounts and asks for no personal information. The solver runs entirely in your browser.</p>

<h2>What is stored on your device</h2>
<p>To save you from re-entering a board, the solver keeps your last table, rack and settings in your browser's local storage. This stays on your device, is never sent to us, and you can remove it at any time with the Start over button or by clearing your browser's site data.</p>

<h2>Advertising and cookies</h2>
<p>This site uses Google AdSense to show ads. Because of this:</p>
<ul>
  <li>Third-party vendors, including Google, use cookies to serve ads based on your earlier visits to this and other websites.</li>
  <li>Google's advertising cookies let Google and its partners serve ads to you based on your visits to this site and other sites on the internet.</li>
  <li>You can turn off personalized advertising in <a href="https://adssettings.google.com">Google's Ad Settings</a>, or opt out of some third-party vendors' cookies at <a href="https://www.aboutads.info/choices/">aboutads.info</a>.</li>
  <li>To learn more, see <a href="https://policies.google.com/technologies/partner-sites">how Google uses information from sites that use its services</a>.</li>
</ul>
<p>Visitors in the European Economic Area, the UK and Switzerland are asked for consent through Google's consent message before personalized ads or non-essential cookies are used, and can change their choice at any time.</p>

<h2>Hosting</h2>
<p>The site is hosted by Cloudflare, which processes basic technical data (such as IP addresses) to deliver pages and protect against abuse. The site uses your device's built-in fonts and loads no third-party fonts.</p>

<h2>Analytics</h2>
<p>We use Google Analytics to understand how the site is used, for example which pages are visited, how long visits last and how often the solver is used. Google Analytics uses cookies and collects data such as your approximate location, device and browser. We don't send it the tiles you enter or any personal information. Learn more about <a href="https://policies.google.com/technologies/partner-sites">how Google uses this data</a>, or opt out with the <a href="https://tools.google.com/dlpage/gaoptout">Google Analytics opt-out browser add-on</a>.</p>
<p>Cloudflare Web Analytics also counts visits without cookies.</p>

<h2>Tips and payments</h2>
<p>If you send a tip, the payment is handled by the tip service (such as Ko-fi). We don't see or store your card details. That service's own privacy policy applies.</p>

<h2>Children</h2>
<p>This site is not directed at children under 13, and we don't knowingly collect information from them.</p>

<h2>Changes</h2>
<p>If this policy changes, the date at the top of this page will change too.</p>

<h2>Contact</h2>
<p>Email <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>''')

# ---------------- 404 ----------------
page('404.html', 'Page Not Found · Tile Rummy Solver', 'This page does not exist. Go back to the Tile Rummy Solver.',
f'''<h1>That page isn't on the table</h1>
<p class="intro">The link may be old or mistyped.</p>
<a class="cta" href="index.html">Go to the solver</a>
<p style="margin-top:16px">Or read <a href="how-to-play.html">how to play</a>, the <a href="strategy.html">strategy tips</a> or the <a href="faq.html">FAQ</a>.</p>''')
(OUT / '404.html').write_text((OUT / '404.html').read_text().replace('<meta name="viewport"', '<meta name="robots" content="noindex">\n<meta name="viewport"'))

# ---------------- Spanish guides (/es/) ----------------
page('es/como-jugar.html', 'Cómo jugar Rummikub: reglas explicadas fácil',
 'Las reglas de Rummikub y el rummy con fichas en palabras simples: escaleras, grupos, la primera jugada de 30 puntos, comodines y puntuación.',
f'''<h1>Cómo jugar</h1>
<p class="intro">Las reglas de Rummikub y juegos de rummy con fichas parecidos, explicadas en palabras simples. Se aprenden en unos cinco minutos.</p>

<h2>Qué trae la caja</h2>
<p>Hay 106 fichas: los números del 1 al 13 en cuatro colores (rojo, azul, negro y naranja), dos copias de cada una, más 2 comodines. Se juega de 2 a 4 personas.</p>

<h2>Objetivo</h2>
<p>Ser el primero en bajar a la mesa todas las fichas de tu atril.</p>

<h2>Preparación</h2>
<ol>
  <li>Pon todas las fichas boca abajo y revuélvelas.</li>
  <li>Cada jugador toma 14 fichas y las coloca en su atril sin que nadie las vea.</li>
  <li>Cada jugador saca una ficha. Empieza quien saque el número más alto y el turno sigue hacia la izquierda. Devuelve esas fichas al montón.</li>
</ol>

<h2>Los dos tipos de combinaciones</h2>
<h3>Escalera</h3>
<p>Tres o más números seguidos del mismo color: {tl('R4 R5 R6')} o {tl('B9 B10 B11 B12')}. Una escalera no puede pasar del 13 al 1.</p>
<h3>Grupo</h3>
<p>Tres o cuatro fichas del mismo número, cada una de un color distinto: {tl('R8 B8 K8')} o {tl('R2 B2 K2 O2')}. Un grupo no puede tener dos fichas del mismo color.</p>

<h2>Tu primera jugada: 30 puntos</h2>
<p>Antes de hacer cualquier otra cosa, debes bajar una o más combinaciones de tu propio atril que sumen al menos 30 puntos. Por ejemplo, {tl('R10 R11 R12')} vale 33. No puedes usar fichas que ya estén en la mesa. La <a href="primera-jugada.html">guía de la primera jugada</a> lo explica en detalle.</p>

<h2>Un turno normal</h2>
<p>Después de tu primera jugada, en cada turno puedes:</p>
<ul>
  <li><strong>Jugar</strong> una o más fichas de tu atril, o</li>
  <li><strong>Robar</strong> una ficha del montón si no puedes (o no quieres) jugar. Ahí termina tu turno.</li>
</ul>
<p>Muchos grupos juegan con un límite de un minuto por turno.</p>

<h2>Reorganizar la mesa</h2>
<p>Esto es lo que hace divertido el juego. En tu turno puedes mover las fichas que ya están en la mesa, siempre que al terminar todas las combinaciones sean válidas y hayas jugado al menos una ficha de tu atril. Puedes:</p>
<ul>
  <li><strong>Añadir</strong> a una combinación: pon {tl('R7')} al final de {tl('R4 R5 R6')}.</li>
  <li><strong>Tomar</strong> una ficha de una combinación de cuatro o más para usarla en otro lado.</li>
  <li><strong>Partir</strong> una escalera larga: {tl('B3 B4 B5 B6 B7 B8')} se convierte en {tl('B3 B4 B5')} y {tl('B6 B7 B8')}, o puedes meter una ficha en medio.</li>
  <li><strong>Combinar</strong> fichas de varias combinaciones para formar otras nuevas.</li>
</ul>
<p>Encontrar estas jugadas es lo difícil, y es justo lo que hace el <a href="index.html">solucionador</a>.</p>

<h2>Comodines</h2>
<p>Un comodín puede reemplazar cualquier ficha. Si tienes la ficha exacta que representa un comodín de la mesa, puedes cambiarla y llevarte el comodín, pero debes volver a usarlo en ese mismo turno. Mira la <a href="comodines.html">guía de comodines</a>.</p>

<h2>Cómo se gana y se puntúa</h2>
<p>Gana la ronda quien primero vacía su atril. Los demás pierden el valor de las fichas que les quedan, y un comodín sin jugar cuesta 30 puntos.</p>

<div class="callout"><strong>Las reglas de casa cambian.</strong> Algunos grupos usan otro total para la primera jugada u otro tiempo por turno. Pónganse de acuerdo antes de empezar.</div>

<a class="cta" href="index.html">Probar el solucionador</a>''', lang='es')

page('es/primera-jugada.html', 'Primera jugada en Rummikub: la regla de 30 puntos',
 'Cómo funciona la primera jugada de 30 puntos en Rummikub: qué cuenta, comodines, ejemplos, errores comunes y cómo encontrar tu jugada inicial.',
f'''<h1>La primera jugada (30 puntos)</h1>
<p class="intro">Tu jugada inicial tiene su propia regla. Hasta que la hagas, no puedes tocar la mesa.</p>

<h2>La regla</h2>
<p>Tu primera jugada debe ser una o más combinaciones válidas, todas de tu propio atril, que sumen al menos <strong>30 puntos</strong>. Cada ficha vale su número y se suman todas las combinaciones que bajes en ese turno.</p>
<ul>
  <li>{tl('R10 R11 R12')} = 33 puntos. Con eso basta.</li>
  <li>{tl('B5 K5 O5')} = 15 y {tl('O7 O8 O9')} = 24. Juntas suman 39, suficiente.</li>
  <li>{tl('R1 B1 K1')} = 3. Las fichas bajas casi no ayudan.</li>
</ul>

<h2>Lo que no puedes hacer en la primera jugada</h2>
<ul>
  <li>Usar fichas que ya están en la mesa o añadir a combinaciones de otros jugadores.</li>
  <li>Reorganizar la mesa. Eso se permite a partir de tu siguiente turno.</li>
  <li>Contar fichas que no estén en una combinación completa y válida.</li>
</ul>

<h2>Comodines en la primera jugada</h2>
<p>Un comodín vale el número que representa. En {tl('R9 J R11')}, el comodín es un 10, así que la escalera vale 30.</p>

<h2>Si no llegas a 30</h2>
<p>Roba una ficha y termina tu turno. Es normal en las primeras rondas. Guarda juntas tus fichas altas, porque son las que te llevan más rápido a 30.</p>

<h2>Consejos</h2>
<ul>
  <li>Busca primero escaleras y grupos altos (del 10 al 13).</li>
  <li>Dos combinaciones pequeñas pueden sumar lo necesario. No te quedes con la primera que veas.</li>
  <li>En el <a href="index.html">solucionador</a>, marca tu atril y activa <em>Primera jugada</em>: encuentra la jugada inicial con más puntos o te dice que robes.</li>
</ul>''', lang='es')

page('es/comodines.html', 'Comodines en Rummikub: reglas y consejos',
 'Cómo funcionan los comodines en Rummikub: qué pueden representar, cómo quitar uno de la mesa, la penalización de 30 puntos y cómo usarlos bien.',
f'''<h1>Reglas y consejos de comodines</h1>
<p class="intro">Solo hay dos comodines, y son las fichas más poderosas del juego.</p>

<h2>Qué puede hacer un comodín</h2>
<p>Un comodín reemplaza cualquier ficha que te falte para completar una combinación: {tl('R6 J R8')} es una escalera roja con el comodín como 7 rojo, y {tl('B11 K11 J')} es un grupo con el comodín como 11 rojo o naranja.</p>

<h2>Quitar un comodín de la mesa</h2>
<p>Si hay un comodín en la mesa y tienes la ficha exacta que representa, puedes poner tu ficha en su lugar y llevarte el comodín. En {tl('R6 J R8')}, quien tenga el {tl('R7')} puede tomarlo.</p>
<ul>
  <li>Debes volver a usar el comodín <strong>en el mismo turno</strong>, en una combinación nueva o existente, junto con al menos una ficha de tu atril.</li>
  <li>En un grupo de tres, el comodín puede ser cualquiera de los dos colores que faltan. Normalmente se acepta cualquiera de los dos.</li>
  <li>Muchos grupos exigen haber hecho la primera jugada antes de tomar un comodín.</li>
</ul>

<h2>La penalización de 30 puntos</h2>
<p>Si alguien termina y te queda un comodín en el atril, pierdes <strong>30 puntos</strong>. Guardarlo hasta el final es una apuesta.</p>

<h2>Cómo usarlos bien</h2>
<ul>
  <li><strong>Juégalo donde esté seguro.</strong> Un comodín que representa una ficha cuyas dos copias ya están en la mesa no se puede quitar.</li>
  <li><strong>No lo gastes pronto.</strong> Un comodín que completa una gran reorganización más tarde vale más que uno usado en una combinación fácil.</li>
  <li><strong>Deshazte de él al final de la ronda.</strong> Cuando alguien tenga dos o tres fichas, juega tu comodín antes de que te cueste 30.</li>
</ul>

<h2>Comodines en el solucionador</h2>
<p>Usa los botones + junto a cada cuadrícula para añadir comodines en la mesa y en tu atril. El solucionador decide qué representa cada comodín y lo muestra como ☺.</p>
<p><strong>Guardar comodines para ganar</strong> está activado por defecto: el solucionador guarda tus comodines salvo que jugarlos te permita vaciar el atril y ganar. Desactívalo para ver todas las jugadas que los usan.</p>''', lang='es')

page('es/privacidad.html', 'Política de privacidad · Tile Rummy Solver',
 'Política de privacidad de Tile Rummy Solver: qué se guarda en tu dispositivo, anuncios, cookies, Google Analytics y tus opciones.',
f'''<h1>Política de privacidad</h1>
<p class="updated">Última actualización: 27 de noviembre de 2026</p>
<p>Esta es una traducción. Si hay diferencias, vale la <a href="../privacy.html">versión en inglés</a>.</p>

<h2>Resumen</h2>
<p>{NAME} ({DOMAIN.replace('https://', '')}) no tiene cuentas ni pide información personal. El solucionador funciona por completo en tu navegador.</p>

<h2>Qué se guarda en tu dispositivo</h2>
<p>Para que no tengas que volver a marcar la mesa, el solucionador guarda tu última mesa, atril y ajustes en el almacenamiento local de tu navegador. Esto se queda en tu dispositivo, nunca se nos envía, y puedes borrarlo con el botón Empezar de nuevo o borrando los datos del sitio en tu navegador.</p>

<h2>Publicidad y cookies</h2>
<p>Este sitio puede usar Google AdSense para mostrar anuncios. Google y otros proveedores usan cookies para mostrar anuncios basados en tus visitas a este y otros sitios. Puedes desactivar los anuncios personalizados en la <a href="https://adssettings.google.com">configuración de anuncios de Google</a> o en <a href="https://www.aboutads.info/choices/">aboutads.info</a>. Más información sobre <a href="https://policies.google.com/technologies/partner-sites">cómo usa Google la información de los sitios que usan sus servicios</a>.</p>
<p>A los visitantes del Espacio Económico Europeo, el Reino Unido y Suiza se les pide consentimiento con el aviso de Google antes de usar anuncios personalizados o cookies no esenciales.</p>

<h2>Analítica</h2>
<p>Usamos Google Analytics para entender cómo se usa el sitio, por ejemplo qué páginas se visitan, cuánto duran las visitas y cuántas veces se usa el solucionador. Google Analytics usa cookies y recoge datos como tu ubicación aproximada, dispositivo y navegador. No le enviamos las fichas que marcas ni información personal. Puedes desactivarlo con el <a href="https://tools.google.com/dlpage/gaoptout">complemento de inhabilitación de Google Analytics</a>. Cloudflare Web Analytics también cuenta visitas sin cookies.</p>

<h2>Alojamiento</h2>
<p>El sitio está alojado en Cloudflare, que procesa datos técnicos básicos (como direcciones IP) para entregar las páginas y proteger contra abusos.</p>

<h2>Propinas</h2>
<p>Si envías una propina, el pago lo gestiona el servicio de propinas (como Ko-fi). No vemos ni guardamos los datos de tu tarjeta.</p>

<h2>Menores</h2>
<p>Este sitio no está dirigido a menores de 13 años y no recogemos a sabiendas información de ellos.</p>

<h2>Contacto</h2>
<p>Escribe a <a href="mailto:{EMAIL}">{EMAIL}</a>.</p>''', lang='es')

# ---------------- robots, sitemap, ads.txt, _headers ----------------
pages = ['index.html', 'how-to-play.html', 'first-meld.html', 'jokers.html', 'scoring.html', 'strategy.html', 'puzzles.html', 'faq.html', 'about.html', 'privacy.html', 'es/index.html', 'es/como-jugar.html', 'es/primera-jugada.html', 'es/comodines.html', 'es/privacidad.html']
(OUT / 'robots.txt').write_text(f'User-agent: *\nAllow: /\n\nSitemap: {DOMAIN}/sitemap.xml\n')
(OUT / 'sitemap.xml').write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    + ''.join(f'  <url><loc>{clean(p)}</loc><lastmod>{TODAY}</lastmod></url>\n' for p in pages) + '</urlset>\n')
(OUT / 'ads.txt').write_text('''# ads.txt for tilerummysolver.com
# After AdSense approves you, replace the line below with the one AdSense shows you
# (AdSense > Sites > ads.txt), then remove the "# " at its start.
# Your publisher ID is in AdSense > Account > Account information (it starts with pub-).
# google.com, pub-0000000000000000, DIRECT, f08c47fec0942fa0
''')
(OUT / '_headers').write_text('''/*
  X-Content-Type-Options: nosniff
  Referrer-Policy: strict-origin-when-cross-origin

/*.png
  Cache-Control: public, max-age=604800

/*.svg
  Cache-Control: public, max-age=604800

/sw.js
  Cache-Control: no-cache

/manifest.webmanifest
  Content-Type: application/manifest+json
''')
# ---------------- Installable app (PWA) ----------------
(OUT / 'manifest.webmanifest').write_text(json.dumps({
    "name": NAME, "short_name": "Rummy Solver", "id": "/", "start_url": "/?source=pwa", "scope": "/",
    "display": "standalone", "background_color": "#121816", "theme_color": "#2f5d50",
    "description": "Find the best move in Rummikub-style tile rummy games.",
    "categories": ["games", "utilities"],
    "icons": [{"src": "/icon-192.png", "sizes": "192x192", "type": "image/png"},
              {"src": "/icon-512.png", "sizes": "512x512", "type": "image/png"},
              {"src": "/icon-maskable-512.png", "sizes": "512x512", "type": "image/png", "purpose": "maskable"}]
}, indent=1))
# Offline support: pages and files come from the network when online (always fresh) and from the cache when offline.
(OUT / 'sw.js').write_text("""const CACHE = 'trs-v1';
const CORE = ['/', '/site.css', '/site.js', '/solver.js?v=20261117', '/favicon.svg', '/icon-192.png'];
self.addEventListener('install', e => { e.waitUntil(caches.open(CACHE).then(c => c.addAll(CORE)).then(() => self.skipWaiting())); });
self.addEventListener('activate', e => {
  e.waitUntil(caches.keys().then(ks => Promise.all(ks.filter(k => k !== CACHE).map(k => caches.delete(k)))).then(() => self.clients.claim()));
});
self.addEventListener('fetch', e => {
  const req = e.request, url = new URL(req.url);
  if (req.method !== 'GET' || url.origin !== location.origin) return;   // never touch analytics or other sites
  e.respondWith(fetch(req).then(res => {
    if (res.ok) { const copy = res.clone(); caches.open(CACHE).then(c => c.put(req, copy)); }
    return res;
  }).catch(() => caches.match(req, { ignoreSearch: req.mode === 'navigate' })
    .then(hit => hit || (req.mode === 'navigate' ? caches.match('/') : Response.error()))));
});
""")

print('built:', sorted(p.name for p in OUT.iterdir()))
