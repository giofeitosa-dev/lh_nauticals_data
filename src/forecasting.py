import pandas as pd
import numpy as np
import os

def generate_forecast():
    print("🔮 Calculando previsão de demanda para os próximos 30 dias...")
    
    path_vendas = os.path.join('reports', 'vendas_limpas.csv')
    if not os.path.exists(path_vendas):
        print("❌ Erro: 'vendas_limpas.csv' não encontrado!")
        return

    df = pd.read_csv(path_vendas)
    df['sale_date'] = pd.to_datetime(df['sale_date'])

    
    daily_sales = df.groupby('sale_date')['total'].sum().reset_index()
    daily_sales = daily_sales.sort_values('sale_date')

    
    daily_sales['moving_avg_7d'] = daily_sales['total'].rolling(window=7).mean()

    
    recent_sales = daily_sales.tail(30)
    growth_rate = (recent_sales['total'].iloc[-1] - recent_sales['total'].iloc[0]) / recent_sales['total'].iloc[0]
    
    
    current_avg = daily_sales['total'].tail(30).mean()
    forecasted_daily_avg = current_avg * (1 + (growth_rate / 10)) 

    
    forecast_data = {
        'period': 'Próximos 30 dias',
        'estimated_daily_avg': forecasted_daily_avg,
        'estimated_total_revenue': forecasted_daily_avg * 30,
        'growth_trend': "Alta" if growth_rate > 0 else "Baixa"
    }
    
    df_forecast = pd.DataFrame([forecast_data])
    df_forecast.to_csv(os.path.join('reports', 'previsao_demanda.csv'), index=False)
    
    #
    daily_sales.to_csv(os.path.join('reports', 'serie_historica_vendas.csv'), index=False)

    print(f"\n📈 Tendência de Crescimento: {forecast_data['growth_trend']}")
    print(f"💰 Previsão de Faturamento Total (Próximos 30 dias): R$ {forecast_data['estimated_total_revenue']:,.2f}")
    print(f"✅ Previsão salva em 'reports/previsao_demanda.csv'")

if __name__ == "__main__":
    generate_forecast()