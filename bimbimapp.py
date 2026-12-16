import streamlit as st
import pandas as pd

st.set_page_config(page_title="O Alerta Climático", page_icon="🔥", layout="centered")

st.title("O Alerta Climático: A Amazônia Virando Cerrado")
st.write("Sem sermão e sem pedir para você mudar sua rotina. Clique nas etapas abaixo para ver a linha do tempo exata do que acontece com a floresta se o ritmo atual continuar.")

st.divider()

st.header("1. Linha do Tempo do Colapso (Etapa por Etapa)")

etapa = st.select_slider(
    "Navegue pelas fases da transformação:",
    options=[
        "Etapa 1: Hoje (2026)",
        "Etapa 2: O Gatilho (2035)",
        "Etapa 3: Ponto de Não Retorno (2045)",
        "Etapa 4: Savanização (2060)",
        "Etapa 5: O Novo Cerrado (2076)"
    ]
)

if etapa == "Etapa 1: Hoje (2026)":
    floresta = 82.0
    savana_seca = 18.0
    chuva = "100% (Normal)"
    status = "ALERTA INICIAL"
    cor = "info"
    descricao = "A Amazônia já perdeu cerca de 18% de sua área original. As bordas (Arco do Desmatamento) já sofrem com secas fortes e queimadas, mas o coração da floresta ainda consegue produzir chuva para o Brasil."
    consequencia_brasil = "Ondas de calor mais frequentes no Sudeste e Centro-Oeste, mas as represas ainda enchem."

elif etapa == "Etapa 2: O Gatilho (2035)":
    floresta = 78.0
    savana_seca = 22.0
    chuva = "85% (-15% de umidade)"
    status = "ZONA DE PERIGO"
    cor = "warning"
    descricao = "O desmatamento e o aquecimento global atingem o limite crítico de 22%. As árvores começam a morrer de sede mesmo nas áreas onde ninguém cortou madeira."
    consequencia_brasil = "Os rios voadores perdem força. Crises hídricas e racionamento de água começam a aparecer com frequência nas grandes cidades."

elif etapa == "Etapa 3: Ponto de Não Retorno (2045)":
    floresta = 74.0
    savana_seca = 26.0
    chuva = "65% (-35% de umidade)"
    status = "PONTO DE NÃO RETORNO ATINGIDO"
    cor = "error"
    descricao = "O ciclo da chuva quebrou de vez. Mesmo se o desmatamento fosse zerado hoje, a floresta não tem mais umidade para sobreviver. O fogo natural se espalha pelo mato seco todos os anos."
    consequencia_brasil = "Apagões de energia (falta água nas hidrelétricas) e quebra severa nas safras de alimentos. O preço da comida dispara."

elif etapa == "Etapa 4: Savanização (2060)":
    floresta = 55.0
    savana_seca = 45.0
    chuva = "45% (-55% de umidade)"
    status = "TRANSIÇÃO PARA CERRADO"
    cor = "error"
    descricao = "Quase metade da antiga floresta já morreu. No lugar das árvores de 40 metros de altura, cresce um mato ralo, arbustos retorcidos e gramíneas secas, igual a um Cerrado degradado."
    consequencia_brasil = "O Centro-Oeste e o Sudeste enfrentam secas extremas quase o ano inteiro. Cidades sofrem com calor insuportável."

else:
    floresta = 35.0
    savana_seca = 65.0
    chuva = "30% (-70% de umidade)"
    status = "CERRADO CONSOLIDADO"
    cor = "error"
    descricao = "A maior floresta tropical do planeta deixou de existir como conhecíamos. Sobrou apenas uma faixa úmida perto da Cordilheira dos Andes. O resto virou uma savana seca e quente."
    consequencia_brasil = "O mapa climático do Brasil mudou permanentemente. O aviso foi dado décadas antes, mas a inércia venceu."

col1, col2, col3 = st.columns(3)
col1.metric("Floresta Tropical", f"{floresta}%")
col2.metric("Área Virando Cerrado", f"{savana_seca}%")
col3.metric("Rios Voadores", chuva)

if cor == "info":
    st.info(f"**{status}:** {descricao}")
elif cor == "warning":
    st.warning(f"**{status}:** {descricao}")
else:
    st.error(f"**{status}:** {descricao}")

st.write(f"**Impacto direto no resto do Brasil:** {consequencia_brasil}")

st.divider()

st.header("2. O Gráfico da Inversão (Floresta vs. Cerrado Seco)")
st.write("Veja o momento exato em que a área degradada ultrapassa a floresta viva:")

dados_grafico = pd.DataFrame({
    "Ano": ["2026", "2035", "2045", "2060", "2076"],
    "Floresta Tropical (%)": [ 82, 78, 74, 55, 35],
    "Área Seca / Cerrado (%)": [18, 22, 26, 45, 65]
}).set_index("Ano")

st.line_chart(dados_grafico, color=["#2e7d32", "#d84315"])

st.divider()

st.header("3. Teste de Realidade")
if st.button("Simular o que acontece se ninguém fizer nada"):
    st.toast("Simulação concluída: Em 50 anos, 65% da Amazônia vira savana seca.", icon="🔥")
    st.write("Resultado: O ciclo segue exatamente as 5 etapas acima. Não importa se as pessoas concordam ou não com os dados — a física e o clima respondem apenas à quantidade de carbono na atmosfera e árvores derrubadas.")
