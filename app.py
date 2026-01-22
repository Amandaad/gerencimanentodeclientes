from flask import Flask, render_template, request, redirect, url_for, session, flash
from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash
from functools import wraps
from datetime import datetime

app = Flask(__name__)
app.config['SECRET_KEY'] = 'sua_chave_secreta_aqui_123'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///clientes.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

db = SQLAlchemy(app)

# Modelo de Usuário
class Usuario(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    username = db.Column(db.String(80), unique=True, nullable=False)
    password = db.Column(db.String(255), nullable=False)
    
    def set_password(self, password):
        self.password = generate_password_hash(password)
    
    def check_password(self, password):
        return check_password_hash(self.password, password)

# Modelo de Cliente
class Cliente(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(120), nullable=False)
    valor = db.Column(db.Float, nullable=False)
    forma_pagamento = db.Column(db.String(50), nullable=False)  # 'Cartão', 'Dinheiro'
    observacao = db.Column(db.Text)
    data_criacao = db.Column(db.DateTime, default=datetime.now)
    usuario_id = db.Column(db.Integer, db.ForeignKey('usuario.id'), nullable=False)
    usuario = db.relationship('Usuario', backref=db.backref('clientes', lazy=True))

# Decorator para verificar login
def login_required(f):
    @wraps(f)
    def decorated_function(*args, **kwargs):
        if 'user_id' not in session:
            flash('Por favor, faça login primeiro', 'warning')
            return redirect(url_for('login'))
        return f(*args, **kwargs)
    return decorated_function

# Rota: Home (Redireciona para login se não autenticado)
@app.route('/')
def index():
    if 'user_id' in session:
        return redirect(url_for('dashboard'))
    return redirect(url_for('login'))

# Rota: Cadastro
@app.route('/cadastro', methods=['GET', 'POST'])
def cadastro():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        password_confirm = request.form.get('password_confirm')
        
        if not username or not password:
            flash('Usuário e senha são obrigatórios', 'danger')
            return redirect(url_for('cadastro'))
        
        if password != password_confirm:
            flash('As senhas não coincidem', 'danger')
            return redirect(url_for('cadastro'))
        
        if Usuario.query.filter_by(username=username).first():
            flash('Este usuário já existe', 'danger')
            return redirect(url_for('cadastro'))
        
        novo_usuario = Usuario(username=username)
        novo_usuario.set_password(password)
        db.session.add(novo_usuario)
        db.session.commit()
        
        flash('Cadastro realizado com sucesso! Faça login', 'success')
        return redirect(url_for('login'))
    
    return render_template('cadastro.html')

# Rota: Login
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        username = request.form.get('username')
        password = request.form.get('password')
        
        usuario = Usuario.query.filter_by(username=username).first()
        
        if usuario and usuario.check_password(password):
            session['user_id'] = usuario.id
            session['username'] = usuario.username
            flash(f'Bem-vindo, {username}!', 'success')
            return redirect(url_for('dashboard'))
        else:
            flash('Usuário ou senha inválidos', 'danger')
    
    return render_template('login.html')

# Rota: Dashboard (Listar clientes)
@app.route('/dashboard')
@login_required
def dashboard():
    clientes = Cliente.query.filter_by(usuario_id=session['user_id']).all()
    total = sum(cliente.valor for cliente in clientes)
    
    return render_template('dashboard.html', clientes=clientes, total=total)

# Rota: Adicionar Cliente
@app.route('/adicionar', methods=['GET', 'POST'])
@login_required
def adicionar_cliente():
    if request.method == 'POST':
        nome = request.form.get('nome')
        valor = request.form.get('valor')
        forma_pagamento = request.form.get('forma_pagamento')
        observacao = request.form.get('observacao')
        
        if not nome or not valor or not forma_pagamento:
            flash('Nome, valor e forma de pagamento são obrigatórios', 'danger')
            return redirect(url_for('adicionar_cliente'))
        
        try:
            valor = float(valor)
        except ValueError:
            flash('Valor deve ser um número', 'danger')
            return redirect(url_for('adicionar_cliente'))
        
        novo_cliente = Cliente(
            nome=nome,
            valor=valor,
            forma_pagamento=forma_pagamento,
            observacao=observacao,
            usuario_id=session['user_id']
        )
        
        db.session.add(novo_cliente)
        db.session.commit()
        
        flash('Cliente adicionado com sucesso!', 'success')
        return redirect(url_for('dashboard'))
    
    return render_template('adicionar.html')

# Rota: Editar Cliente
@app.route('/editar/<int:id>', methods=['GET', 'POST'])
@login_required
def editar_cliente(id):
    cliente = Cliente.query.get_or_404(id)
    
    if cliente.usuario_id != session['user_id']:
        flash('Acesso não autorizado', 'danger')
        return redirect(url_for('dashboard'))
    
    if request.method == 'POST':
        cliente.nome = request.form.get('nome')
        cliente.valor = float(request.form.get('valor'))
        cliente.forma_pagamento = request.form.get('forma_pagamento')
        cliente.observacao = request.form.get('observacao')
        
        db.session.commit()
        flash('Cliente atualizado com sucesso!', 'success')
        return redirect(url_for('dashboard'))
    
    return render_template('editar.html', cliente=cliente)

# Rota: Deletar Cliente
@app.route('/deletar/<int:id>')
@login_required
def deletar_cliente(id):
    cliente = Cliente.query.get_or_404(id)
    
    if cliente.usuario_id != session['user_id']:
        flash('Acesso não autorizado', 'danger')
        return redirect(url_for('dashboard'))
    
    db.session.delete(cliente)
    db.session.commit()
    flash('Cliente deletado com sucesso!', 'success')
    return redirect(url_for('dashboard'))

# Rota: Logout
@app.route('/logout')
def logout():
    session.clear()
    flash('Você saiu da conta', 'info')
    return redirect(url_for('login'))

# Criar tabelas
with app.app_context():
    db.create_all()

if __name__ == '__main__':
    app.run(debug=True, host='127.0.0.1', port=5000)
