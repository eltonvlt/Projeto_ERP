#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Script de exemplo para popular o banco de dados
Este script adiciona dados de exemplo ao sistema ERP para demonstração.
"""

from app import app, db, Cliente, Produto, Venda
from datetime import datetime

def criar_dados_exemplo():
    """Cria dados de exemplo para demonstração do sistema."""
    
    with app.app_context():
        # Limpar dados existentes
        print("🧹 Limpando dados existentes...")
        Venda.query.delete()
        Produto.query.delete()
        Cliente.query.delete()
        db.session.commit()
        
        # Criar clientes de exemplo
        print("👥 Criando clientes de exemplo...")
        clientes_exemplo = [
            Cliente(
                nome="João Silva",
                email="joao.silva@email.com",
                telefone="(11) 99999-1111",
                endereco="Rua das Flores, 123, Centro, São Paulo - SP"
            ),
            Cliente(
                nome="Maria Santos",
                email="maria.santos@email.com",
                telefone="(11) 99999-2222",
                endereco="Av. Paulista, 456, Bela Vista, São Paulo - SP"
            ),
            Cliente(
                nome="Pedro Oliveira",
                email="pedro.oliveira@email.com",
                telefone="(11) 99999-3333",
                endereco="Rua Augusta, 789, Consolação, São Paulo - SP"
            ),
            Cliente(
                nome="Ana Costa",
                email="ana.costa@email.com",
                telefone="(11) 99999-4444",
                endereco="Rua Oscar Freire, 321, Jardins, São Paulo - SP"
            )
        ]
        
        for cliente in clientes_exemplo:
            db.session.add(cliente)
        
        # Criar produtos de exemplo
        print("📦 Criando produtos de exemplo...")
        produtos_exemplo = [
            Produto(
                nome="Notebook Dell Inspiron",
                descricao="Notebook Dell Inspiron 15 3000, Intel Core i5, 8GB RAM, 256GB SSD",
                preco=2499.99,
                estoque=10,
                categoria="Eletrônicos"
            ),
            Produto(
                nome="Smartphone Samsung Galaxy",
                descricao="Smartphone Samsung Galaxy A54, 128GB, 6GB RAM, Câmera 50MP",
                preco=1299.99,
                estoque=25,
                categoria="Eletrônicos"
            ),
            Produto(
                nome="Camiseta Polo Masculina",
                descricao="Camiseta polo masculina, 100% algodão, cores variadas",
                preco=89.99,
                estoque=50,
                categoria="Roupas"
            ),
            Produto(
                nome="Tênis Nike Air Max",
                descricao="Tênis Nike Air Max 270, número 40-45, cores variadas",
                preco=399.99,
                estoque=30,
                categoria="Esportes"
            ),
            Produto(
                nome="Livro Python para Iniciantes",
                descricao="Livro completo sobre programação Python para iniciantes",
                preco=59.99,
                estoque=100,
                categoria="Livros"
            ),
            Produto(
                nome="Cafeteira Elétrica",
                descricao="Cafeteira elétrica 12 xícaras, filtro permanente",
                preco=199.99,
                estoque=15,
                categoria="Casa e Jardim"
            )
        ]
        
        for produto in produtos_exemplo:
            db.session.add(produto)
        
        db.session.commit()
        
        # Criar vendas de exemplo
        print("🛒 Criando vendas de exemplo...")
        vendas_exemplo = [
            Venda(
                cliente_id=1,
                produto_id=1,
                quantidade=1,
                preco_unitario=2499.99,
                total=2499.99,
                data_venda=datetime(2024, 1, 15, 10, 30)
            ),
            Venda(
                cliente_id=2,
                produto_id=2,
                quantidade=2,
                preco_unitario=1299.99,
                total=2599.98,
                data_venda=datetime(2024, 1, 16, 14, 15)
            ),
            Venda(
                cliente_id=3,
                produto_id=3,
                quantidade=3,
                preco_unitario=89.99,
                total=269.97,
                data_venda=datetime(2024, 1, 17, 9, 45)
            ),
            Venda(
                cliente_id=4,
                produto_id=4,
                quantidade=1,
                preco_unitario=399.99,
                total=399.99,
                data_venda=datetime(2024, 1, 18, 16, 20)
            ),
            Venda(
                cliente_id=1,
                produto_id=5,
                quantidade=2,
                preco_unitario=59.99,
                total=119.98,
                data_venda=datetime(2024, 1, 19, 11, 10)
            )
        ]
        
        for venda in vendas_exemplo:
            db.session.add(venda)
        
        db.session.commit()
        
        print("\n✅ Dados de exemplo criados com sucesso!")
        print("\n📊 Resumo dos dados criados:")
        print(f"   👥 Clientes: {Cliente.query.count()}")
        print(f"   📦 Produtos: {Produto.query.count()}")
        print(f"   🛒 Vendas: {Venda.query.count()}")
        
        print("\n🎯 Agora você pode:")
        print("   1. Executar 'python iniciar.py' para iniciar o sistema")
        print("   2. Acessar http://localhost:5000")
        print("   3. Explorar todas as funcionalidades com dados reais")

if __name__ == "__main__":
    criar_dados_exemplo()
