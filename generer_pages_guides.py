# -*- coding: utf-8 -*-
"""Genere les pages guides web/attiny85/ et web/attiny13/ (referencement Google)."""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))

CSS = """<style>
:root{--bg:#f4f5f7;--panel:#fff;--line:#dfe2e7;--text:#1d2330;--muted:#5f6b7d;--accent:#00878f;--accent-ink:#fff}
@media (prefers-color-scheme:dark){:root{--bg:#11151b;--panel:#181d25;--line:#2a313c;--text:#e6e9ee;--muted:#8b95a5;--accent:#19b3bc;--accent-ink:#06191b}}
*{box-sizing:border-box}body{margin:0;background:var(--bg);color:var(--text);font:16px/1.65 system-ui,"Segoe UI",Roboto,sans-serif}
header{background:var(--panel);border-bottom:1px solid var(--line);padding:10px 16px;display:flex;align-items:center;gap:12px;flex-wrap:wrap}
header img{height:30px;display:block}.d{display:none}
@media (prefers-color-scheme:dark){.l{display:none}.d{display:block}}
main{max-width:820px;margin:0 auto;padding:28px 16px 60px}
h1{font-size:28px;line-height:1.25;margin:0 0 12px}h2{font-size:21px;margin:30px 0 8px}
a{color:var(--accent)}table{border-collapse:collapse;width:100%;max-width:560px;font-size:15px;margin:8px 0}
td,th{border-bottom:1px solid var(--line);padding:6px 8px;text-align:left}th{color:var(--muted)}
pre{background:#0f1419;color:#cfd8dc;padding:12px 14px;border-radius:8px;overflow:auto;font-size:14px}
.cta{display:inline-block;background:var(--accent);color:var(--accent-ink);padding:10px 18px;border-radius:8px;font-weight:600;text-decoration:none;margin:8px 0}
nav{font-size:14px;color:var(--muted)}footer{margin-top:40px;color:var(--muted);font-size:14px;border-top:1px solid var(--line);padding-top:14px}
</style>"""

WIRING = """<table><tr><th>Arduino Uno / Nano</th><th>{chip}</th><th>Signal</th></tr>
<tr><td>D13</td><td>broche 7 (PB2)</td><td>SCK</td></tr><tr><td>D12</td><td>broche 6 (PB1)</td><td>MISO</td></tr>
<tr><td>D11</td><td>broche 5 (PB0)</td><td>MOSI</td></tr><tr><td>D10</td><td>broche 1 (PB5)</td><td>RESET</td></tr>
<tr><td>5V</td><td>broche 8</td><td>VCC</td></tr><tr><td>GND</td><td>broche 4</td><td>GND</td></tr></table>
<p>Une fois ArduinoISP installé, ajoutez un condensateur de 10 µF entre RESET et GND de l'Arduino (patte + sur RESET),
et 100 nF entre les broches 8 et 4 de l'{chip}. Le point sur le boîtier repère la broche 1.</p>"""

BLINK = """void setup() {
  pinMode(3, OUTPUT);       // PB3 = broche 2
}

void loop() {
  digitalWrite(3, HIGH);
  delay(500);
  digitalWrite(3, LOW);
  delay(500);
}"""

