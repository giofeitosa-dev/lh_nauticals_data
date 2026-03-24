import pandas as pd
import json
import os

def generate_recommendations():
    print("🛒 Gerando guia de recomendações (Traduzindo IDs para nomes)...")
    
   
    path_vendas = os.path.join('reports', 'vendas_limpas.csv')
    path_clientes = os.path.join('data', 'clientes_crm.json')
    path_custos = os.path.join('data', 'custos_importacao.json')
    path_ranking = os.path.join('reports', 'ranking_clientes_lucro.csv')

    
    df_vendas = pd.read_csv(path_vendas)
    with open(path_clientes, 'r', encoding='utf-8') as f:
        df_clientes = pd.DataFrame(json.load(f))
    
    
    with open(path_custos, 'r', encoding='utf-8') as f:
        custos_json = json.load(f)
    
    
    mapa_produtos = {}
    for item in custos_json:
        p_id = item.get('product_id')
        p_nome = item.get('product_name') or item.get('name') or f"Produto {p_id}"
        mapa_produtos[p_id] = p_nome

    
    df_vendas['product_name'] = df_vendas['id_product'].map(mapa_produtos)

    
    df = df_vendas.merge(df_clientes[['code', 'full_name']], left_on='id_client', right_on='code')

    
    matrix = df.groupby(['id_client', 'product_name'])['qtd'].sum().unstack().fillna(0)
    matrix = matrix.map(lambda x: 1 if x > 0 else 0)

   
    product_similarity = matrix.corr()

    
    df_vip = pd.read_csv(path_ranking).head(10)
    recommendations_list = []

    for _, cliente in df_vip.iterrows():
        nome_cliente = cliente['full_name']
        vendas_cliente = df[df['full_name'] == nome_cliente]
        
        if vendas_cliente.empty: continue
            
        comprados = vendas_cliente['product_name'].unique()
        
        similar_scores = pd.Series(dtype='float64')
        for p in comprados:
            if p in product_similarity.columns:
                similar_scores = pd.concat([similar_scores, product_similarity[p]])
        
        recs = similar_scores.groupby(similar_scores.index).sum().sort_values(ascending=False)
        recs = recs.drop(labels=comprados, errors='ignore')
        
        top_rec = recs.head(2).index.tolist()
        
        recommendations_list.append({
            'cliente': nome_cliente,
            'sugerir_venda': " & ".join(top_rec) if top_rec else "Novos Lançamentos"
        })

    
    df_final = pd.DataFrame(recommendations_list)
    df_final.to_csv(os.path.join('reports', 'guia_recomendacoes_vip.csv'), index=False)
    
    print("\n✅ Sucesso! Agora os produtos aparecem pelos nomes.")
    print(df_final.head(5))

if __name__ == "__main__":
    generate_recommendations()