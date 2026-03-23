import pandas as pd
import json
import os
import re

def clean_category(text):
    
    if pd.isna(text): return "Indefinido"
  
    text = re.sub(r'\s+', '', str(text)).lower()
    
    mapping = {
        'eletronicos': 'Eletrônicos', 'eletrunicos': 'Eletrônicos', 
        'eletronicoz': 'Eletrônicos', 'eletroniscos': 'Eletrônicos',
        'ancoragem': 'Ancoragem', 'ancorajen': 'Ancoragem', 
        'ancoraguem': 'Ancoragem', 'encoragem': 'Ancoragem',
        'encoragi': 'Ancoragem'
    }
    return mapping.get(text, text.capitalize())

def process_data():
    print("🚀 Corrigindo o processamento da LH Nautical...")

    df_prod = pd.read_csv(os.path.join('data', 'produtos_raw.csv'))
    
    df_prod['price'] = (df_prod['price']
                        .str.replace('R$', '', regex=False)
                        .str.strip()
                        .astype(float))
    
    df_prod['actual_category'] = df_prod['actual_category'].apply(clean_category)
    
  
    df_vendas = pd.read_csv(os.path.join('data', 'vendas_2023_2024.csv'))
    
    df_vendas['sale_date'] = pd.to_datetime(df_vendas['sale_date'], dayfirst=True, format='mixed')

    
    with open(os.path.join('data', 'clientes_crm.json'), 'r', encoding='utf-8') as f:
        df_clientes = pd.DataFrame(json.load(f))
    df_clientes['email'] = df_clientes['email'].str.replace('#', '@')

  
    os.makedirs('reports', exist_ok=True)
    df_prod.to_csv(os.path.join('reports', 'produtos_limpos.csv'), index=False)
    
    df_vendas.to_csv(os.path.join('reports', 'vendas_limpas.csv'), index=False)
    
    print("✅ Etapa 1 corrigida e salva com sucesso!")

if __name__ == "__main__":
    process_data()