PAGES = {
    "attiny85": dict(
        chip="ATtiny85",
        title="Programmer un ATtiny85 en ligne avec un Arduino Uno ou Nano | Micro P Lab",
        desc="Comment programmer un ATtiny85 (ATtiny 85) sans Arduino IDE : câblage avec un Arduino Uno ou Nano, "
             "brochage, fusibles 8 MHz et exemple Blink, directement dans le navigateur.",
        h1="Programmer un ATtiny85 en ligne",
        intro="L'<strong>ATtiny85</strong> (souvent écrit « ATtiny 85 ») est un microcontrôleur AVR de Microchip en boîtier "
              "DIP-8. Avec 8 Ko de mémoire programme, il fait tourner la plupart des petits programmes Arduino. Voici "
              "comment le programmer gratuitement depuis le navigateur, avec un Arduino Uno ou Nano comme programmateur.",
        specs=[("Mémoire programme", "8 Ko"), ("RAM", "512 octets"), ("EEPROM", "512 octets"),
               ("Horloge interne", "8 MHz (ou 1 MHz ; 16 MHz avec la PLL)"),
               ("Broches utilisables", "5 (PB0 à PB4), 6 en sacrifiant RESET"), ("Boîtier", "DIP-8 ou SOIC-8")],
        clock="8 MHz interne", core="ATTinyCore",
        faq=[("Comment programmer un ATtiny85 sans Arduino IDE ?",
              "Avec ce site : un Arduino Uno ou Nano devient programmateur (ArduinoISP), le code est compilé en ligne "
              "et envoyé par USB depuis Chrome ou Edge."),
             ("Pourquoi mon ATtiny85 est-il 8 fois trop lent ?",
              "Une puce neuve tourne à 1 MHz. Cliquez une fois sur « Graver les fusibles » avec l'horloge 8 MHz."),
             ("Quelles broches de l'ATtiny85 font du PWM ?",
              "PB0 (broche 5), PB1 (broche 6) et PB4 (broche 3), avec analogWrite().")]),
    "attiny13": dict(
        chip="ATtiny13",
        title="Programmer un ATtiny13 en ligne avec un Arduino Uno ou Nano | Micro P Lab",
        desc="Comment programmer un ATtiny13 / ATtiny13A (ATtiny 13) sans Arduino IDE : câblage avec un Arduino Uno "
             "ou Nano, brochage, fusibles 9,6 MHz et exemple Blink, dans le navigateur.",
        h1="Programmer un ATtiny13 en ligne",
        intro="L'<strong>ATtiny13</strong> (ou ATtiny13A, souvent écrit « ATtiny 13 ») est le plus petit et le moins cher "
              "des ATtiny en DIP-8. Avec 1 Ko de mémoire programme, il convient aux montages simples : clignotants, "
              "temporisations, lecture d'un bouton. Voici comment le programmer gratuitement depuis le navigateur.",
        specs=[("Mémoire programme", "1 Ko"), ("RAM", "64 octets"), ("EEPROM", "64 octets"),
               ("Horloge interne", "9,6 MHz ou 4,8 MHz (1,2 MHz d'usine)"),
               ("Broches utilisables", "5 (PB0 à PB4), 6 en sacrifiant RESET"), ("Boîtier", "DIP-8 ou SOIC-8")],
        clock="9,6 MHz interne", core="MicroCore",
        faq=[("Le code Arduino tient-il dans un ATtiny13 ?",
              "Oui pour les programmes simples : un Blink occupe moins de 100 octets sur 1 024 avec MicroCore. "
              "Évitez les bibliothèques lourdes et les calculs en virgule flottante."),
             ("Pourquoi mon ATtiny13 est-il trop lent ?",
              "Une puce neuve tourne à 1,2 MHz. Cliquez une fois sur « Graver les fusibles » avec l'horloge 9,6 MHz."),
             ("Quelles broches de l'ATtiny13 font du PWM ?", "PB0 (broche 5) et PB1 (broche 6), avec analogWrite().")]),
}
PINS = "PB5/RESET (1), PB3 (2), PB4 (3), GND (4), PB0/MOSI (5), PB1/MISO (6), PB2/SCK (7), VCC (8)"


