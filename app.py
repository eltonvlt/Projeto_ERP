from flask import Flask, render_template, request, redirect, url_for, flash, jsonify, session
from flask_sqlalchemy import SQLAlchemy
from flask_bcrypt import Bcrypt
from datetime import datetime, timedelta
import jwt
import os
from functools import wraps

app = Flask(__name__)
app.config['SECRET_KEY'] = 'sua_chave_secreta_muito_segura_aqui_2024'
app.config['SQLALCHEMY_DATABASE_URI'] = 'sqlite:///erp.db'
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False
app.config['JWT_SECRET_KEY'] = 'jwt_chave_secreta_super_segura_2024'
app.config['JWT_ACCESS_TOKEN_EXPIRES'] = timedelta(hours=24)

db = SQLAlchemy(app)
bcrypt = Bcrypt(app)

# Modelos do banco de dados - Sistema de Hierarquia

class Administrador(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    senha_hash = db.Column(db.String(128), nullable=False)
    ativo = db.Column(db.Boolean, default=True)
    data_cadastro = db.Column(db.DateTime, default=datetime.utcnow)
    
    def set_senha(self, senha):
        self.senha_hash = bcrypt.generate_password_hash(senha).decode('utf-8')
    
    def verificar_senha(self, senha):
        return bcrypt.check_password_hash(self.senha_hash, senha)
    
    def __repr__(self):
        return f'<Administrador {self.nome}>'

class Empresa(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(100), nullable=False)
    cnpj = db.Column(db.String(18), unique=True, nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    senha_hash = db.Column(db.String(128), nullable=False)
    telefone = db.Column(db.String(20), nullable=True)
    endereco = db.Column(db.Text, nullable=True)
    ativa = db.Column(db.Boolean, default=True)
    administrador_id = db.Column(db.Integer, db.ForeignKey('administrador.id'), nullable=False)
    data_cadastro = db.Column(db.DateTime, default=datetime.utcnow)
    
    administrador = db.relationship('Administrador', backref=db.backref('empresas', lazy=True))
    profissionais = db.relationship('Profissional', backref='empresa', lazy=True)
    
    def set_senha(self, senha):
        self.senha_hash = bcrypt.generate_password_hash(senha).decode('utf-8')
    
    def verificar_senha(self, senha):
        return bcrypt.check_password_hash(self.senha_hash, senha)
    
    def __repr__(self):
        return f'<Empresa {self.nome}>'

class Profissional(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    senha_hash = db.Column(db.String(128), nullable=False)
    telefone = db.Column(db.String(20), nullable=True)
    especialidade = db.Column(db.String(100), nullable=True)
    ativo = db.Column(db.Boolean, default=True)
    empresa_id = db.Column(db.Integer, db.ForeignKey('empresa.id'), nullable=False)
    data_cadastro = db.Column(db.DateTime, default=datetime.utcnow)
    
    usuarios = db.relationship('Usuario', backref='profissional', lazy=True)
    
    def set_senha(self, senha):
        self.senha_hash = bcrypt.generate_password_hash(senha).decode('utf-8')
    
    def verificar_senha(self, senha):
        return bcrypt.check_password_hash(self.senha_hash, senha)
    
    def __repr__(self):
        return f'<Profissional {self.nome}>'

class Usuario(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    senha_hash = db.Column(db.String(128), nullable=False)
    telefone = db.Column(db.String(20), nullable=True)
    endereco = db.Column(db.Text, nullable=True)
    ativo = db.Column(db.Boolean, default=True)
    profissional_id = db.Column(db.Integer, db.ForeignKey('profissional.id'), nullable=False)
    data_cadastro = db.Column(db.DateTime, default=datetime.utcnow)
    
    def set_senha(self, senha):
        self.senha_hash = bcrypt.generate_password_hash(senha).decode('utf-8')
    
    def verificar_senha(self, senha):
        return bcrypt.check_password_hash(self.senha_hash, senha)
    
    def __repr__(self):
        return f'<Usuario {self.nome}>'

# Modelos originais do ERP (agora vinculados à hierarquia)
class Cliente(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(100), nullable=False)
    email = db.Column(db.String(120), unique=True, nullable=False)
    telefone = db.Column(db.String(20), nullable=True)
    endereco = db.Column(db.Text, nullable=True)
    usuario_id = db.Column(db.Integer, db.ForeignKey('usuario.id'), nullable=True)
    data_cadastro = db.Column(db.DateTime, default=datetime.utcnow)
    
    usuario = db.relationship('Usuario', backref=db.backref('clientes', lazy=True))
    
    def __repr__(self):
        return f'<Cliente {self.nome}>'

class Produto(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    nome = db.Column(db.String(100), nullable=False)
    descricao = db.Column(db.Text, nullable=True)
    preco = db.Column(db.Float, nullable=False)
    estoque = db.Column(db.Integer, default=0)
    categoria = db.Column(db.String(50), nullable=True)
    empresa_id = db.Column(db.Integer, db.ForeignKey('empresa.id'), nullable=True)
    data_cadastro = db.Column(db.DateTime, default=datetime.utcnow)
    
    empresa = db.relationship('Empresa', backref=db.backref('produtos', lazy=True))
    
    def __repr__(self):
        return f'<Produto {self.nome}>'

class Venda(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    cliente_id = db.Column(db.Integer, db.ForeignKey('cliente.id'), nullable=False)
    produto_id = db.Column(db.Integer, db.ForeignKey('produto.id'), nullable=False)
    quantidade = db.Column(db.Integer, nullable=False)
    preco_unitario = db.Column(db.Float, nullable=False)
    total = db.Column(db.Float, nullable=False)
    profissional_id = db.Column(db.Integer, db.ForeignKey('profissional.id'), nullable=True)
    data_venda = db.Column(db.DateTime, default=datetime.utcnow)
    
    cliente = db.relationship('Cliente', backref=db.backref('vendas', lazy=True))
    produto = db.relationship('Produto', backref=db.backref('vendas', lazy=True))
    profissional = db.relationship('Profissional', backref=db.backref('vendas', lazy=True))
    
    def __repr__(self):
        return f'<Venda {self.id}>'

class AnalisePsicologica(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    usuario_id = db.Column(db.Integer, db.ForeignKey('usuario.id'), nullable=False)
    profissional_id = db.Column(db.Integer, db.ForeignKey('profissional.id'), nullable=False)
    
    # 1. Identificação do Paciente
    nome_completo = db.Column(db.String(200), nullable=False)
    idade = db.Column(db.Integer, nullable=True)
    data_nascimento = db.Column(db.Date, nullable=True)
    sexo_genero = db.Column(db.String(50), nullable=True)
    estado_civil = db.Column(db.String(50), nullable=True)
    profissao_ocupacao = db.Column(db.String(100), nullable=True)
    escolaridade = db.Column(db.String(100), nullable=True)
    contato_endereco = db.Column(db.Text, nullable=True)
    responsaveis = db.Column(db.Text, nullable=True)
    
    # 2. Motivo da Consulta / Queixa Principal
    motivo_consulta = db.Column(db.Text, nullable=True)
    queixas_psicologicas = db.Column(db.Text, nullable=True)
    duracao_sintomas = db.Column(db.String(100), nullable=True)
    intensidade_sintomas = db.Column(db.String(100), nullable=True)
    quem_percebeu = db.Column(db.String(200), nullable=True)
    
    # 3. História Clínica e Psiquiátrica
    historico_doencas = db.Column(db.Text, nullable=True)
    medicamentos_atuais = db.Column(db.Text, nullable=True)
    internacoes_cirurgias = db.Column(db.Text, nullable=True)
    historico_transtornos = db.Column(db.Text, nullable=True)
    uso_substancias = db.Column(db.Text, nullable=True)
    tentativas_suicidio = db.Column(db.Text, nullable=True)
    
    # 4. Histórico Psicossocial
    relacoes_familiares = db.Column(db.Text, nullable=True)
    historia_infancia = db.Column(db.Text, nullable=True)
    eventos_traumaticos = db.Column(db.Text, nullable=True)
    historico_perdas = db.Column(db.Text, nullable=True)
    rede_apoio = db.Column(db.Text, nullable=True)
    
    # 5. Funcionamento Cognitivo e Emocional
    funcionamento_cognitivo = db.Column(db.Text, nullable=True)
    estabilidade_emocional = db.Column(db.Text, nullable=True)
    distorcoes_cognitivas = db.Column(db.Text, nullable=True)
    autoimagem_autoestima = db.Column(db.Text, nullable=True)
    
    # 6. Comportamentos e Habilidades Sociais
    relacionamentos_pessoas = db.Column(db.Text, nullable=True)
    habilidades_comunicacao = db.Column(db.Text, nullable=True)
    padroes_comportamento = db.Column(db.Text, nullable=True)
    comportamentos_risco = db.Column(db.Text, nullable=True)
    
    # 7. Rotina e Hábito de Vida
    qualidade_sono = db.Column(db.Text, nullable=True)
    alimentacao = db.Column(db.Text, nullable=True)
    atividades_lazer = db.Column(db.Text, nullable=True)
    rotina_trabalho_estudo = db.Column(db.Text, nullable=True)
    atividade_fisica = db.Column(db.Text, nullable=True)
    
    # 8. Aspectos Culturais e Espirituais
    crencas_religiosas = db.Column(db.Text, nullable=True)
    valores_pessoais = db.Column(db.Text, nullable=True)
    influencia_cultural = db.Column(db.Text, nullable=True)
    
    # 9. Avaliações Psicológicas e Testes
    testes_psicometricos = db.Column(db.Text, nullable=True)
    observacoes_clinicas = db.Column(db.Text, nullable=True)
    escalas_padronizadas = db.Column(db.Text, nullable=True)
    comportamento_nao_verbal = db.Column(db.Text, nullable=True)
    
    # 10. Diagnóstico Psicológico
    hipoteses_diagnosticas = db.Column(db.Text, nullable=True)
    diagnostico_diferencial = db.Column(db.Text, nullable=True)
    
    # 11. Plano Terapêutico
    objetivos_intervencao = db.Column(db.Text, nullable=True)
    abordagem_teorica = db.Column(db.Text, nullable=True)
    frequencia_tratamento = db.Column(db.String(100), nullable=True)
    intervencoes_prioritarias = db.Column(db.Text, nullable=True)
    
    # Campos de controle
    data_criacao = db.Column(db.DateTime, default=datetime.utcnow)
    data_atualizacao = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    status = db.Column(db.String(20), default='Em Andamento')  # Em Andamento, Concluída, Arquivada
    
    # Relacionamentos
    usuario = db.relationship('Usuario', backref=db.backref('analises_psicologicas', lazy=True))
    profissional = db.relationship('Profissional', backref=db.backref('analises_psicologicas', lazy=True))
    
    def __repr__(self):
        return f'<AnalisePsicologica {self.id} - {self.usuario.nome}>'

class Acompanhamento(db.Model):
    id = db.Column(db.Integer, primary_key=True)
    usuario_id = db.Column(db.Integer, db.ForeignKey('usuario.id'), nullable=False)
    profissional_id = db.Column(db.Integer, db.ForeignKey('profissional.id'), nullable=False)
    
    # 📋 Informações Pessoais
    nome_completo = db.Column(db.String(200), nullable=False)
    data_nascimento = db.Column(db.Date, nullable=True)
    idade = db.Column(db.Integer, nullable=True)
    genero_identidade = db.Column(db.String(100), nullable=True)
    estado_civil = db.Column(db.String(50), nullable=True)
    contato_telefone = db.Column(db.String(20), nullable=True)
    contato_email = db.Column(db.String(100), nullable=True)
    endereco = db.Column(db.Text, nullable=True)
    responsavel_nome = db.Column(db.String(200), nullable=True)
    responsavel_contato = db.Column(db.String(100), nullable=True)
    
    # 🧠 Informações Clínicas / Psicológicas
    queixa_principal = db.Column(db.Text, nullable=True)
    sintomas_atuais = db.Column(db.Text, nullable=True)
    diagnostico_cid = db.Column(db.String(100), nullable=True)
    diagnostico_dsm = db.Column(db.String(100), nullable=True)
    historico_psicoterapia = db.Column(db.Text, nullable=True)
    medicacoes_psicotropicas = db.Column(db.Text, nullable=True)
    internacoes_psiquiatricas = db.Column(db.Text, nullable=True)
    doencas_cronicas = db.Column(db.Text, nullable=True)
    medicamentos_continuos = db.Column(db.Text, nullable=True)
    
    # 🧬 Histórico Pessoal e Familiar
    historico_familiar_transtornos = db.Column(db.Text, nullable=True)
    relacoes_familiares = db.Column(db.Text, nullable=True)
    experiencias_traumaticas = db.Column(db.Text, nullable=True)
    uso_substancias = db.Column(db.Text, nullable=True)
    
    # 📚 Aspectos Psicossociais
    escolaridade = db.Column(db.String(100), nullable=True)
    ocupacao_trabalho = db.Column(db.String(200), nullable=True)
    rede_apoio = db.Column(db.Text, nullable=True)
    situacao_financeira = db.Column(db.String(100), nullable=True)
    religiao_espiritualidade = db.Column(db.Text, nullable=True)
    
    # 📈 Acompanhamento Terapêutico
    data_inicio_acompanhamento = db.Column(db.Date, nullable=True)
    frequencia_sessoes = db.Column(db.String(100), nullable=True)
    intervencoes_realizadas = db.Column(db.Text, nullable=True)
    tecnicas_utilizadas = db.Column(db.Text, nullable=True)
    evolucao_paciente = db.Column(db.Text, nullable=True)
    metas_terapeuticas = db.Column(db.Text, nullable=True)
    encaminhamentos = db.Column(db.Text, nullable=True)
    
    # 🗂️ Documentação / Registros
    ficha_anamnese = db.Column(db.Text, nullable=True)
    termo_consentimento = db.Column(db.Boolean, default=False)
    ficha_evolucao_sessoes = db.Column(db.Text, nullable=True)
    escalas_psicologicas = db.Column(db.Text, nullable=True)
    plano_terapeutico = db.Column(db.Text, nullable=True)
    
    # Campos de controle
    data_criacao = db.Column(db.DateTime, default=datetime.utcnow)
    data_atualizacao = db.Column(db.DateTime, default=datetime.utcnow, onupdate=datetime.utcnow)
    status = db.Column(db.String(20), default='Ativo')  # Ativo, Inativo, Finalizado
    
    # Relacionamentos
    usuario = db.relationship('Usuario', backref=db.backref('acompanhamentos', lazy=True))
    profissional = db.relationship('Profissional', backref=db.backref('acompanhamentos', lazy=True))
    
    def __repr__(self):
        return f'<Acompanhamento {self.id} - {self.usuario.nome}>'

# Funções de autenticação e middleware

def gerar_token(user_id, user_type):
    """Gera token JWT para usuário"""
    payload = {
        'user_id': user_id,
        'user_type': user_type,
        'exp': datetime.utcnow() + app.config['JWT_ACCESS_TOKEN_EXPIRES']
    }
    return jwt.encode(payload, app.config['JWT_SECRET_KEY'], algorithm='HS256')

def verificar_token(token):
    """Verifica e decodifica token JWT"""
    try:
        payload = jwt.decode(token, app.config['JWT_SECRET_KEY'], algorithms=['HS256'])
        return payload
    except jwt.ExpiredSignatureError:
        return None
    except jwt.InvalidTokenError:
        return None

def login_required(f):
    """Decorator para verificar se usuário está logado"""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        token = session.get('token')
        if not token:
            flash('Você precisa fazer login para acessar esta página.', 'error')
            return redirect(url_for('login'))
        
        payload = verificar_token(token)
        if not payload:
            session.pop('token', None)
            flash('Sessão expirada. Faça login novamente.', 'error')
            return redirect(url_for('login'))
        
        return f(*args, **kwargs)
    return decorated_function

def admin_required(f):
    """Decorator para verificar se usuário é administrador"""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        token = session.get('token')
        if not token:
            flash('Acesso negado. Login necessário.', 'error')
            return redirect(url_for('login'))
        
        payload = verificar_token(token)
        if not payload or payload.get('user_type') != 'admin':
            flash('Acesso negado. Permissão de administrador necessária.', 'error')
            return redirect(url_for('index'))
        
        return f(*args, **kwargs)
    return decorated_function

def empresa_required(f):
    """Decorator para verificar se usuário é empresa ou superior"""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        token = session.get('token')
        if not token:
            flash('Acesso negado. Login necessário.', 'error')
            return redirect(url_for('login'))
        
        payload = verificar_token(token)
        if not payload or payload.get('user_type') not in ['admin', 'empresa']:
            flash('Acesso negado. Permissão de empresa necessária.', 'error')
            return redirect(url_for('index'))
        
        return f(*args, **kwargs)
    return decorated_function

def profissional_required(f):
    """Decorator para verificar se usuário é profissional ou superior"""
    @wraps(f)
    def decorated_function(*args, **kwargs):
        token = session.get('token')
        if not token:
            flash('Acesso negado. Login necessário.', 'error')
            return redirect(url_for('login'))
        
        payload = verificar_token(token)
        if not payload or payload.get('user_type') not in ['admin', 'empresa', 'profissional']:
            flash('Acesso negado. Permissão de profissional necessária.', 'error')
            return redirect(url_for('index'))
        
        return f(*args, **kwargs)
    return decorated_function

def get_current_user():
    """Retorna informações do usuário atual"""
    token = session.get('token')
    if not token:
        return None
    
    payload = verificar_token(token)
    if not payload:
        return None
    
    user_type = payload.get('user_type')
    user_id = payload.get('user_id')
    
    if user_type == 'admin':
        return Administrador.query.get(user_id)
    elif user_type == 'empresa':
        return Empresa.query.get(user_id)
    elif user_type == 'profissional':
        return Profissional.query.get(user_id)
    elif user_type == 'usuario':
        return Usuario.query.get(user_id)
    
    return None

# Rotas de autenticação
@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form['email']
        senha = request.form['senha']
        tipo_usuario = request.form['tipo_usuario']
        
        user = None
        user_type = None
        
        if tipo_usuario == 'admin':
            user = Administrador.query.filter_by(email=email, ativo=True).first()
            user_type = 'admin'
        elif tipo_usuario == 'empresa':
            user = Empresa.query.filter_by(email=email, ativa=True).first()
            user_type = 'empresa'
        elif tipo_usuario == 'profissional':
            user = Profissional.query.filter_by(email=email, ativo=True).first()
            user_type = 'profissional'
        elif tipo_usuario == 'usuario':
            user = Usuario.query.filter_by(email=email, ativo=True).first()
            user_type = 'usuario'
        
        if user and hasattr(user, 'verificar_senha') and user.verificar_senha(senha):
            token = gerar_token(user.id, user_type)
            session['token'] = token
            session['user_type'] = user_type
            session['user_id'] = user.id
            
            flash(f'Bem-vindo(a), {user.nome}!', 'success')
            return redirect(url_for('index'))
        else:
            flash('Email ou senha incorretos.', 'error')
    
    return render_template('login.html')

@app.route('/logout')
def logout():
    session.clear()
    flash('Logout realizado com sucesso.', 'success')
    return redirect(url_for('login'))

# Rotas principais
@app.route('/')
@login_required
def index():
    current_user = get_current_user()
    user_type = session.get('user_type')
    
    # Estatísticas baseadas no tipo de usuário
    stats = {}
    empresas = []
    
    if user_type == 'admin':
        stats['total_empresas'] = Empresa.query.count()
        stats['total_profissionais'] = Profissional.query.count()
        stats['total_usuarios'] = Usuario.query.count()
        stats['total_vendas'] = Venda.query.count()
        empresas = Empresa.query.all()  # Carregar empresas para o dashboard
    elif user_type == 'empresa':
        stats['total_profissionais'] = Profissional.query.filter_by(empresa_id=current_user.id).count()
        stats['total_usuarios'] = Usuario.query.join(Profissional).filter(Profissional.empresa_id == current_user.id).count()
        stats['total_produtos'] = Produto.query.filter_by(empresa_id=current_user.id).count()
        stats['total_vendas'] = Venda.query.join(Produto).filter(Produto.empresa_id == current_user.id).count()
    elif user_type == 'profissional':
        stats['total_usuarios'] = Usuario.query.filter_by(profissional_id=current_user.id).count()
        stats['total_clientes'] = Cliente.query.filter_by(usuario_id=current_user.usuarios[0].id if current_user.usuarios else None).count()
        stats['total_vendas'] = Venda.query.filter_by(profissional_id=current_user.id).count()
    else:  # usuario
        stats['total_clientes'] = Cliente.query.filter_by(usuario_id=current_user.id).count()
        stats['total_vendas'] = Venda.query.join(Cliente).filter(Cliente.usuario_id == current_user.id).count()
    
    return render_template('index.html', 
                         stats=stats, 
                         current_user=current_user, 
                         user_type=user_type,
                         empresas=empresas)

@app.route('/clientes')
@login_required
def clientes():
    current_user = get_current_user()
    user_type = session.get('user_type')
    
    if user_type == 'admin':
        clientes = Cliente.query.all()
    elif user_type == 'empresa':
        clientes = Cliente.query.join(Usuario).join(Profissional).filter(Profissional.empresa_id == current_user.id).all()
    elif user_type == 'profissional':
        clientes = Cliente.query.join(Usuario).filter(Usuario.profissional_id == current_user.id).all()
    else:  # usuario
        clientes = Cliente.query.filter_by(usuario_id=current_user.id).all()
    
    return render_template('clientes.html', clientes=clientes)

@app.route('/clientes/novo', methods=['GET', 'POST'])
def novo_cliente():
    if request.method == 'POST':
        cliente = Cliente(
            nome=request.form['nome'],
            email=request.form['email'],
            telefone=request.form['telefone'],
            endereco=request.form['endereco']
        )
        db.session.add(cliente)
        db.session.commit()
        flash('Cliente cadastrado com sucesso!', 'success')
        return redirect(url_for('clientes'))
    return render_template('novo_cliente.html')

@app.route('/produtos')
def produtos():
    produtos = Produto.query.all()
    return render_template('produtos.html', produtos=produtos)

@app.route('/produtos/novo', methods=['GET', 'POST'])
def novo_produto():
    if request.method == 'POST':
        produto = Produto(
            nome=request.form['nome'],
            descricao=request.form['descricao'],
            preco=float(request.form['preco']),
            estoque=int(request.form['estoque']),
            categoria=request.form['categoria']
        )
        db.session.add(produto)
        db.session.commit()
        flash('Produto cadastrado com sucesso!', 'success')
        return redirect(url_for('produtos'))
    return render_template('novo_produto.html')

@app.route('/vendas')
def vendas():
    vendas = Venda.query.join(Cliente).join(Produto).all()
    return render_template('vendas.html', vendas=vendas)

@app.route('/vendas/nova', methods=['GET', 'POST'])
def nova_venda():
    if request.method == 'POST':
        cliente_id = int(request.form['cliente_id'])
        produto_id = int(request.form['produto_id'])
        quantidade = int(request.form['quantidade'])
        
        produto = Produto.query.get(produto_id)
        if produto.estoque < quantidade:
            flash('Estoque insuficiente!', 'error')
            return redirect(url_for('nova_venda'))
        
        total = quantidade * produto.preco
        
        venda = Venda(
            cliente_id=cliente_id,
            produto_id=produto_id,
            quantidade=quantidade,
            preco_unitario=produto.preco,
            total=total
        )
        
        produto.estoque -= quantidade
        
        db.session.add(venda)
        db.session.commit()
        flash('Venda realizada com sucesso!', 'success')
        return redirect(url_for('vendas'))
    
    clientes = Cliente.query.all()
    produtos = Produto.query.all()
    return render_template('nova_venda.html', clientes=clientes, produtos=produtos)

# Rotas de cadastro hierárquico

@app.route('/admin')
@admin_required
def admin_dashboard():
    """Painel administrativo principal"""
    current_user = get_current_user()
    
    # Estatísticas administrativas
    stats = {
        'total_empresas': Empresa.query.count(),
        'total_profissionais': Profissional.query.count(),
        'total_usuarios': Usuario.query.count(),
        'total_vendas': Venda.query.count(),
        'empresas_ativas': Empresa.query.filter_by(ativa=True).count(),
        'empresas_inativas': Empresa.query.filter_by(ativa=False).count()
    }
    
    # Empresas recentes
    empresas_recentes = Empresa.query.order_by(Empresa.data_cadastro.desc()).limit(5).all()
    
    # Estatísticas de vendas do mês
    from datetime import datetime
    vendas_mes = Venda.query.filter(
        Venda.data_venda >= datetime.utcnow().replace(day=1)
    ).count()
    
    return render_template('admin/dashboard.html',
                         stats=stats,
                         empresas_recentes=empresas_recentes,
                         vendas_mes=vendas_mes,
                         current_user=current_user)

@app.route('/admin/empresas')
@admin_required
def admin_empresas():
    empresas = Empresa.query.all()
    total_profissionais = sum(len(empresa.profissionais) for empresa in empresas)
    empresas_ativas = len([e for e in empresas if e.ativa])
    
    return render_template('admin/empresas.html', 
                         empresas=empresas,
                         total_profissionais=total_profissionais,
                         empresas_ativas=empresas_ativas)

@app.route('/admin/empresas/<int:id>/editar', methods=['GET', 'POST'])
@admin_required
def admin_editar_empresa(id):
    empresa = Empresa.query.get_or_404(id)
    
    if request.method == 'POST':
        empresa.nome = request.form['nome']
        empresa.cnpj = request.form['cnpj']
        empresa.email = request.form['email']
        empresa.telefone = request.form['telefone']
        empresa.endereco = request.form['endereco']
        empresa.ativa = 'ativa' in request.form
        
        # Atualizar senha apenas se fornecida
        if request.form['senha']:
            empresa.set_senha(request.form['senha'])
        
        db.session.commit()
        flash('Empresa atualizada com sucesso!', 'success')
        return redirect(url_for('admin_empresas'))
    
    return render_template('admin/editar_empresa.html', empresa=empresa)

@app.route('/admin/empresas/<int:id>/detalhes')
@admin_required
def admin_detalhes_empresa(id):
    empresa = Empresa.query.get_or_404(id)
    profissionais = Profissional.query.filter_by(empresa_id=id).all()
    total_usuarios = Usuario.query.join(Profissional).filter(Profissional.empresa_id == id).count()
    total_vendas = Venda.query.join(Produto).filter(Produto.empresa_id == id).count()
    
    return render_template('admin/detalhes_empresa.html', 
                         empresa=empresa, 
                         profissionais=profissionais,
                         total_usuarios=total_usuarios,
                         total_vendas=total_vendas)

@app.route('/admin/empresas/nova', methods=['GET', 'POST'])
@admin_required
def admin_nova_empresa():
    if request.method == 'POST':
        empresa = Empresa(
            nome=request.form['nome'],
            cnpj=request.form['cnpj'],
            email=request.form['email'],
            telefone=request.form['telefone'],
            endereco=request.form['endereco'],
            administrador_id=session['user_id']
        )
        empresa.set_senha(request.form['senha'])
        db.session.add(empresa)
        db.session.commit()
        flash('Empresa cadastrada com sucesso!', 'success')
        return redirect(url_for('admin_empresas'))
    return render_template('admin/nova_empresa.html')

# Rotas específicas para empresas
@app.route('/empresa/login', methods=['GET', 'POST'])
def empresa_login():
    if request.method == 'POST':
        email = request.form['email']
        senha = request.form['senha']
        
        empresa = Empresa.query.filter_by(email=email).first()
        
        if empresa and empresa.verificar_senha(senha) and empresa.ativa:
            token = gerar_token(empresa.id, 'empresa')
            session['token'] = token
            session['user_id'] = empresa.id
            session['user_type'] = 'empresa'
            session['user_name'] = empresa.nome
            
            flash(f'Bem-vindo(a), {empresa.nome}!', 'success')
            return redirect(url_for('empresa_dashboard'))
        else:
            flash('Email ou senha incorretos, ou empresa inativa.', 'error')
    
    return render_template('empresa/login.html')

@app.route('/empresa')
@login_required
def empresa_dashboard():
    current_user = get_current_user()
    user_type = session.get('user_type')
    
    # Verificar se é uma empresa
    if user_type != 'empresa':
        flash('Acesso negado. Esta área é exclusiva para empresas.', 'error')
        return redirect(url_for('login'))
    
    # Buscar dados da empresa
    empresa = Empresa.query.get(current_user.id)
    profissionais = Profissional.query.filter_by(empresa_id=empresa.id).all()
    total_usuarios = Usuario.query.join(Profissional).filter(Profissional.empresa_id == empresa.id).count()
    total_produtos = Produto.query.filter_by(empresa_id=empresa.id).count()
    total_vendas = Venda.query.join(Produto).filter(Produto.empresa_id == empresa.id).count()
    
    return render_template('empresa/dashboard.html', 
                         empresa=empresa,
                         profissionais=profissionais,
                         total_usuarios=total_usuarios,
                         total_produtos=total_produtos,
                         total_vendas=total_vendas)

@app.route('/empresa/usuarios')
@login_required
def empresa_usuarios():
    current_user = get_current_user()
    user_type = session.get('user_type')
    
    if user_type != 'empresa':
        flash('Acesso negado.', 'error')
        return redirect(url_for('login'))
    
    # Buscar todos os usuários dos profissionais da empresa
    empresa = Empresa.query.get(current_user.id)
    usuarios = Usuario.query.join(Profissional).filter(Profissional.empresa_id == empresa.id).all()
    
    return render_template('empresa/usuarios.html', usuarios=usuarios, empresa=empresa)

@app.route('/empresa/usuarios/novo', methods=['GET', 'POST'])
@login_required
def empresa_novo_usuario():
    current_user = get_current_user()
    user_type = session.get('user_type')
    
    if user_type != 'empresa':
        flash('Acesso negado.', 'error')
        return redirect(url_for('login'))
    
    empresa = Empresa.query.get(current_user.id)
    profissionais = Profissional.query.filter_by(empresa_id=empresa.id).all()
    
    if request.method == 'POST':
        profissional_id = request.form['profissional_id']
        
        # Verificar se o profissional pertence à empresa
        profissional = Profissional.query.filter_by(id=profissional_id, empresa_id=empresa.id).first()
        if not profissional:
            flash('Profissional inválido.', 'error')
            return redirect(url_for('empresa_novo_usuario'))
        
        usuario = Usuario(
            nome=request.form['nome'],
            email=request.form['email'],
            telefone=request.form['telefone'],
            endereco=request.form['endereco'],
            profissional_id=profissional_id
        )
        usuario.set_senha(request.form['senha'])
        
        db.session.add(usuario)
        db.session.commit()
        flash('Usuário cadastrado com sucesso!', 'success')
        return redirect(url_for('empresa_usuarios'))
    
    return render_template('empresa/novo_usuario.html', profissionais=profissionais, empresa=empresa)

# CRUD de Profissionais para Administradores
@app.route('/admin/empresas/<int:empresa_id>/profissionais')
@admin_required
def admin_empresa_profissionais(empresa_id):
    empresa = Empresa.query.get_or_404(empresa_id)
    profissionais = Profissional.query.filter_by(empresa_id=empresa_id).all()
    
    # Calcular estatísticas
    total_usuarios = sum(len(p.usuarios) for p in profissionais)
    profissionais_ativos = len([p for p in profissionais if p.ativo])
    
    # Profissionais cadastrados hoje
    from datetime import datetime, date
    hoje = date.today()
    cadastrados_hoje = len([p for p in profissionais if p.data_cadastro.date() == hoje])
    
    return render_template('admin/empresa_profissionais.html', 
                         empresa=empresa, 
                         profissionais=profissionais,
                         total_usuarios=total_usuarios,
                         profissionais_ativos=profissionais_ativos,
                         cadastrados_hoje=cadastrados_hoje)

@app.route('/admin/empresas/<int:empresa_id>/profissionais/novo', methods=['GET', 'POST'])
@admin_required
def admin_empresa_novo_profissional(empresa_id):
    empresa = Empresa.query.get_or_404(empresa_id)
    
    if request.method == 'POST':
        profissional = Profissional(
            nome=request.form['nome'],
            email=request.form['email'],
            telefone=request.form['telefone'],
            endereco=request.form['endereco'],
            empresa_id=empresa_id
        )
        profissional.set_senha(request.form['senha'])
        db.session.add(profissional)
        db.session.commit()
        flash('Profissional cadastrado com sucesso!', 'success')
        return redirect(url_for('admin_empresa_profissionais', empresa_id=empresa_id))
    
    return render_template('admin/empresa_novo_profissional.html', empresa=empresa)

@app.route('/admin/empresas/<int:empresa_id>/profissionais/<int:profissional_id>/editar', methods=['GET', 'POST'])
@admin_required
def admin_empresa_editar_profissional(empresa_id, profissional_id):
    empresa = Empresa.query.get_or_404(empresa_id)
    profissional = Profissional.query.filter_by(id=profissional_id, empresa_id=empresa_id).first_or_404()
    
    if request.method == 'POST':
        profissional.nome = request.form['nome']
        profissional.email = request.form['email']
        profissional.telefone = request.form['telefone']
        profissional.endereco = request.form['endereco']
        profissional.ativo = 'ativo' in request.form
        
        # Atualizar senha apenas se fornecida
        if request.form['senha']:
            profissional.set_senha(request.form['senha'])
        
        db.session.commit()
        flash('Profissional atualizado com sucesso!', 'success')
        return redirect(url_for('admin_empresa_profissionais', empresa_id=empresa_id))
    
    return render_template('admin/empresa_editar_profissional.html', 
                         empresa=empresa, 
                         profissional=profissional)

@app.route('/admin/empresas/<int:empresa_id>/profissionais/<int:profissional_id>/excluir', methods=['POST'])
@admin_required
def admin_empresa_excluir_profissional(empresa_id, profissional_id):
    empresa = Empresa.query.get_or_404(empresa_id)
    profissional = Profissional.query.filter_by(id=profissional_id, empresa_id=empresa_id).first_or_404()
    
    # Verificar se o profissional tem usuários associados
    if profissional.usuarios:
        flash('Não é possível excluir profissional com usuários associados.', 'error')
        return redirect(url_for('admin_empresa_profissionais', empresa_id=empresa_id))
    
    db.session.delete(profissional)
    db.session.commit()
    flash('Profissional excluído com sucesso!', 'success')
    return redirect(url_for('admin_empresa_profissionais', empresa_id=empresa_id))

@app.route('/empresa/profissionais')
@empresa_required
def empresa_profissionais():
    current_user = get_current_user()
    profissionais = Profissional.query.filter_by(empresa_id=current_user.id).all()
    return render_template('empresa/profissionais.html', profissionais=profissionais)

@app.route('/empresa/profissionais/novo', methods=['GET', 'POST'])
@empresa_required
def empresa_novo_profissional():
    if request.method == 'POST':
        profissional = Profissional(
            nome=request.form['nome'],
            email=request.form['email'],
            telefone=request.form['telefone'],
            especialidade=request.form['especialidade'],
            empresa_id=session['user_id']
        )
        profissional.set_senha(request.form['senha'])
        db.session.add(profissional)
        db.session.commit()
        flash('Profissional cadastrado com sucesso!', 'success')
        return redirect(url_for('empresa_profissionais'))
    return render_template('empresa/novo_profissional.html')

@app.route('/profissional/usuarios')
@profissional_required
def profissional_usuarios():
    current_user = get_current_user()
    usuarios = Usuario.query.filter_by(profissional_id=current_user.id).all()
    return render_template('profissional/usuarios.html', usuarios=usuarios)

@app.route('/profissional/usuarios/novo', methods=['GET', 'POST'])
@profissional_required
def profissional_novo_usuario():
    if request.method == 'POST':
        usuario = Usuario(
            nome=request.form['nome'],
            email=request.form['email'],
            telefone=request.form['telefone'],
            endereco=request.form['endereco'],
            profissional_id=session['user_id']
        )
        usuario.set_senha(request.form['senha'])
        db.session.add(usuario)
        db.session.commit()
        flash('Usuário cadastrado com sucesso!', 'success')
        return redirect(url_for('profissional_usuarios'))
    return render_template('profissional/novo_usuario.html')

@app.route('/profissional/usuarios/<int:usuario_id>/editar', methods=['GET', 'POST'])
@profissional_required
def profissional_editar_usuario(usuario_id):
    current_user = get_current_user()
    
    # Verificar se o usuário pertence ao profissional atual
    usuario = Usuario.query.filter_by(id=usuario_id, profissional_id=current_user.id).first_or_404()
    
    if request.method == 'POST':
        usuario.nome = request.form['nome']
        usuario.email = request.form['email']
        usuario.telefone = request.form['telefone']
        usuario.endereco = request.form['endereco']
        usuario.ativo = 'ativo' in request.form
        
        # Atualizar senha apenas se fornecida
        if request.form['senha']:
            usuario.set_senha(request.form['senha'])
        
        db.session.commit()
        flash('Usuário atualizado com sucesso!', 'success')
        return redirect(url_for('profissional_usuarios'))
    
    return render_template('profissional/editar_usuario.html', usuario=usuario)

@app.route('/profissional/usuarios/<int:usuario_id>/excluir', methods=['POST'])
@profissional_required
def profissional_excluir_usuario(usuario_id):
    current_user = get_current_user()
    
    # Verificar se o usuário pertence ao profissional atual
    usuario = Usuario.query.filter_by(id=usuario_id, profissional_id=current_user.id).first_or_404()
    
    # Verificar se o usuário tem clientes associados
    if usuario.clientes:
        flash('Não é possível excluir usuário com clientes associados.', 'error')
        return redirect(url_for('profissional_usuarios'))
    
    db.session.delete(usuario)
    db.session.commit()
    flash('Usuário excluído com sucesso!', 'success')
    return redirect(url_for('profissional_usuarios'))

@app.route('/profissional/usuarios/<int:usuario_id>/toggle-status', methods=['POST'])
@profissional_required
def profissional_toggle_status_usuario(usuario_id):
    current_user = get_current_user()
    
    # Verificar se o usuário pertence ao profissional atual
    usuario = Usuario.query.filter_by(id=usuario_id, profissional_id=current_user.id).first_or_404()
    
    usuario.ativo = not usuario.ativo
    db.session.commit()
    
    status = "ativado" if usuario.ativo else "desativado"
    flash(f'Usuário {status} com sucesso!', 'success')
    return redirect(url_for('profissional_usuarios'))

@app.route('/profissional/usuarios/<int:usuario_id>/analise-psicologica')
@profissional_required
def profissional_analise_psicologica(usuario_id):
    current_user = get_current_user()
    
    # Verificar se o usuário pertence ao profissional atual
    usuario = Usuario.query.filter_by(id=usuario_id, profissional_id=current_user.id).first_or_404()
    
    # Buscar análises psicológicas existentes
    analises = AnalisePsicologica.query.filter_by(usuario_id=usuario_id, profissional_id=current_user.id).order_by(AnalisePsicologica.data_criacao.desc()).all()
    
    return render_template('profissional/analise_psicologica.html', usuario=usuario, analises=analises)

@app.route('/profissional/usuarios/<int:usuario_id>/analise-psicologica/nova', methods=['GET', 'POST'])
@profissional_required
def profissional_nova_analise_psicologica(usuario_id):
    current_user = get_current_user()
    
    # Verificar se o usuário pertence ao profissional atual
    usuario = Usuario.query.filter_by(id=usuario_id, profissional_id=current_user.id).first_or_404()
    
    if request.method == 'POST':
        # Calcular idade se data de nascimento for fornecida
        idade = None
        if request.form.get('data_nascimento'):
            from datetime import datetime, date
            data_nasc = datetime.strptime(request.form['data_nascimento'], '%Y-%m-%d').date()
            hoje = date.today()
            idade = hoje.year - data_nasc.year - ((hoje.month, hoje.day) < (data_nasc.month, data_nasc.day))
        
        analise = AnalisePsicologica(
            usuario_id=usuario_id,
            profissional_id=current_user.id,
            
            # 1. Identificação do Paciente
            nome_completo=request.form['nome_completo'],
            idade=idade,
            data_nascimento=datetime.strptime(request.form['data_nascimento'], '%Y-%m-%d').date() if request.form.get('data_nascimento') else None,
            sexo_genero=request.form.get('sexo_genero'),
            estado_civil=request.form.get('estado_civil'),
            profissao_ocupacao=request.form.get('profissao_ocupacao'),
            escolaridade=request.form.get('escolaridade'),
            contato_endereco=request.form.get('contato_endereco'),
            responsaveis=request.form.get('responsaveis'),
            
            # 2. Motivo da Consulta / Queixa Principal
            motivo_consulta=request.form.get('motivo_consulta'),
            queixas_psicologicas=request.form.get('queixas_psicologicas'),
            duracao_sintomas=request.form.get('duracao_sintomas'),
            intensidade_sintomas=request.form.get('intensidade_sintomas'),
            quem_percebeu=request.form.get('quem_percebeu'),
            
            # 3. História Clínica e Psiquiátrica
            historico_doencas=request.form.get('historico_doencas'),
            medicamentos_atuais=request.form.get('medicamentos_atuais'),
            internacoes_cirurgias=request.form.get('internacoes_cirurgias'),
            historico_transtornos=request.form.get('historico_transtornos'),
            uso_substancias=request.form.get('uso_substancias'),
            tentativas_suicidio=request.form.get('tentativas_suicidio'),
            
            # 4. Histórico Psicossocial
            relacoes_familiares=request.form.get('relacoes_familiares'),
            historia_infancia=request.form.get('historia_infancia'),
            eventos_traumaticos=request.form.get('eventos_traumaticos'),
            historico_perdas=request.form.get('historico_perdas'),
            rede_apoio=request.form.get('rede_apoio'),
            
            # 5. Funcionamento Cognitivo e Emocional
            funcionamento_cognitivo=request.form.get('funcionamento_cognitivo'),
            estabilidade_emocional=request.form.get('estabilidade_emocional'),
            distorcoes_cognitivas=request.form.get('distorcoes_cognitivas'),
            autoimagem_autoestima=request.form.get('autoimagem_autoestima'),
            
            # 6. Comportamentos e Habilidades Sociais
            relacionamentos_pessoas=request.form.get('relacionamentos_pessoas'),
            habilidades_comunicacao=request.form.get('habilidades_comunicacao'),
            padroes_comportamento=request.form.get('padroes_comportamento'),
            comportamentos_risco=request.form.get('comportamentos_risco'),
            
            # 7. Rotina e Hábito de Vida
            qualidade_sono=request.form.get('qualidade_sono'),
            alimentacao=request.form.get('alimentacao'),
            atividades_lazer=request.form.get('atividades_lazer'),
            rotina_trabalho_estudo=request.form.get('rotina_trabalho_estudo'),
            atividade_fisica=request.form.get('atividade_fisica'),
            
            # 8. Aspectos Culturais e Espirituais
            crencas_religiosas=request.form.get('crencas_religiosas'),
            valores_pessoais=request.form.get('valores_pessoais'),
            influencia_cultural=request.form.get('influencia_cultural'),
            
            # 9. Avaliações Psicológicas e Testes
            testes_psicometricos=request.form.get('testes_psicometricos'),
            observacoes_clinicas=request.form.get('observacoes_clinicas'),
            escalas_padronizadas=request.form.get('escalas_padronizadas'),
            comportamento_nao_verbal=request.form.get('comportamento_nao_verbal'),
            
            # 10. Diagnóstico Psicológico
            hipoteses_diagnosticas=request.form.get('hipoteses_diagnosticas'),
            diagnostico_diferencial=request.form.get('diagnostico_diferencial'),
            
            # 11. Plano Terapêutico
            objetivos_intervencao=request.form.get('objetivos_intervencao'),
            abordagem_teorica=request.form.get('abordagem_teorica'),
            frequencia_tratamento=request.form.get('frequencia_tratamento'),
            intervencoes_prioritarias=request.form.get('intervencoes_prioritarias'),
            
            status=request.form.get('status', 'Em Andamento')
        )
        
        db.session.add(analise)
        db.session.commit()
        flash('Análise psicológica criada com sucesso!', 'success')
        return redirect(url_for('profissional_analise_psicologica', usuario_id=usuario_id))
    
    return render_template('profissional/nova_analise_psicologica.html', usuario=usuario)

@app.route('/profissional/usuarios/<int:usuario_id>/analise-psicologica/<int:analise_id>/editar', methods=['GET', 'POST'])
@profissional_required
def profissional_editar_analise_psicologica(usuario_id, analise_id):
    current_user = get_current_user()
    
    # Verificar se o usuário pertence ao profissional atual
    usuario = Usuario.query.filter_by(id=usuario_id, profissional_id=current_user.id).first_or_404()
    
    # Verificar se a análise pertence ao profissional atual
    analise = AnalisePsicologica.query.filter_by(id=analise_id, usuario_id=usuario_id, profissional_id=current_user.id).first_or_404()
    
    if request.method == 'POST':
        # Calcular idade se data de nascimento for fornecida
        idade = None
        if request.form.get('data_nascimento'):
            from datetime import datetime, date
            data_nasc = datetime.strptime(request.form['data_nascimento'], '%Y-%m-%d').date()
            hoje = date.today()
            idade = hoje.year - data_nasc.year - ((hoje.month, hoje.day) < (data_nasc.month, data_nasc.day))
        
        # Atualizar todos os campos
        analise.nome_completo = request.form['nome_completo']
        analise.idade = idade
        analise.data_nascimento = datetime.strptime(request.form['data_nascimento'], '%Y-%m-%d').date() if request.form.get('data_nascimento') else None
        analise.sexo_genero = request.form.get('sexo_genero')
        analise.estado_civil = request.form.get('estado_civil')
        analise.profissao_ocupacao = request.form.get('profissao_ocupacao')
        analise.escolaridade = request.form.get('escolaridade')
        analise.contato_endereco = request.form.get('contato_endereco')
        analise.responsaveis = request.form.get('responsaveis')
        
        # Atualizar todos os outros campos...
        analise.motivo_consulta = request.form.get('motivo_consulta')
        analise.queixas_psicologicas = request.form.get('queixas_psicologicas')
        analise.duracao_sintomas = request.form.get('duracao_sintomas')
        analise.intensidade_sintomas = request.form.get('intensidade_sintomas')
        analise.quem_percebeu = request.form.get('quem_percebeu')
        
        analise.historico_doencas = request.form.get('historico_doencas')
        analise.medicamentos_atuais = request.form.get('medicamentos_atuais')
        analise.internacoes_cirurgias = request.form.get('internacoes_cirurgias')
        analise.historico_transtornos = request.form.get('historico_transtornos')
        analise.uso_substancias = request.form.get('uso_substancias')
        analise.tentativas_suicidio = request.form.get('tentativas_suicidio')
        
        analise.relacoes_familiares = request.form.get('relacoes_familiares')
        analise.historia_infancia = request.form.get('historia_infancia')
        analise.eventos_traumaticos = request.form.get('eventos_traumaticos')
        analise.historico_perdas = request.form.get('historico_perdas')
        analise.rede_apoio = request.form.get('rede_apoio')
        
        analise.funcionamento_cognitivo = request.form.get('funcionamento_cognitivo')
        analise.estabilidade_emocional = request.form.get('estabilidade_emocional')
        analise.distorcoes_cognitivas = request.form.get('distorcoes_cognitivas')
        analise.autoimagem_autoestima = request.form.get('autoimagem_autoestima')
        
        analise.relacionamentos_pessoas = request.form.get('relacionamentos_pessoas')
        analise.habilidades_comunicacao = request.form.get('habilidades_comunicacao')
        analise.padroes_comportamento = request.form.get('padroes_comportamento')
        analise.comportamentos_risco = request.form.get('comportamentos_risco')
        
        analise.qualidade_sono = request.form.get('qualidade_sono')
        analise.alimentacao = request.form.get('alimentacao')
        analise.atividades_lazer = request.form.get('atividades_lazer')
        analise.rotina_trabalho_estudo = request.form.get('rotina_trabalho_estudo')
        analise.atividade_fisica = request.form.get('atividade_fisica')
        
        analise.crencas_religiosas = request.form.get('crencas_religiosas')
        analise.valores_pessoais = request.form.get('valores_pessoais')
        analise.influencia_cultural = request.form.get('influencia_cultural')
        
        analise.testes_psicometricos = request.form.get('testes_psicometricos')
        analise.observacoes_clinicas = request.form.get('observacoes_clinicas')
        analise.escalas_padronizadas = request.form.get('escalas_padronizadas')
        analise.comportamento_nao_verbal = request.form.get('comportamento_nao_verbal')
        
        analise.hipoteses_diagnosticas = request.form.get('hipoteses_diagnosticas')
        analise.diagnostico_diferencial = request.form.get('diagnostico_diferencial')
        
        analise.objetivos_intervencao = request.form.get('objetivos_intervencao')
        analise.abordagem_teorica = request.form.get('abordagem_teorica')
        analise.frequencia_tratamento = request.form.get('frequencia_tratamento')
        analise.intervencoes_prioritarias = request.form.get('intervencoes_prioritarias')
        
        analise.status = request.form.get('status', 'Em Andamento')
        analise.data_atualizacao = datetime.utcnow()
        
        db.session.commit()
        flash('Análise psicológica atualizada com sucesso!', 'success')
        return redirect(url_for('profissional_analise_psicologica', usuario_id=usuario_id))
    
    return render_template('profissional/editar_analise_psicologica.html', usuario=usuario, analise=analise)

@app.route('/profissional/usuarios/<int:usuario_id>/acompanhamento')
@profissional_required
def profissional_acompanhamento(usuario_id):
    current_user = get_current_user()
    
    # Verificar se o usuário pertence ao profissional atual
    usuario = Usuario.query.filter_by(id=usuario_id, profissional_id=current_user.id).first_or_404()
    
    # Buscar acompanhamentos existentes
    acompanhamentos = Acompanhamento.query.filter_by(usuario_id=usuario_id, profissional_id=current_user.id).order_by(Acompanhamento.data_criacao.desc()).all()
    
    return render_template('profissional/acompanhamento.html', usuario=usuario, acompanhamentos=acompanhamentos)

@app.route('/profissional/usuarios/<int:usuario_id>/acompanhamento/novo', methods=['GET', 'POST'])
@profissional_required
def profissional_novo_acompanhamento(usuario_id):
    current_user = get_current_user()
    
    # Verificar se o usuário pertence ao profissional atual
    usuario = Usuario.query.filter_by(id=usuario_id, profissional_id=current_user.id).first_or_404()
    
    if request.method == 'POST':
        # Calcular idade se data de nascimento for fornecida
        idade = None
        if request.form.get('data_nascimento'):
            from datetime import datetime, date
            data_nasc = datetime.strptime(request.form['data_nascimento'], '%Y-%m-%d').date()
            hoje = date.today()
            idade = hoje.year - data_nasc.year - ((hoje.month, hoje.day) < (data_nasc.month, data_nasc.day))
        
        acompanhamento = Acompanhamento(
            usuario_id=usuario_id,
            profissional_id=current_user.id,
            
            # 📋 Informações Pessoais
            nome_completo=request.form['nome_completo'],
            data_nascimento=datetime.strptime(request.form['data_nascimento'], '%Y-%m-%d').date() if request.form.get('data_nascimento') else None,
            idade=idade,
            genero_identidade=request.form.get('genero_identidade'),
            estado_civil=request.form.get('estado_civil'),
            contato_telefone=request.form.get('contato_telefone'),
            contato_email=request.form.get('contato_email'),
            endereco=request.form.get('endereco'),
            responsavel_nome=request.form.get('responsavel_nome'),
            responsavel_contato=request.form.get('responsavel_contato'),
            
            # 🧠 Informações Clínicas / Psicológicas
            queixa_principal=request.form.get('queixa_principal'),
            sintomas_atuais=request.form.get('sintomas_atuais'),
            diagnostico_cid=request.form.get('diagnostico_cid'),
            diagnostico_dsm=request.form.get('diagnostico_dsm'),
            historico_psicoterapia=request.form.get('historico_psicoterapia'),
            medicacoes_psicotropicas=request.form.get('medicacoes_psicotropicas'),
            internacoes_psiquiatricas=request.form.get('internacoes_psiquiatricas'),
            doencas_cronicas=request.form.get('doencas_cronicas'),
            medicamentos_continuos=request.form.get('medicamentos_continuos'),
            
            # 🧬 Histórico Pessoal e Familiar
            historico_familiar_transtornos=request.form.get('historico_familiar_transtornos'),
            relacoes_familiares=request.form.get('relacoes_familiares'),
            experiencias_traumaticas=request.form.get('experiencias_traumaticas'),
            uso_substancias=request.form.get('uso_substancias'),
            
            # 📚 Aspectos Psicossociais
            escolaridade=request.form.get('escolaridade'),
            ocupacao_trabalho=request.form.get('ocupacao_trabalho'),
            rede_apoio=request.form.get('rede_apoio'),
            situacao_financeira=request.form.get('situacao_financeira'),
            religiao_espiritualidade=request.form.get('religiao_espiritualidade'),
            
            # 📈 Acompanhamento Terapêutico
            data_inicio_acompanhamento=datetime.strptime(request.form['data_inicio_acompanhamento'], '%Y-%m-%d').date() if request.form.get('data_inicio_acompanhamento') else None,
            frequencia_sessoes=request.form.get('frequencia_sessoes'),
            intervencoes_realizadas=request.form.get('intervencoes_realizadas'),
            tecnicas_utilizadas=request.form.get('tecnicas_utilizadas'),
            evolucao_paciente=request.form.get('evolucao_paciente'),
            metas_terapeuticas=request.form.get('metas_terapeuticas'),
            encaminhamentos=request.form.get('encaminhamentos'),
            
            # 🗂️ Documentação / Registros
            ficha_anamnese=request.form.get('ficha_anamnese'),
            termo_consentimento='termo_consentimento' in request.form,
            ficha_evolucao_sessoes=request.form.get('ficha_evolucao_sessoes'),
            escalas_psicologicas=request.form.get('escalas_psicologicas'),
            plano_terapeutico=request.form.get('plano_terapeutico'),
            
            status=request.form.get('status', 'Ativo')
        )
        
        db.session.add(acompanhamento)
        db.session.commit()
        flash('Acompanhamento criado com sucesso!', 'success')
        return redirect(url_for('profissional_acompanhamento', usuario_id=usuario_id))
    
    return render_template('profissional/novo_acompanhamento.html', usuario=usuario)

@app.route('/profissional/usuarios/<int:usuario_id>/acompanhamento/<int:acompanhamento_id>/editar', methods=['GET', 'POST'])
@profissional_required
def profissional_editar_acompanhamento(usuario_id, acompanhamento_id):
    current_user = get_current_user()
    
    # Verificar se o usuário pertence ao profissional atual
    usuario = Usuario.query.filter_by(id=usuario_id, profissional_id=current_user.id).first_or_404()
    
    # Verificar se o acompanhamento pertence ao profissional atual
    acompanhamento = Acompanhamento.query.filter_by(id=acompanhamento_id, usuario_id=usuario_id, profissional_id=current_user.id).first_or_404()
    
    if request.method == 'POST':
        # Calcular idade se data de nascimento for fornecida
        idade = None
        if request.form.get('data_nascimento'):
            from datetime import datetime, date
            data_nasc = datetime.strptime(request.form['data_nascimento'], '%Y-%m-%d').date()
            hoje = date.today()
            idade = hoje.year - data_nasc.year - ((hoje.month, hoje.day) < (data_nasc.month, data_nasc.day))
        
        # Atualizar todos os campos
        acompanhamento.nome_completo = request.form['nome_completo']
        acompanhamento.data_nascimento = datetime.strptime(request.form['data_nascimento'], '%Y-%m-%d').date() if request.form.get('data_nascimento') else None
        acompanhamento.idade = idade
        acompanhamento.genero_identidade = request.form.get('genero_identidade')
        acompanhamento.estado_civil = request.form.get('estado_civil')
        acompanhamento.contato_telefone = request.form.get('contato_telefone')
        acompanhamento.contato_email = request.form.get('contato_email')
        acompanhamento.endereco = request.form.get('endereco')
        acompanhamento.responsavel_nome = request.form.get('responsavel_nome')
        acompanhamento.responsavel_contato = request.form.get('responsavel_contato')
        
        acompanhamento.queixa_principal = request.form.get('queixa_principal')
        acompanhamento.sintomas_atuais = request.form.get('sintomas_atuais')
        acompanhamento.diagnostico_cid = request.form.get('diagnostico_cid')
        acompanhamento.diagnostico_dsm = request.form.get('diagnostico_dsm')
        acompanhamento.historico_psicoterapia = request.form.get('historico_psicoterapia')
        acompanhamento.medicacoes_psicotropicas = request.form.get('medicacoes_psicotropicas')
        acompanhamento.internacoes_psiquiatricas = request.form.get('internacoes_psiquiatricas')
        acompanhamento.doencas_cronicas = request.form.get('doencas_cronicas')
        acompanhamento.medicamentos_continuos = request.form.get('medicamentos_continuos')
        
        acompanhamento.historico_familiar_transtornos = request.form.get('historico_familiar_transtornos')
        acompanhamento.relacoes_familiares = request.form.get('relacoes_familiares')
        acompanhamento.experiencias_traumaticas = request.form.get('experiencias_traumaticas')
        acompanhamento.uso_substancias = request.form.get('uso_substancias')
        
        acompanhamento.escolaridade = request.form.get('escolaridade')
        acompanhamento.ocupacao_trabalho = request.form.get('ocupacao_trabalho')
        acompanhamento.rede_apoio = request.form.get('rede_apoio')
        acompanhamento.situacao_financeira = request.form.get('situacao_financeira')
        acompanhamento.religiao_espiritualidade = request.form.get('religiao_espiritualidade')
        
        acompanhamento.data_inicio_acompanhamento = datetime.strptime(request.form['data_inicio_acompanhamento'], '%Y-%m-%d').date() if request.form.get('data_inicio_acompanhamento') else None
        acompanhamento.frequencia_sessoes = request.form.get('frequencia_sessoes')
        acompanhamento.intervencoes_realizadas = request.form.get('intervencoes_realizadas')
        acompanhamento.tecnicas_utilizadas = request.form.get('tecnicas_utilizadas')
        acompanhamento.evolucao_paciente = request.form.get('evolucao_paciente')
        acompanhamento.metas_terapeuticas = request.form.get('metas_terapeuticas')
        acompanhamento.encaminhamentos = request.form.get('encaminhamentos')
        
        acompanhamento.ficha_anamnese = request.form.get('ficha_anamnese')
        acompanhamento.termo_consentimento = 'termo_consentimento' in request.form
        acompanhamento.ficha_evolucao_sessoes = request.form.get('ficha_evolucao_sessoes')
        acompanhamento.escalas_psicologicas = request.form.get('escalas_psicologicas')
        acompanhamento.plano_terapeutico = request.form.get('plano_terapeutico')
        
        acompanhamento.status = request.form.get('status', 'Ativo')
        acompanhamento.data_atualizacao = datetime.utcnow()
        
        db.session.commit()
        flash('Acompanhamento atualizado com sucesso!', 'success')
        return redirect(url_for('profissional_acompanhamento', usuario_id=usuario_id))
    
    return render_template('profissional/editar_acompanhamento.html', usuario=usuario, acompanhamento=acompanhamento)

@app.route('/relatorios')
@login_required
def relatorios():
    current_user = get_current_user()
    user_type = session.get('user_type')
    
    if user_type == 'admin':
        total_clientes = Cliente.query.count()
        total_produtos = Produto.query.count()
        total_vendas = Venda.query.count()
        vendas_mes = Venda.query.filter(
            Venda.data_venda >= datetime.utcnow().replace(day=1)
        ).count()
    elif user_type == 'empresa':
        total_clientes = Cliente.query.join(Usuario).join(Profissional).filter(Profissional.empresa_id == current_user.id).count()
        total_produtos = Produto.query.filter_by(empresa_id=current_user.id).count()
        total_vendas = Venda.query.join(Produto).filter(Produto.empresa_id == current_user.id).count()
        vendas_mes = Venda.query.join(Produto).filter(
            Produto.empresa_id == current_user.id,
            Venda.data_venda >= datetime.utcnow().replace(day=1)
        ).count()
    elif user_type == 'profissional':
        total_clientes = Cliente.query.join(Usuario).filter(Usuario.profissional_id == current_user.id).count()
        total_produtos = Produto.query.join(Empresa).join(Profissional).filter(Profissional.id == current_user.id).count()
        total_vendas = Venda.query.filter_by(profissional_id=current_user.id).count()
        vendas_mes = Venda.query.filter(
            Venda.profissional_id == current_user.id,
            Venda.data_venda >= datetime.utcnow().replace(day=1)
        ).count()
    else:  # usuario
        total_clientes = Cliente.query.filter_by(usuario_id=current_user.id).count()
        total_produtos = 0  # Usuários não gerenciam produtos diretamente
        total_vendas = Venda.query.join(Cliente).filter(Cliente.usuario_id == current_user.id).count()
        vendas_mes = Venda.query.join(Cliente).filter(
            Cliente.usuario_id == current_user.id,
            Venda.data_venda >= datetime.utcnow().replace(day=1)
        ).count()
    
    return render_template('relatorios.html', 
                         total_clientes=total_clientes,
                         total_produtos=total_produtos,
                         total_vendas=total_vendas,
                         vendas_mes=vendas_mes,
                         current_user=current_user,
                         user_type=user_type,
                         moment=datetime.now().strftime('%d/%m/%Y %H:%M'))

if __name__ == '__main__':
    with app.app_context():
        db.create_all()
    app.run(debug=True)
