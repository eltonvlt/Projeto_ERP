#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script de inicialização do Sistema ERP
Este script facilita a inicialização do sistema ERP em português brasileiro.
"""

import os
import sys
import subprocess

def verificar_python():
    """Verifica se a versão do Python é compatível."""
    if sys.version_info < (3, 7):
        print("❌ Erro: Python 3.7 ou superior é necessário!")
        print(f"   Versão atual: {sys.version}")
        return False
    print(f"✅ Python {sys.version.split()[0]} detectado")
    return True

def verificar_pip():
    """Verifica se o pip está disponível."""
    try:
        import pip
        print("✅ pip disponível")
        return True
    except ImportError:
        print("❌ Erro: pip não encontrado!")
        return False

def instalar_dependencias():
    """Instala as dependências do requirements.txt."""
    print("\n📦 Instalando dependências...")
    try:
        subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])
        print("✅ Dependências instaladas com sucesso!")
        return True
    except subprocess.CalledProcessError:
        print("❌ Erro ao instalar dependências!")
        return False

def criar_estrutura():
    """Cria a estrutura de diretórios necessária."""
    print("\n📁 Criando estrutura de diretórios...")
    
    diretorios = ['uploads', 'logs', 'backups']
    for diretorio in diretorios:
        if not os.path.exists(diretorio):
            os.makedirs(diretorio)
            print(f"   ✅ Diretório '{diretorio}' criado")
        else:
            print(f"   ℹ️  Diretório '{diretorio}' já existe")

def executar_aplicacao():
    """Executa a aplicação Flask."""
    print("\n🚀 Iniciando Sistema ERP...")
    print("=" * 50)
    print("   Sistema ERP - Gerenciamento Empresarial")
    print("   Desenvolvido em Python + Flask")
    print("   Interface em Português Brasileiro")
    print("=" * 50)
    print("\n📱 Acesse: http://localhost:5000")
    print("⏹️  Para parar: Ctrl+C")
    print("\n" + "=" * 50)
    
    try:
        from app import app
        app.run(debug=True, host='0.0.0.0', port=5000)
    except ImportError:
        print("❌ Erro: Não foi possível importar a aplicação!")
        print("   Verifique se o arquivo 'app.py' existe e está correto.")
    except KeyboardInterrupt:
        print("\n\n👋 Sistema ERP encerrado pelo usuário.")
        print("   Obrigado por usar nosso sistema!")

def main():
    """Função principal do script de inicialização."""
    print("🏢 Sistema ERP - Inicialização")
    print("=" * 40)
    
    # Verificações iniciais
    if not verificar_python():
        return
    
    if not verificar_pip():
        return
    
    # Instalação de dependências
    if not instalar_dependencias():
        return
    
    # Criação da estrutura
    criar_estrutura()
    
    # Execução da aplicação
    executar_aplicacao()

if __name__ == "__main__":
    main()
