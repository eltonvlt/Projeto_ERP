# Configurações do Sistema ERP

# Configurações de Desenvolvimento
DEBUG = True
SECRET_KEY = 'sua_chave_secreta_muito_segura_aqui'

# Configurações do Banco de Dados
SQLALCHEMY_DATABASE_URI = 'sqlite:///erp.db'
SQLALCHEMY_TRACK_MODIFICATIONS = False

# Configurações de Upload (para futuras funcionalidades)
UPLOAD_FOLDER = 'uploads'
MAX_CONTENT_LENGTH = 16 * 1024 * 1024  # 16MB max file size

# Configurações de Email (para futuras funcuralidades)
MAIL_SERVER = 'smtp.gmail.com'
MAIL_PORT = 587
MAIL_USE_TLS = True
MAIL_USERNAME = 'seu_email@gmail.com'
MAIL_PASSWORD = 'sua_senha_de_app'

# Configurações de Paginação
POSTS_PER_PAGE = 10

# Configurações de Idioma
LANGUAGE = 'pt-BR'
TIMEZONE = 'America/Sao_Paulo'
