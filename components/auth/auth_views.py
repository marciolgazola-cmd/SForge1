import streamlit as st


def render_login() -> None:
    st.markdown("### Login")
    c1, c2, c3 = st.columns([1, 1.4, 1])
    with c2:
        with st.form("form_login"):
            email = st.text_input("Email", placeholder="voce@empresa.com")
            senha = st.text_input("Senha", type="password")
            submitted = st.form_submit_button("Entrar", type="primary", use_container_width=True)
        if submitted:
            if email and senha:
                st.session_state.is_authenticated = True
                st.success("Autenticação simulada concluída.")
                st.session_state.current_page = "dashboard"
                st.rerun()
            else:
                st.error("Preencha email e senha.")


def render_register() -> None:
    st.markdown("### Registro")
    c1, c2, c3 = st.columns([1, 1.4, 1])
    with c2:
        with st.form("form_register"):
            nome = st.text_input("Nome")
            email = st.text_input("Email", placeholder="voce@empresa.com")
            senha = st.text_input("Senha", type="password")
            submitted = st.form_submit_button("Criar conta", type="primary", use_container_width=True)
        if submitted:
            if nome and email and senha:
                st.success("Conta criada (simulada). Faça login para continuar.")
                st.session_state.current_page = "login"
                st.rerun()
            else:
                st.error("Preencha todos os campos.")
