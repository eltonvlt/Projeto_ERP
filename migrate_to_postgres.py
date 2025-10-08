#!/usr/bin/env python3
"""
Script para migrar dados do SQLite para PostgreSQL
Execute este script antes do deploy em produção
"""

import os
import sys
from sqlalchemy import create_engine, text
import pandas as pd

def migrate_to_postgres():
    """Migra dados do SQLite para PostgreSQL"""
    
    # Verificar se DATABASE_URL está configurada
    database_url = os.environ.get('DATABASE_URL')
    if not database_url:
        print("❌ DATABASE_URL não encontrada nas variáveis de ambiente")
        print("Configure a variável DATABASE_URL com a URL do PostgreSQL")
        return False
    
    try:
        # Conectar ao SQLite (banco atual)
        sqlite_engine = create_engine('sqlite:///erp.db')
        
        # Conectar ao PostgreSQL (banco de produção)
        postgres_engine = create_engine(database_url)
        
        print("🔄 Iniciando migração de dados...")
        
        # Lista de tabelas para migrar
        tables = [
            'administrador',
            'empresa', 
            'profissional',
            'usuario',
            'cliente',
            'produto',
            'venda',
            'analise_psicologica',
            'acompanhamento'
        ]
        
        for table in tables:
            try:
                print(f"📊 Migrando tabela: {table}")
                
                # Ler dados do SQLite
                df = pd.read_sql_table(table, sqlite_engine)
                
                if not df.empty:
                    # Escrever no PostgreSQL
                    df.to_sql(table, postgres_engine, if_exists='append', index=False)
                    print(f"✅ {table}: {len(df)} registros migrados")
                else:
                    print(f"⚠️  {table}: tabela vazia")
                    
            except Exception as e:
                print(f"❌ Erro ao migrar {table}: {e}")
                continue
        
        print("🎉 Migração concluída com sucesso!")
        return True
        
    except Exception as e:
        print(f"❌ Erro na migração: {e}")
        return False

if __name__ == "__main__":
    print("🚀 Script de Migração SQLite -> PostgreSQL")
    print("=" * 50)
    
    if migrate_to_postgres():
        print("✅ Migração realizada com sucesso!")
        sys.exit(0)
    else:
        print("❌ Migração falhou!")
        sys.exit(1)
