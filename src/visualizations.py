import pandas as pd
import matplotlib.pyplot as plt
import os

def generate_loss_chart():
    print("📊 Gerando gráfico de análise de prejuízos...")
    
    
    path_ranking = os.path.join('reports', 'ranking_prejuizos.csv')
    
    if not os.path.exists(path_ranking):
        print("❌ Erro: 'ranking_prejuizos.csv' não encontrado. Rode o analysis.py primeiro!")
        return

    df = pd.read_csv(path_ranking)

    
    top_5 = df.head(5).copy()
    
    
    top_5['abs_loss'] = top_5['profit_loss'].abs()

    
    plt.figure(figsize=(12, 7))
    bars = plt.barh(top_5['name'], top_5['abs_loss'], color='#d63031')

    
    for bar in bars:
        width = bar.get_width()
        plt.text(width, bar.get_y() + bar.get_height()/2, 
                 f' R$ {width:,.2f}', 
                 va='center', fontweight='bold', fontsize=10)

    plt.xlabel('Magnitude do Prejuízo (R$)', fontsize=12)
    plt.title('Top 5 Maiores Prejuízos Acumulados - LH Nautical', fontsize=14, fontweight='bold')
    plt.gca().invert_yaxis() 
    plt.grid(axis='x', linestyle='--', alpha=0.7)
    plt.tight_layout()

    
    output_path = os.path.join('reports', 'grafico_prejuizos.png')
    plt.savefig(output_path)
    print(f"✅ Sucesso! Gráfico salvo em: {output_path}")

if __name__ == "__main__":
    generate_loss_chart()