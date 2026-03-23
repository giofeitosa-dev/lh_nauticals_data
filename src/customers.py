import pandas as pd
import json
import os

def load_data():
    df_vendas = pd.read_csv(os.path.join('reports', 'vendas_limpas.csv'))
    
    with open(os.path.join('data', 'clientes_crm.json'), 'r', encoding='utf-8') as f:
        df_clientes = pd.DataFrame(json.load(f))
    
    with open(os.path.join('data', 'custos_importacao.json'), 'r', encoding='utf-8') as f:
        custos_json = json.load(f)
    
    return df_vendas, df_clientes, custos_json

def analyze_customers():
    print("👤 Analisando lucratividade por cliente (Campos: code e full_name)...")
    df_vendas, df_clientes, custos_json = load_data()

    # 1. Preparar Custos (Preço mais recente em USD)
    custos_lista = []
    for p in custos_json:
        ultimo_custo = p['historic_data'][-1]['usd_price']
        custos_lista.append({'id_product': p['product_id'], 'usd_cost': ultimo_custo})
    df_custos = pd.DataFrame(custos_lista)

    # 2. Cruzar Vendas com Clientes (Chave: code)
    # Importante: Garantir que ambos sejam do mesmo tipo (inteiro)
    df_clientes['code'] = df_clientes['code'].astype(int)
    df_vendas['id_client'] = df_vendas['id_client'].astype(int)

    df_mestre = df_vendas.merge(df_clientes, left_on='id_client', right_on='code')
    
    # 3. Cruzar com Custos
    df_mestre = df_mestre.merge(df_custos, on='id_product')

    # 4. Calcular Lucro (Cotação R$ 5.00)
    cotacao = 5.00
    df_mestre['total_cost_brl'] = df_mestre['qtd'] * df_mestre['usd_cost'] * cotacao
    df_mestre['profit'] = df_mestre['total'] - df_mestre['total_cost_brl']

    # 5. Agrupar por Nome Completo e Email
    ranking_clientes = (df_mestre.groupby(['full_name', 'email'])['profit']
                        .sum()
                        .sort_values(ascending=False)
                        .reset_index())

    # 6. Salvar Resultados
    os.makedirs('reports', exist_ok=True)
    ranking_clientes.to_csv(os.path.join('reports', 'ranking_clientes_lucro.csv'), index=False)
    
    print("\n🏆 --- TOP 5 CLIENTES MAIS LUCRATIVOS ---")
    print(ranking_clientes[['full_name', 'profit']].head(5))

if __name__ == "__main__":
    analyze_customers()