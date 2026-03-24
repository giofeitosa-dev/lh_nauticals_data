# ⚓ LH Nautical - Data Intelligence

Este projeto foi desenvolvido para a **LH Nautical**, uma empresa do setor náutico, com o objetivo de transformar dados brutos de vendas e CRM em inteligência de negócio.

## 📊 Principais Entregas

- **Saneamento de Dados:** Limpeza de e-mails corrompidos e padronização de datas.
- **Análise de Lucratividade:** Identificação dos produtos que geram prejuízo devido aos custos de importação e cotação do dólar.
- **Ranking VIP:** Mapeamento dos clientes mais lucrativos para ações de fidelização.
- **Previsão de Demanda:** Análise de tendência (Média Móvel) para planejamento de estoque.
- **Sistema de Recomendação:** Sugestões automáticas de Cross-Sell para os 10 maiores clientes.

## 🛠️ Tecnologias Utilizadas

- **Python 3.12+**
- **Pandas:** Manipulação e tratamento de dados.
- **Matplotlib:** Visualizações e gráficos.
- **Git/GitHub:** Controle de versão.

## 🚀 Como Executar

1. Clone o repositório:
   `git clone https://github.com/giofeitosa-dev/lh_nauticals_data.git`
2. Instale as dependências:
   `pip install -r requirements.txt`
3. Execute as análises na ordem:
   - `python src/cleaning.py`
   - `python src/analysis.py`
   - `python src/customers.py`
   - `python src/forecasting.py`
   - `python src/recommendations.py`
   - `python src/visualizations.py`

## 📈 Resultados Visuais
Os gráficos de tendência e lucratividade são gerados automaticamente na pasta `reports/`.