# 🔐 SISTEMA DE AUTENTICAÇÃO E HIERARQUIA - Guia Completo

## 🎯 Visão Geral

O sistema ERP agora possui um sistema completo de autenticação e hierarquia de usuários, implementando as melhores práticas de segurança e controle de acesso.

## 🏗️ Hierarquia Implementada

### 👑 Administrador (Nível 1)
- **Responsabilidade**: Gerencia empresas no sistema
- **Pode fazer**:
  - Cadastrar novas empresas
  - Visualizar todas as empresas
  - Acessar estatísticas gerais do sistema
  - Controlar acesso administrativo
- **Não pode**: Cadastrar profissionais, usuários ou clientes diretamente

### 🏢 Empresa (Nível 2)
- **Responsabilidade**: Gerencia profissionais vinculados à empresa
- **Pode fazer**:
  - Cadastrar profissionais para sua empresa
  - Gerenciar produtos da empresa
  - Visualizar relatórios empresariais
  - Acessar estatísticas da empresa
- **Não pode**: Cadastrar usuários ou clientes diretamente

### 👨‍💼 Profissional (Nível 3)
- **Responsabilidade**: Gerencia usuários finais
- **Pode fazer**:
  - Cadastrar usuários vinculados a ele
  - Gerenciar clientes dos usuários
  - Realizar vendas
  - Visualizar relatórios profissionais
- **Não pode**: Cadastrar empresas ou outros profissionais

### 👥 Usuário (Nível 4)
- **Responsabilidade**: Usuário final do sistema
- **Pode fazer**:
  - Visualizar seus próprios dados
  - Gerenciar seus próprios clientes
  - Acessar funcionalidades limitadas
- **Não pode**: Cadastrar outros usuários ou acessar dados de outros

## 🔐 Sistema de Autenticação

### Tecnologias Utilizadas
- **JWT (JSON Web Tokens)**: Para autenticação segura
- **Bcrypt**: Para hash de senhas
- **Flask-Session**: Para gerenciamento de sessões
- **Middleware personalizado**: Para controle de acesso

### Fluxo de Autenticação
1. **Login**: Usuário seleciona tipo e insere credenciais
2. **Validação**: Sistema verifica credenciais no banco
3. **Token**: Gera token JWT com informações do usuário
4. **Sessão**: Armazena token na sessão do usuário
5. **Acesso**: Middleware verifica token em cada requisição

### Segurança Implementada
- ✅ Senhas hashadas com Bcrypt
- ✅ Tokens JWT com expiração (24 horas)
- ✅ Middleware de verificação de permissões
- ✅ Rotas protegidas por nível hierárquico
- ✅ Dados filtrados conforme nível de acesso
- ✅ Logout automático por expiração

## 🚀 Como Usar o Sistema

### 1. Primeira Configuração
```bash
# Instalar dependências
pip install -r requirements.txt

# Criar dados iniciais
python dados_hierarquia.py

# Iniciar sistema
python iniciar.py
```

### 2. Credenciais Padrão
Após executar `dados_hierarquia.py`, você terá:

**👑 Administrador:**
- Email: `admin@sistema.com`
- Senha: `admin123`

**👨‍💼 Profissionais:**
- Email: `joao.silva@techsolutions.com` | Senha: `prof123`
- Email: `maria.santos@techsolutions.com` | Senha: `prof123`

**👥 Usuários:**
- Email: `pedro.oliveira@email.com` | Senha: `user123`
- Email: `ana.costa@email.com` | Senha: `user123`

### 3. Fluxo de Cadastro Hierárquico

#### Passo 1: Administrador cadastra Empresa
1. Faça login como administrador
2. Acesse "Empresas" no menu
3. Clique em "Nova Empresa"
4. Preencha os dados da empresa
5. Salve a empresa

#### Passo 2: Empresa cadastra Profissional
1. Faça login como empresa
2. Acesse "Profissionais" no menu
3. Clique em "Novo Profissional"
4. Preencha os dados do profissional
5. Defina uma senha para o profissional
6. Salve o profissional

#### Passo 3: Profissional cadastra Usuário
1. Faça login como profissional
2. Acesse "Usuários" no menu
3. Clique em "Novo Usuário"
4. Preencha os dados do usuário
5. Defina uma senha para o usuário
6. Salve o usuário

#### Passo 4: Usuário gerencia Clientes
1. Faça login como usuário
2. Acesse "Clientes" no menu
3. Cadastre clientes vinculados a ele
4. Gerencie suas vendas e dados

## 🎨 Interface Personalizada

### Menu Dinâmico
- Cada tipo de usuário vê apenas o menu relevante
- Ícones e cores específicas para cada nível
- Informações do usuário logado no cabeçalho

### Dashboard Personalizado
- Estatísticas baseadas no nível de acesso
- Dados filtrados conforme permissões
- Ações rápidas relevantes para cada tipo

### Controle de Acesso
- Rotas protegidas por middleware
- Redirecionamento automático para login
- Mensagens de erro personalizadas

## 🔧 Configurações Técnicas

### Variáveis de Ambiente
```python
# Configurações de segurança
SECRET_KEY = 'sua_chave_secreta_muito_segura_aqui_2024'
JWT_SECRET_KEY = 'jwt_chave_secreta_super_segura_2024'
JWT_ACCESS_TOKEN_EXPIRES = timedelta(hours=24)
```

### Middleware de Autorização
```python
@admin_required      # Apenas administradores
@empresa_required    # Empresas e administradores
@profissional_required  # Profissionais, empresas e administradores
@login_required      # Qualquer usuário logado
```

### Estrutura do Banco
```
Administrador (1) → Empresa (N) → Profissional (N) → Usuário (N) → Cliente (N)
```

## 🛡️ Segurança e Boas Práticas

### Implementadas
- ✅ Hash de senhas com Bcrypt
- ✅ Tokens JWT com expiração
- ✅ Middleware de verificação
- ✅ Validação de formulários
- ✅ Sanitização de dados
- ✅ Proteção contra SQL Injection

### Recomendações
- 🔒 Altere as chaves secretas em produção
- 🔒 Use HTTPS em produção
- 🔒 Implemente rate limiting
- 🔒 Configure logs de auditoria
- 🔒 Faça backup regular do banco

## 🐛 Solução de Problemas

### Erro de Login
- Verifique se o tipo de usuário está correto
- Confirme se as credenciais estão corretas
- Verifique se o usuário está ativo no banco

### Erro de Permissão
- Confirme se está logado com o tipo correto
- Verifique se o token não expirou
- Faça logout e login novamente

### Erro de Banco
- Verifique se o arquivo `erp.db` existe
- Execute `python dados_hierarquia.py` novamente
- Verifique as permissões do arquivo

## 📈 Próximos Passos

### Funcionalidades Futuras
- [ ] Edição e exclusão de registros
- [ ] Sistema de auditoria
- [ ] Notificações por email
- [ ] Dashboard com gráficos
- [ ] Exportação de relatórios
- [ ] Sistema de backup automático

### Melhorias de Segurança
- [ ] Rate limiting
- [ ] Logs de auditoria
- [ ] Verificação de força de senha
- [ ] Autenticação de dois fatores
- [ ] Bloqueio por tentativas

---

**🎯 Sistema ERP com Hierarquia Completa**
**🔐 Autenticação e Autorização Profissionais**
**🇧🇷 Interface em Português Brasileiro**