def page(key, d):
    url = "%%SITE_URL%%/" + key + "/"
    other = "attiny13" if key == "attiny85" else "attiny85"
    ld = [{"@context": "https://schema.org", "@type": "HowTo", "name": d["h1"], "description": d["desc"],
           "inLanguage": "fr",
           "tool": [{"@type": "HowToTool", "name": "Arduino Uno ou Nano"},
                    {"@type": "HowToTool", "name": "Navigateur Chrome ou Edge"}],
           "supply": [{"@type": "HowToSupply", "name": d["chip"]},
                      {"@type": "HowToSupply", "name": "Condensateurs 10 µF et 100 nF"}],
           "step": [{"@type": "HowToStep", "name": "Installer ArduinoISP",
                     "text": "Sur le programmateur en ligne, choisissez le port de l'Arduino et cliquez sur "
                             "« Passer en mode programmateur »."},
                    {"@type": "HowToStep", "name": "Câbler l'" + d["chip"],
                     "text": "Reliez D13, D12, D11, D10, 5V et GND de l'Arduino aux broches 7, 6, 5, 1, 8 et 4."},
                    {"@type": "HowToStep", "name": "Graver les fusibles",
                     "text": "Choisissez " + d["chip"] + " et l'horloge " + d["clock"] +
                             ", puis cliquez sur « Graver les fusibles »."},
                    {"@type": "HowToStep", "name": "Téléverser", "text": "Écrivez le code et cliquez sur « Téléverser »."}]},
          {"@context": "https://schema.org", "@type": "FAQPage",
           "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}}
                          for q, a in d["faq"]]}]
    specs = "".join("<tr><td>%s</td><td>%s</td></tr>" % s for s in d["specs"])
    faq = "".join("<p><strong>%s</strong> %s</p>\n" % f for f in d["faq"])
    chip = d["chip"]
    return f"""<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{d["title"]}</title>
<meta name="description" content="{d["desc"]}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="article"><meta property="og:title" content="{d["h1"]}">
<meta property="og:description" content="{d["desc"]}"><meta property="og:url" content="{url}">
<meta property="og:image" content="%%SITE_URL%%/img/og-image.png"><meta property="og:site_name" content="Micro P Lab">
<meta property="og:locale" content="fr_FR">
<link rel="icon" href="../favicon.ico" sizes="any"><link rel="apple-touch-icon" href="../img/icon-192.png">
<script type="application/ld+json">
{json.dumps(ld, ensure_ascii=False, indent=1)}
</script>
{CSS}
</head>
<body>
<header><a href="../"><img class="l" src="../img/logo-micro-p-lab-dark.png" alt="Micro P Lab" width="101" height="30"><img class="d" src="../img/logo-micro-p-lab.png" alt="Micro P Lab" width="101" height="30"></a>
<nav><a href="../">Programmateur ATtiny</a> › {chip}</nav></header>
<main>
<h1>{d["h1"]}</h1>
<p>{d["intro"]}</p>
<a class="cta" href="../">Ouvrir le programmateur ATtiny en ligne</a>
<h2>Caractéristiques de l'{chip}</h2>
<table>{specs}</table>
<h2>Brochage de l'{chip}</h2>
<p>{PINS}. Dans le code Arduino, les numéros de broche correspondent aux ports PB : <code>3</code> = PB3 (broche 2).</p>
<h2>Câblage avec un Arduino Uno ou Nano (ArduinoISP)</h2>
{WIRING.format(chip=chip)}
<h2>Programmer l'{chip} étape par étape</h2>
<ol>
<li>Ouvrez le <a href="../">programmateur ATtiny</a> dans Chrome ou Edge et choisissez le port de l'Arduino.</li>
<li>Sans condensateur sur RESET, cliquez sur <strong>Passer en mode programmateur</strong> : ArduinoISP est installé sur l'Arduino.</li>
<li>Câblez l'{chip} comme ci-dessus et placez le condensateur de 10 µF.</li>
<li>Choisissez la puce <strong>{chip}</strong> et l'horloge <strong>{d["clock"]}</strong>, puis cliquez une fois sur <strong>Graver les fusibles</strong>.</li>
<li>Écrivez votre code et cliquez sur <strong>Téléverser</strong>.</li>
</ol>
<h2>Exemple : faire clignoter une LED avec l'{chip}</h2>
<p>LED et résistance de 330 Ω sur la broche 2 (PB3) :</p>
<pre>{BLINK}</pre>
<h2>Questions fréquentes sur l'{chip}</h2>
{faq}<p>Voir aussi : <a href="../{other}/">programmer un {PAGES[other]["chip"]}</a>.</p>
<a class="cta" href="../">Programmer mon {chip} maintenant</a>
<footer>Un outil gratuit <strong>Micro P Lab</strong>. Compilation avec {d["core"]}.</footer>
</main>
</body>
</html>
"""


for key, d in PAGES.items():
    os.makedirs(os.path.join(HERE, "web", key), exist_ok=True)
    with open(os.path.join(HERE, "web", key, "index.html"), "w", encoding="utf-8", newline="\n") as f:
        f.write(page(key, d))
    print("web/%s/index.html" % key)
