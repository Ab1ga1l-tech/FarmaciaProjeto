from flask import Flask, render_template, request, redirect, url_for, jsonify
from datetime import datetime
from models import db, Item, Lote, Alerta  # importa os modelos

app = Flask(__name__)
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///database.db'
db.init_app(app)

@app.route('/')
def index():
    itens = Item.query.all()
    return render_template('index.html', itens=itens)


if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)

