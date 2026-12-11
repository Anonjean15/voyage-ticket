from flask import Flask, render_template_string, request

app = Flask(__name__)

# Villes et prix - JEAN IVOIRE VOYAGE
VILLES = {
    "Abidjan": {"Bouake": 6000, "Yamoussoukro": 5000, "Daloa": 7000, "Korhogo": 9000, "San-Pedro": 8000, "Man": 7500, "Gagnoa": 5500},
    "Bouake": {"Abidjan": 6000, "Yamoussoukro": 3500, "Korhogo": 5000},
    "Yamoussoukro": {"Abidjan": 5000, "Bouake": 3500, "Daloa": 4000},
    "Daloa": {"Abidjan": 7000, "Yamoussoukro": 4000, "Man": 3500},
    "Korhogo": {"Abidjan": 9000, "Bouake": 5000},
    "San-Pedro": {"Abidjan": 8000, "Gagnoa": 4000},
    "Man": {"Abidjan": 7500, "Daloa": 3500},
    "Gagnoa": {"Abidjan": 5500, "San-Pedro": 4000},
}

HTML = """
<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>JEAN IVOIRE VOYAGE - Tickets en Ligne</title>
<style>
body{font-family:Arial;background:#FFF7ED;margin:0;padding:0}
.header{background:#EA580C;color:white;padding:25px;text-align:center}
.header h1{margin:0;font-size:32px}
.header p{margin:5px;opacity:0.9}
.box{max-width:500px;margin:20px auto;background:white;padding:20px;border-radius:15px;box-shadow:0 4px 20px rgba(0,0,0,0.1)}
label{font-weight:bold;display:block;margin-top:15px}
select,input{width:100%;padding:12px;margin-top:5px;border:1px solid #ddd;border-radius:8px;box-sizing:border-box;font-size:16px}
button{width:100%;padding:15px;margin-top:20px;background:#EA580C;color:white;border:none;border-radius:10px;font-size:18px;font-weight:bold;cursor:pointer}
.prix{text-align:center;background:#FEF3C7;padding:15px;border-radius:10px;margin-top:15px;font-size:20px;font-weight:bold}
.villes{display:flex;flex-wrap:wrap;gap:8px;justify-content:center;margin-top:15px}
.villes span{background:#FFF1E6;padding:6px 12px;border-radius:20px;font-size:13px}
.footer{text-align:center;padding:20px;color:#888;font-size:13px}
.success{background:#DCFCE7;padding:20px;border-radius:10px;text-align:center}
</style>
</head>
<body>
<div class="header">
<h1>🚌 JEAN IVOIRE VOYAGE</h1>
<p>Par Jean Louis - Voyagez partout en Côte d'Ivoire</p>
<p>Abidjan • Bouaké • Yamoussoukro • Daloa • Korhogo • San-Pedro • Man</p>
</div>

<div class="box">
{% if ticket %}
<div class="success">
<h2>✅ Ticket Réservé !</h2>
<p><b>{{ ticket.nom }}</b></p>
<p>{{ ticket.depart }} → {{ ticket.arrivee }}</p>
<p>Date : {{ ticket.date }}</p>
<p>Places : {{ ticket.places }}</p>
<h3>Total à payer : {{ ticket.total }} FCFA</h3>
<p>Montrez ce message à la gare JEAN IVOIRE VOYAGE</p>
<p>WhatsApp : 07 07 07 07 07</p>
</div>
<a href="/"><button>⬅ Réserver un autre ticket</button></a>
{% else %}
<h2 style="text-align:center;margin:0">Réserver votre ticket</h2>
<form method="POST">
<label>De :</label>
<select name="depart" required>
{% for v in villes %}<option value="{{ v }}">{{ v }}</option>{% endfor %}
</select>
<label>À :</label>
<select name="arrivee" required>
{% for v in villes %}<option value="{{ v }}">{{ v }}</option>{% endfor %}
</select>
<label>Votre Nom :</label>
<input type="text" name="nom" placeholder="Ex: Jean Louis" required>
<label>Téléphone :</label>
<input type="text" name="tel" placeholder="07 00 00 00 00" required>
<label>Date de voyage :</label>
<input type="date" name="date" required>
<label>Nombre de places :</label>
<select name="places"><option>1</option><option>2</option><option>3</option><option>4</option><option>5</option></select>
<button type="submit">VOIR LE PRIX ET RÉSERVER →</button>
</form>
<div class="villes">
{% for v in villes %}<span>{{ v }}</span>{% endfor %}
</div>
{% endif %}
</div>

{% if prix_info %}
<div class="box prix">{{ prix_info }}</div>
{% endif %}

<div class="footer">© 2026 JEAN IVOIRE VOYAGE - Jean Louis - Abidjan, Côte d'Ivoire<br>Rapide • Confortable • Pas Cher</div>
</body>
</html>
"""

@app.route("/", methods=["GET", "POST"])
def home():
    villes = list(VILLES.keys())
    if request.method == "POST":
        depart = request.form.get("depart")
        arrivee = request.form.get("arrivee")
        nom = request.form.get("nom")
        tel = request.form.get("tel")
        date = request.form.get("date")
        places = int(request.form.get("places", 1))
        prix = VILLES.get(depart, {}).get(arrivee, 6000)
        total = prix * places
        ticket = {"nom": nom, "tel": tel, "depart": depart, "arrivee": arrivee, "date": date, "places": places, "total": total}
        return render_template_string(HTML, villes=villes, ticket=ticket, prix_info=None)
    return render_template_string(HTML, villes=villes, ticket=None, prix_info="Ex: Abidjan → Bouaké = 6 000 FCFA")

import os
if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)