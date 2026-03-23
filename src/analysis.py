import pandas as pd
import json
import os

def load_data():
   
    df_vendas = pd.read_csv(os.path.join('reports', 'vendas_limpas.csv'))
    df_prods = pd.read_csv(os.path.join('reports', 'produtos_limpos.csv'))
    
   
    with open(os.path.join('data', 'custos_importacao.json'), 'r', encoding='utf-8') as f:
        custos_json = json.load(f)
    
    return df_vendas, df_prods, custos_json

def calculate_losses():
    df_vendas, df_prods, custos_json = load_data()
    

    custos_lista = []
    for p in custos_json:
        
        ultimo_custo = p['historic_data'][-1]['usd_price']
        custos_lista.append({'id_product': p['product_id'], 'usd_cost': ultimo_custo})
    
    df_custos = pd.DataFrame(custos_lista)

   
    df_analise = df_vendas.merge(df_prods[['code', 'name']], left_on='id_product', right_on='code')
    df_analise = df_analise.merge(df_custos, on='id_product')

   
    cotacao = 5.00
    df_analise['total_cost_brl'] = df_analise['qtd'] * df_analise['usd_cost'] * cotacao
    df_analise['profit_loss'] = df_analise['total'] - df_analise['total_cost_brl']

  
    prejuizos = df_analise[df_analise['profit_loss'] < 0]
    ranking_prejuizo = (prejuizos.groupby('name')['profit_loss']
                        .sum()
                        .sort_values()
                        .reset_index())

    print("\n📉 --- RANKING DE PREJUÍZOS POR PRODUTO ---")
    print(ranking_prejuizo.head(10))
    

    ranking_prejuizo.to_csv(os.path.join('reports', 'ranking_prejuizos.csv'), index=False)
    print("\n✅ Relatório de prejuízos gerado em 'reports/ranking_prejuizos.csv'")

if __name__ == "__main__":
    calculate_losses()