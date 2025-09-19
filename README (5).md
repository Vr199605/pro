# 🌱 Dashboard de Metas - Streamlit

Este dashboard foi desenvolvido em **Python** utilizando **Streamlit**, **Pandas** e **Plotly** para acompanhar o desempenho de comerciais com relação às metas estipuladas.

## Funcionalidades

- **Apresentação do Dashboard:** introdução visual com animações.
- **Performance Mensal:** tabela, gráfico de barras e gráfico de pizza mostrando realizado vs meta.
- **Consolidado Anual (2º Semestre):** gráfico de barras, radar chart e heatmap para análise detalhada.
- **Explicação Didática:** guia visual e textual sobre interpretação dos resultados.

## Requisitos

- Python >= 3.9
- Instalar dependências:

```bash
pip install -r requirements.txt
```

## Como Executar

```bash
streamlit run seu_arquivo.py
```

Substitua `seu_arquivo.py` pelo nome do arquivo Python que contém o dashboard.

## Estrutura do Código

1. **Instalação automática de pacotes:** caso algum pacote não esteja instalado, ele será baixado automaticamente.
2. **Mapeamento de nomes:** padronização dos nomes de comerciais.
3. **Metas mensais:** definição das metas por comercial e mês.
4. **Carregamento de dados:** dados carregados diretamente de uma planilha Google Sheets (CSV público).
5. **Filtros e visualizações:** interatividade via barra lateral, tabelas e gráficos.
6. **Explicação didática:** guia para interpretação das métricas.

## Observações

- Os filtros da barra lateral permitem selecionar **ano** e **meses** para análise.
- Cores dos KPIs: **verde** indica meta atingida e **vermelho** indica meta não atingida.
- O dashboard está preparado para **celebrar conquistas do time** e identificar **oportunidades de melhoria**.
