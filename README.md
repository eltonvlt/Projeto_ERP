# 🚀 Sistema ERP - SAAS

Sistema ERP completo com gestão de usuários, análises psicológicas e acompanhamentos terapêuticos.

## 📋 Funcionalidades

- ✅ **4 níveis de usuário**: Administrador, Empresa, Profissional, Usuário
- ✅ **CRUD completo** de usuários com filtros e estatísticas
- ✅ **Análise Psicológica** com 11 seções detalhadas
- ✅ **Sistema de Acompanhamento** com 6 categorias organizadas
- ✅ **Geração de PDF** profissional integrada
- ✅ **Painel administrativo** completo
- ✅ **Segurança robusta** com JWT e controle de acesso

## 🛠️ Tecnologias

- **Backend**: Python Flask
- **Banco de Dados**: SQLite (desenvolvimento) / PostgreSQL (produção)
- **Frontend**: Bootstrap 5 + Font Awesome
- **Autenticação**: JWT + Bcrypt
- **PDF**: jsPDF + html2canvas

## 🚀 Deploy na Internet

### Opção 1: Heroku (Mais Fácil)

1. **Instalar Heroku CLI**
```bash
# Windows
winget install Heroku.HerokuCLI

# macOS
brew tap heroku/brew && brew install heroku

# Linux
curl https://cli-assets.heroku.com/install.sh | sh
```

2. **Login e Deploy**
```bash
heroku login
heroku create seu-app-name
git add .
git commit -m "Deploy to Heroku"
git push heroku main
```

3. **Configurar Banco de Dados**
```bash
heroku addons:create heroku-postgresql:hobby-dev
```

4. **Configurar Variáveis de Ambiente**
```bash
heroku config:set SECRET_KEY="sua-chave-super-secreta"
heroku config:set JWT_SECRET_KEY="jwt-chave-secreta"
```

5. **Abrir Aplicação**
```bash
heroku open
```

### Opção 2: Railway (Recomendado)

1. **Acessar**: https://railway.app
2. **Conectar GitHub** e selecionar este repositório
3. **Deploy automático** será iniciado
4. **Configurar banco PostgreSQL** no painel
5. **Configurar variáveis de ambiente**

### Opção 3: DigitalOcean App Platform

1. **Acessar**: https://cloud.digitalocean.com/apps
2. **Conectar GitHub** e selecionar este repositório
3. **Usar arquivo**: `.do/app.yaml`
4. **Deploy automático**

### Opção 4: Docker

1. **Build e Run**
```bash
docker-compose up --build
```

2. **Acessar**: http://localhost:5000

## 🔧 Configuração de Produção

### Variáveis de Ambiente Necessárias

```bash
FLASK_ENV=production
SECRET_KEY=sua-chave-super-secreta-aqui
JWT_SECRET_KEY=jwt-chave-secreta-aqui
DATABASE_URL=postgresql://user:pass@host:port/db
```

### Banco de Dados

O sistema automaticamente detecta se está em produção e usa PostgreSQL.
Para desenvolvimento local, continue usando SQLite.

## 📊 Credenciais de Demonstração

### 👑 Administrador
- **Email**: admin@sistema.com
- **Senha**: admin123

### 🏢 Empresa
- **Email**: contato@techsolutions.com
- **Senha**: empresa123

### 👨‍💼 Profissional
- **Email**: joao.silva@techsolutions.com
- **Senha**: prof123

### 👥 Usuário
- **Email**: pedro.oliveira@email.com
- **Senha**: user123

## 🛡️ Segurança

- ✅ **JWT Tokens** para autenticação
- ✅ **Bcrypt** para hash de senhas
- ✅ **Middleware** de autorização por níveis
- ✅ **Validação** de dados em múltiplas camadas
- ✅ **Proteção** contra SQL injection
- ✅ **Headers** de segurança

## 📈 Monitoramento

- **Health Check**: `/health`
- **Logs**: Estruturados em JSON
- **Métricas**: Performance e uso

## 🔄 Atualizações

Para atualizar o sistema em produção:

```bash
git add .
git commit -m "Atualização do sistema"
git push heroku main  # ou railway, digitalocean
```

## 📞 Suporte

Para dúvidas ou problemas:
- **Issues**: GitHub Issues
- **Documentação**: Este README
- **Logs**: Verificar logs da plataforma

## 📄 Licença

Este projeto está sob licença MIT.

---

**🎯 Sistema pronto para produção!**