# 🚀 INSTRUÇÕES RÁPIDAS - Sistema ERP

## ⚡ Início Rápido

### 1. Instalação
```bash
# Instalar dependências
pip install -r requirements.txt

# OU usar o script automático
python iniciar.py
```

### 2. Dados de Exemplo (Opcional)
```bash
# Criar dados de demonstração
python dados_exemplo.py
```

### 3. Executar Sistema
```bash
# Método 1: Script automático
python iniciar.py

# Método 2: Manual
python app.py
```

### 4. Acessar Sistema
- Abra o navegador
- Acesse: `http://localhost:5000`

## 📋 Funcionalidades Principais

### 🏠 Painel Principal
- Dashboard com estatísticas
- Acesso rápido às funcionalidades
- Resumo geral do sistema

### 👥 Clientes
- **Cadastrar**: Menu → Clientes → Novo Cliente
- **Listar**: Menu → Clientes
- **Campos**: Nome*, Email*, Telefone, Endereço

### 📦 Produtos
- **Cadastrar**: Menu → Produtos → Novo Produto
- **Listar**: Menu → Produtos
- **Campos**: Nome*, Preço*, Estoque*, Categoria, Descrição

### 🛒 Vendas
- **Realizar**: Menu → Vendas → Nova Venda
- **Histórico**: Menu → Vendas
- **Processo**: Selecionar Cliente → Produto → Quantidade → Confirmar

### 📊 Relatórios
- **Acessar**: Menu → Relatórios
- **Informações**: Totais, estatísticas, vendas do mês

## 🔧 Solução de Problemas

### Erro de Dependências
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### Erro de Porta
- Se a porta 5000 estiver ocupada, altere no `app.py`:
```python
app.run(debug=True, port=5001)  # Use outra porta
```

### Banco de Dados
- O arquivo `erp.db` é criado automaticamente
- Para resetar: delete o arquivo `erp.db` e reinicie

## 📱 Interface

### Navegação
- **Menu Lateral**: Acesso a todas as funcionalidades
- **Responsivo**: Funciona em desktop, tablet e mobile
- **Português**: Interface totalmente em português brasileiro

### Cores e Status
- 🔵 **Azul**: Clientes
- 🟢 **Verde**: Produtos  
- 🟡 **Amarelo**: Vendas
- 🔵 **Azul Claro**: Relatórios
- 🔴 **Vermelho**: Ações de exclusão
- 🟢 **Verde**: Ações de sucesso

## 💡 Dicas de Uso

### Primeira Vez
1. Cadastre alguns clientes
2. Cadastre produtos com estoque
3. Realize algumas vendas
4. Explore os relatórios

### Boas Práticas
- ✅ Sempre verifique o estoque antes de vender
- ✅ Use categorias para organizar produtos
- ✅ Mantenha dados de clientes atualizados
- ✅ Monitore vendas regularmente

### Atalhos
- **Ctrl+C**: Parar o servidor
- **F5**: Atualizar página
- **Tab**: Navegar entre campos

## 🆘 Suporte

### Problemas Comuns
- **Sistema não inicia**: Verifique se Python 3.7+ está instalado
- **Erro 500**: Verifique se todas as dependências estão instaladas
- **Página não carrega**: Verifique se o servidor está rodando na porta correta

### Logs
- Os logs aparecem no terminal onde o sistema está rodando
- Para debug, mantenha `debug=True` no `app.py`

---

**🎯 Sistema ERP - Desenvolvido em Python + Flask**
**🇧🇷 Interface em Português Brasileiro**
**📧 Para suporte: consulte o README.md**
