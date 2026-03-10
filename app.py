import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go

# ==========================================
# CONFIGURAÇÃO DA PÁGINA
# ==========================================
st.set_page_config(page_title="GQ - Ketonano-X | Grupo 14", layout="wide", page_icon="🔬")

# ==========================================
# SIDEBAR - INFORMAÇÕES DO PROJETO
# ==========================================
st.sidebar.image("https://upload.wikimedia.org/wikipedia/commons/thumb/1/15/Logotipo_da_Universidade_de_S%C3%A3o_Paulo.svg/1200px-Logotipo_da_Universidade_de_S%C3%A3o_Paulo.svg.png", width=150)
st.sidebar.title("Projeto de GQ")
st.sidebar.markdown("**Produto:** Cetoconazol Nanocristal (Ketonano-X)")
st.sidebar.markdown("**Inovação:** Tecnologia Top-Down")
st.sidebar.markdown("---")
st.sidebar.subheader("👨‍🔬 Grupo 14")
st.sidebar.markdown("""
- David Cintra
- Enzo Santomartino
- Gabriel Katakura
- Leonardo de Jesus
- Nicollas Braga
- Tarik Kissuani
""")

# ==========================================
# CABEÇALHO PRINCIPAL
# ==========================================
st.title("🛡️ Sistema LIMS: Controle de Qualidade e Liberação de Lote")
st.markdown("Dashboard interativo para avaliação dos **Atributos Críticos de Qualidade (CQAs)** de nanocristais de cetoconazol, validando o lote conforme os preceitos de Quality by Design (QbD).")

st.divider()

# ==========================================
# SEÇÃO 1: INSERÇÃO DE DADOS DO LOTE (O SIMULADOR)
# ==========================================
st.subheader("📋 Inserir Dados Analíticos do Lote")

col1, col2, col3, col4 = st.columns(4)

with col1:
    tamanho = st.number_input("Tamanho de Partícula (nm)", min_value=10, max_value=1000, value=250, help="Especificação: 100nm a 500nm")
with col2:
    pdi = st.number_input("Índice de Polidispersão (PDI)", min_value=0.01, max_value=1.00, value=0.20, step=0.01, help="Especificação: ≤ 0.30")
with col3:
    zeta = st.number_input("Potencial Zeta (mV)", min_value=-100.0, max_value=100.0, value=-35.0, step=1.0, help="Especificação: ≥ +30mV ou ≤ -30mV")
with col4:
    teor = st.number_input("Teor de Ativo (%)", min_value=80.0, max_value=120.0, value=100.5, step=0.1, help="Especificação: 95.0% a 105.0%")

# Lógica de Aprovação (Regras de Negócio de GQ)
status_tamanho = 100 <= tamanho <= 500
status_pdi = pdi <= 0.30
status_zeta = zeta <= -30 or zeta >= 30
status_teor = 95.0 <= teor <= 105.0

lote_aprovado = status_tamanho and status_pdi and status_zeta and status_teor

# ==========================================
# SEÇÃO 2: RESULTADO DA LIBERAÇÃO
# ==========================================
st.subheader("⚖️ Decisão da Garantia da Qualidade")

if lote_aprovado:
    st.success("### ✅ LOTE LIBERADO - Os parâmetros atendem às especificações rigorosas do QbD.")
    st.balloons()
else:
    st.error("### ❌ LOTE RETIDO - Desvio de Qualidade Detectado. Iniciar investigação (OOS).")

# Tabela de Especificações visual
st.markdown("#### Laudo Analítico (CoA)")
df_coa = pd.DataFrame({
    "Parâmetro Crítico (CQA)": ["Tamanho de Partícula", "PDI", "Potencial Zeta", "Teor de Cetoconazol"],
    "Resultado Encontrado": [f"{tamanho} nm", f"{pdi}", f"{zeta} mV", f"{teor} %"],
    "Especificação": ["100 - 500 nm", "Máx 0.30", "≥ +30 ou ≤ -30 mV", "95.0 - 105.0 %"],
    "Status": ["Passou" if status_tamanho else "Falhou",
               "Passou" if status_pdi else "Falhou",
               "Passou" if status_zeta else "Falhou",
               "Passou" if status_teor else "Falhou"]
})
st.table(df_coa)

st.divider()

# ==========================================
# SEÇÃO 3: JUSTIFICATIVA CIENTÍFICA (NOYES-WHITNEY)
# ==========================================
st.subheader("📈 Impacto da Nanotecnologia na Dissolução")
st.markdown("""
A aprovação do tamanho da partícula é o fator mais crítico. Conforme a **Equação de Noyes-Whitney**, a redução para a escala nanométrica aumenta drasticamente a área superficial específica ($A$), contornando a baixa solubilidade (Classe II do SCB) e a dependência do pH gástrico.
""")
st.latex(r'''\frac{dC}{dt} = \frac{D \cdot A \cdot (C_s - C)}{h}''')

# Gráfico Simulado Dinâmico (Plotly)
tempo = np.linspace(0, 120, 100)
# Curva do Cetoconazol Padrão (lenta)
diss_padrao = 40 * (1 - np.exp(-0.02 * tempo))
# Curva do Nanocristal (rápida, ajustada pelo tamanho inserido no painel)
fator_aceleracao = 500 / tamanho if tamanho > 0 else 1
diss_nano = 98 * (1 - np.exp(-(0.05 * fator_aceleracao) * tempo))

fig = go.Figure()
fig.add_trace(go.Scatter(x=tempo, y=diss_padrao, mode='lines', name='Cetoconazol Convencional', line=dict(color='gray', dash='dash')))
fig.add_trace(go.Scatter(x=tempo, y=diss_nano, mode='lines', name='Ketonano-X (Nanocristal)', line=dict(color='blue', width=3)))

fig.update_layout(
    title="Simulação Preditiva: Perfil de Dissolução In Vitro (Baseado no tamanho de partícula atual)",
    xaxis_title="Tempo (minutos)",
    yaxis_title="Fármaco Dissolvido (%)",
    template="plotly_white",
    hovermode="x unified"
)
st.plotly_chart(fig, width='stretch')

st.caption("Nota: Gráfico gerado dinamicamente. Altere o 'Tamanho de Partícula' no painel acima para ver o impacto em tempo real na velocidade de dissolução.")
