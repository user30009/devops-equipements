from flask import Flask, jsonify

app = Flask(__name__)

equipements = [
    {"id": 1, "nom": "Ordinateur", "quantite": 10, "prix": 8000},
    {"id": 2, "nom": "Serveur", "quantite": 3, "prix": 25000},
    {"id": 3, "nom": "Routeur", "quantite": 5, "prix": 1500},
    {"id": 4, "nom": "Switch", "quantite": 8, "prix": 2000},
    {"id": 5, "nom": "Imprimante", "quantite": 4, "prix": 3000},
]

@app.route('/')
def accueil():
    return 'Bienvenue dans notre application DevOps'

@app.route('/equipements')
def liste_equipements():
    return jsonify(equipements)

@app.route('/stock')
def valeur_stock():
    return jsonify({'valeur_stock': sum(e['quantite'] * e['prix'] for e in equipements)})

@app.route('/health')
def health():
    return jsonify({'status': 'OK'})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
