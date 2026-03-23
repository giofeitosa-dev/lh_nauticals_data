import pandas as pd
import matplotlib.pyplot as plt
import os

def set_style():
    
    plt.style.use('ggplot')
    plt.rcParams['figure.facecolor'] = 'white'
    plt.rcParams['axes.titlesize'] = 14
    plt.rcParams['axes.labelsize'] = 12

def generate_loss_chart():
   
    print("📊 Gerando gráfico de prejuízos...")
    path = os.path.join('reports', 'ranking_prejuizos.csv')
    if not os.path.exists(path):
        print("❌ Erro: Execute o analysis.py primeiro!")
        return

    df = pd.read_csv(path)
    top_5 = df.head(5).copy()
    top_5['abs_loss'] = top_5['profit_loss'].abs()

    plt.figure(figsize=(12, 7))
    bars = plt.barh(top_5['name'], top_5['abs_loss'], color='#d63031')
    
    for bar in bars:
        width = bar.get_width()
        plt.text(width, bar.get_y() + bar.get_height()/2, 
                 f' R$ {width:,.2f}', va='center', fontweight='bold')

    plt.title('Top 5 Maiores Prejuízos Acumulados - LH Nautical', fontweight='bold')
    plt.xlabel('Magnitude do Prejuízo (R$)')
    plt.gca().invert_yaxis()
    plt.tight_layout()
    plt.savefig(os.path.join('reports', 'grafico_prejuizos.png'))
    plt.close()

def generate_customer_chart():
    
    print("👤 Gerando gráfico de clientes VIP...")
    path = os.path.join('reports', 'ranking_clientes_lucro.csv')
    if not os.path.exists(path):
        print("❌ Erro: Execute o customers.py primeiro!")
        return

    df = pd.read_csv(path)
    top_5 = df.head(5)

    plt.figure(figsize=(12, 7))
    
    bars = plt.bar(top_5['full_name'], top_5['profit'], color='#27ae60')

    for bar in bars:
        height = bar.get_height()
        plt.text(bar.get_x() + bar.get_width()/2., height,
                 f'R$ {height:,.2f}', ha='center', va='bottom', fontweight='bold')

    plt.title('Top 5 Clientes que Geram Mais Lucro - LH Nautical', fontweight='bold')
    plt.ylabel('Lucro Acumulado (R$)')
    plt.xticks(rotation=20, ha='right')
    plt.tight_layout()
    plt.savefig(os.path.join('reports', 'grafico_clientes_vip.png'))
    plt.close()

if __name__ == "__main__":
    set_style()
    generate_loss_chart()
    generate_customer_chart()
    print("\n✅ Sucesso! Os gráficos foram salvos na pasta 'reports'.")