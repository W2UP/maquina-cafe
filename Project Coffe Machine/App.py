import streamlit as st
import time

st.set_page_config(page_title="Máquina de Café Philips", page_icon="☕", layout="centered")

# Estado da máquina - salva mesmo se atualizar a página
if 'agua' not in st.session_state:
    st.session_state.agua = 1000
    st.session_state.graos = 250
    st.session_state.xicaras = 0
    st.session_state.mensagem = "Ligue a máquina e escolha seu café"

st.title("☕ Máquina de Café Philips EP2220")
st.subheader("Simulador Online")

# Painel de status
col1, col2, col3 = st.columns(3)
with col1:
    st.metric("Água", f"{st.session_state.agua} ml")
    st.progress(st.session_state.agua / 1000)
with col2:
    st.metric("Grãos", f"{st.session_state.graos} g")
    st.progress(st.session_state.graos / 250)
with col3:
    st.metric("Xícaras feitas", st.session_state.xicaras)
    
# Luz de Descalcificar
if st.session_state.xicaras >= 200:
    st.error("⚠️ LUZ ACESA: Hora de Descalcificar!")
else:
    st.success("Máquina OK")

st.divider()

# Botões da máquina
st.write("### Escolha sua bebida")
col1, col2 = st.columns(2)

with col1:
    if st.button("Espresso Grão", use_container_width=True):
        if st.session_state.graos >= 7 and st.session_state.agua >= 50:
            st.session_state.mensagem = "Moendo grão... Fazendo Espresso"
            time.sleep(2)
            st.session_state.graos -= 7
            st.session_state.agua -= 50
            st.session_state.xicaras += 1
            st.session_state.mensagem = "Espresso pronto! ☕"
            st.rerun()
        else:
            st.warning("Sem água ou grão suficiente!")

    if st.button("Café Normal Grão", use_container_width=True):
        if st.session_state.graos >= 10 and st.session_state.agua >= 120:
            st.session_state.mensagem = "Moendo grão... Fazendo Café"
            time.sleep(3)
            st.session_state.graos -= 10
            st.session_state.agua -= 120
            st.session_state.xicaras += 1
            st.session_state.mensagem = "Café Normal pronto! ☕"
            st.rerun()
        else:
            st.warning("Sem água ou grão suficiente!")

with col2:
    po = st.number_input("Gr de pó", min_value=5, max_value=15, value=10)
    if st.button("Café com Pó", use_container_width=True):
        if st.session_state.agua >= 120:
            st.session_state.mensagem = "Passando água no pó..."
            time.sleep(2)
            st.session_state.agua -= 120
            st.session_state.xicaras += 1
            st.session_state.mensagem = "Café com Pó pronto! ☕"
            st.rerun()
        else:
            st.warning("Sem água suficiente!")

    if st.button("Água Quente", use_container_width=True):
        st.session_state.agua -= 200
        st.session_state.mensagem = "Saindo água quente"
        st.rerun()

st.divider()
st.info(st.session_state.mensagem)

# Botão de Descalcificar
if st.button("🧽 Descalcificar"):
    with st.spinner("Descalcificando... 30 segundos"):
        time.sleep(3)
        st.session_state.xicaras = 0
        st.session_state.mensagem = "Descalcificação concluída! Luz apagou."
        st.rerun()

# Reabastecer
st.divider()
if st.button("Reabastecer Água e Grãos"):
    st.session_state.agua = 1000
    st.session_state.graos = 250
    st.session_state.mensagem = "Máquina reabastecida"
    st.rerun()