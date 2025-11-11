from flask_sqlalchemy import SQLAlchemy
from datetime import datetime

db = SQLAlchemy()

# ======================================================
# MODELO: Item
# ======================================================
class Item(db.Model):
    __tablename__ = 'itens'

    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(120), nullable=False)
    codigo = db.Column(db.String(50), unique=True, nullable=False)
    tipo = db.Column(db.String(50))  # "medicamento" ou "material"
    fabricante = db.Column(db.String(120))
    custo = db.Column(db.Float)
    estoque_minimo = db.Column(db.Integer, default=0)

    # Campos específicos para medicamentos
    principio_ativo = db.Column(db.String(120))
    dosagem = db.Column(db.String(50))
    forma_farmaceutica = db.Column(db.String(50))
    via_administracao = db.Column(db.String(50))
    armazenamento = db.Column(db.String(120))

    # Relacionamento com os lotes
    lotes = db.relationship('Lote', backref='item', cascade="all, delete-orphan")

    def __repr__(self):
        return f"<Item {self.nome} ({self.codigo})>"


# ======================================================
# MODELO: Lote
# ======================================================
class Lote(db.Model):
    __tablename__ = 'lotes'

    id = db.Column(db.Integer, primary_key=True)
    item_id = db.Column(db.Integer, db.ForeignKey('itens.id'), nullable=False)
    lote = db.Column(db.String(50), nullable=False)
    quantidade = db.Column(db.Integer, nullable=False)
    validade = db.Column(db.Date, nullable=False)
    data_entrada = db.Column(db.DateTime, default=datetime.utcnow)

    def dias_para_vencer(self):
        """Retorna quantos dias faltam para o lote vencer."""
        return (self.validade - datetime.now().date()).days

    def __repr__(self):
        return f"<Lote {self.lote} - {self.item.nome}>"


# ======================================================
# MODELO: Alerta (opcional, para registrar histórico)
# ======================================================
class Alerta(db.Model):
    __tablename__ = 'alertas'

    id = db.Column(db.Integer, primary_key=True)
    tipo = db.Column(db.String(50))  # 'estoque_baixo' ou 'vencimento'
    mensagem = db.Column(db.String(255))
    data_criacao = db.Column(db.DateTime, default=datetime.utcnow)
    item_id = db.Column(db.Integer, db.ForeignKey('itens.id'))

    item = db.relationship('Item', backref='alertas')

    def __repr__(self):
        return f"<Alerta {self.tipo} - {self.item.nome}>"
