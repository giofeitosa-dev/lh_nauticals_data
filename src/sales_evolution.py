import pandas as pd
import os

def analyze_daily_sales():
    print("📅 Analisando médias de vendas por dia da semana (Coluna: sale_date)...")
    
    path_vendas = os.path.join('reports', 'vendas_limpas.csv')
    if not os.path.exists(path_vendas):
        print("❌ Erro: 'vendas_limpas.csv' não encontrado!")
        return

    df = pd.read_csv(path_vendas)

    
    coluna_data = 'sale_date'
    
    if coluna_data not in df.columns:
        print(f"❌ Erro: Coluna '{coluna_data}' não encontrada.")
        print(f"Colunas disponíveis no CSV: {df.columns.tolist()}")
        return

   
    df[coluna_data] = pd.to_datetime(df[coluna_data])

    
    all_dates = pd.date_range(start='2023-01-01', end='2023-12-31')
    df_calendar = pd.DataFrame({coluna_data: all_dates})

    
    sales_per_day = df.groupby(coluna_data)['total'].sum().reset_index()

    
    df_complete = df_calendar.merge(sales_per_day, on=coluna_data, how='left').fillna(0)

    
    dias_pt = {
        'Monday': 'Segunda', 'Tuesday': 'Terça', 'Wednesday': 'Quarta',
        'Thursday': 'Quinta', 'Friday': 'Sexta', 'Saturday': 'Sábado', 'Sunday': 'Domingo'
    }
    
    df_complete['day_name_en'] = df_complete[coluna_data].dt.day_name()
    df_complete['day_of_week'] = df_complete['day_name_en'].map(dias_pt)
    df_complete['day_num'] = df_complete[coluna_data].dt.dayofweek

    # 6. Calcular a Média Real por Dia da Semana
    avg_sales = (df_complete.groupby(['day_num', 'day_of_week'])['total']
                 .mean()
                 .reset_index()
                 .sort_values('day_num'))

    
    os.makedirs('reports', exist_ok=True)
    avg_sales.to_csv(os.path.join('reports', 'media_vendas_semana.csv'), index=False)
    
    print("\n📈 --- MÉDIA DE VENDAS POR DIA DA SEMANA ---")
    print(avg_sales[['day_of_week', 'total']])
    print(f"\n✅ Relatório salvo com sucesso em 'reports/media_vendas_semana.csv'")

if __name__ == "__main__":
    analyze_daily_sales()