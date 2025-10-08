#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script para criar dados iniciais do sistema ERP com hierarquia
Este script cria um administrador padrão e dados de exemplo.
"""

from app import app, db, Administrador, Empresa, Profissional, Usuario, Cliente, Produto, Venda
from datetime import datetime

def criar_dados_iniciais():
    """Cria dados iniciais para o sistema ERP com hierarquia."""
    
    with app.app_context():
        # Criar tabelas se não existirem
        print("🏗️ Criando tabelas do banco de dados...")
        db.create_all()
        
        # Limpar dados existentes (se existirem)
        print("🧹 Limpando dados existentes...")
        try:
            Venda.query.delete()
            Cliente.query.delete()
            Produto.query.delete()
            Usuario.query.delete()
            Profissional.query.delete()
            Empresa.query.delete()
            Administrador.query.delete()
            db.session.commit()
        except Exception as e:
            print(f"ℹ️ Banco vazio ou erro ao limpar: {e}")
            db.session.rollback()
        
        # Criar administrador padrão
        print("👑 Criando administrador padrão...")
        admin = Administrador(
            nome="Administrador do Sistema",
            email="admin@sistema.com",
            ativo=True
        )
        admin.set_senha("admin123")
        db.session.add(admin)
        db.session.commit()
        
        # Criar empresa de exemplo
        print("🏢 Criando empresa de exemplo...")
        empresa = Empresa(
            nome="Tech Solutions Ltda",
            cnpj="12.345.678/0001-90",
            email="contato@techsolutions.com",
            telefone="(11) 99999-1111",
            endereco="Av. Paulista, 1000, Bela Vista, São Paulo - SP",
            ativa=True,
            administrador_id=admin.id
        )
        empresa.set_senha("empresa123")
        db.session.add(empresa)
        db.session.commit()
        
        # Criar profissionais de exemplo
        print("👨‍💼 Criando profissionais de exemplo...")
        profissionais_exemplo = [
            {
                "nome": "Dr. João Silva",
                "email": "joao.silva@techsolutions.com",
                "telefone": "(11) 99999-2222",
                "especialidade": "Medicina",
                "senha": "prof123"
            },
            {
                "nome": "Dra. Maria Santos",
                "email": "maria.santos@techsolutions.com",
                "telefone": "(11) 99999-3333",
                "especialidade": "Psicologia",
                "senha": "prof123"
            }
        ]
        
        profissionais_criados = []
        for prof_data in profissionais_exemplo:
            profissional = Profissional(
                nome=prof_data["nome"],
                email=prof_data["email"],
                telefone=prof_data["telefone"],
                especialidade=prof_data["especialidade"],
                ativo=True,
                empresa_id=empresa.id
            )
            profissional.set_senha(prof_data["senha"])
            db.session.add(profissional)
            profissionais_criados.append(profissional)
        
        db.session.commit()
        
        # Criar usuários de exemplo
        print("👥 Criando usuários de exemplo...")
        usuarios_exemplo = [
            {
                "nome": "Pedro Oliveira",
                "email": "pedro.oliveira@email.com",
                "telefone": "(11) 99999-4444",
                "endereco": "Rua Augusta, 123, Consolação, São Paulo - SP",
                "senha": "user123",
                "profissional_id": profissionais_criados[0].id
            },
            {
                "nome": "Ana Costa",
                "email": "ana.costa@email.com",
                "telefone": "(11) 99999-5555",
                "endereco": "Rua Oscar Freire, 456, Jardins, São Paulo - SP",
                "senha": "user123",
                "profissional_id": profissionais_criados[1].id
            }
        ]
        
        usuarios_criados = []
        for user_data in usuarios_exemplo:
            usuario = Usuario(
                nome=user_data["nome"],
                email=user_data["email"],
                telefone=user_data["telefone"],
                endereco=user_data["endereco"],
                ativo=True,
                profissional_id=user_data["profissional_id"]
            )
            usuario.set_senha(user_data["senha"])
            db.session.add(usuario)
            usuarios_criados.append(usuario)
        
        db.session.commit()
        
        # Criar clientes de exemplo
        print("👤 Criando clientes de exemplo...")
        clientes_exemplo = [
            {
                "nome": "Carlos Mendes",
                "email": "carlos.mendes@email.com",
                "telefone": "(11) 99999-6666",
                "endereco": "Rua das Flores, 789, Vila Madalena, São Paulo - SP",
                "usuario_id": usuarios_criados[0].id
            },
            {
                "nome": "Lucia Ferreira",
                "email": "lucia.ferreira@email.com",
                "telefone": "(11) 99999-7777",
                "endereco": "Av. Faria Lima, 321, Itaim Bibi, São Paulo - SP",
                "usuario_id": usuarios_criados[1].id
            }
        ]
        
        for cliente_data in clientes_exemplo:
            cliente = Cliente(
                nome=cliente_data["nome"],
                email=cliente_data["email"],
                telefone=cliente_data["telefone"],
                endereco=cliente_data["endereco"],
                usuario_id=cliente_data["usuario_id"]
            )
            db.session.add(cliente)
        
        # Criar produtos de exemplo
        print("📦 Criando produtos de exemplo...")
        produtos_exemplo = [
            {
                "nome": "Consulta Médica",
                "descricao": "Consulta médica geral com Dr. João Silva",
                "preco": 150.00,
                "estoque": 50,
                "categoria": "Serviços Médicos",
                "empresa_id": empresa.id
            },
            {
                "nome": "Sessão de Psicoterapia",
                "descricao": "Sessão de psicoterapia com Dra. Maria Santos",
                "preco": 120.00,
                "estoque": 30,
                "categoria": "Serviços Psicológicos",
                "empresa_id": empresa.id
            }
        ]
        
        produtos_criados = []
        for produto_data in produtos_exemplo:
            produto = Produto(
                nome=produto_data["nome"],
                descricao=produto_data["descricao"],
                preco=produto_data["preco"],
                estoque=produto_data["estoque"],
                categoria=produto_data["categoria"],
                empresa_id=produto_data["empresa_id"]
            )
            db.session.add(produto)
            produtos_criados.append(produto)
        
        db.session.commit()
        
        # Criar vendas de exemplo
        print("🛒 Criando vendas de exemplo...")
        vendas_exemplo = [
            {
                "cliente_id": 1,
                "produto_id": 1,
                "quantidade": 1,
                "preco_unitario": 150.00,
                "total": 150.00,
                "profissional_id": profissionais_criados[0].id,
                "data_venda": datetime(2024, 1, 15, 10, 30)
            },
            {
                "cliente_id": 2,
                "produto_id": 2,
                "quantidade": 2,
                "preco_unitario": 120.00,
                "total": 240.00,
                "profissional_id": profissionais_criados[1].id,
                "data_venda": datetime(2024, 1, 16, 14, 15)
            }
        ]
        
        for venda_data in vendas_exemplo:
            venda = Venda(
                cliente_id=venda_data["cliente_id"],
                produto_id=venda_data["produto_id"],
                quantidade=venda_data["quantidade"],
                preco_unitario=venda_data["preco_unitario"],
                total=venda_data["total"],
                profissional_id=venda_data["profissional_id"],
                data_venda=venda_data["data_venda"]
            )
            db.session.add(venda)
        
        db.session.commit()
        
        print("\n✅ Dados iniciais criados com sucesso!")
        print("\n📊 Resumo dos dados criados:")
        print(f"   👑 Administradores: {Administrador.query.count()}")
        print(f"   🏢 Empresas: {Empresa.query.count()}")
        print(f"   👨‍💼 Profissionais: {Profissional.query.count()}")
        print(f"   👥 Usuários: {Usuario.query.count()}")
        print(f"   👤 Clientes: {Cliente.query.count()}")
        print(f"   📦 Produtos: {Produto.query.count()}")
        print(f"   🛒 Vendas: {Venda.query.count()}")
        
        print("\n🔑 Credenciais de acesso:")
        print("   👑 Administrador:")
        print("      Email: admin@sistema.com")
        print("      Senha: admin123")
        print("   🏢 Empresa:")
        print("      Email: contato@techsolutions.com")
        print("      Senha: empresa123")
        print("   👨‍💼 Profissional 1:")
        print("      Email: joao.silva@techsolutions.com")
        print("      Senha: prof123")
        print("   👨‍💼 Profissional 2:")
        print("      Email: maria.santos@techsolutions.com")
        print("      Senha: prof123")
        print("   👥 Usuário 1:")
        print("      Email: pedro.oliveira@email.com")
        print("      Senha: user123")
        print("   👥 Usuário 2:")
        print("      Email: ana.costa@email.com")
        print("      Senha: user123")
        
        print("\n🎯 Agora você pode:")
        print("   1. Executar 'python iniciar.py' para iniciar o sistema")
        print("   2. Acessar http://localhost:5000")
        print("   3. Fazer login com qualquer uma das credenciais acima")
        print("   4. Explorar todas as funcionalidades com dados reais")

if __name__ == "__main__":
    criar_dados_iniciais()
