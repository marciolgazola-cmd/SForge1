import streamlit as st


def render_landing() -> None:
    st.markdown(
        """
        <section class='sf-card' style='padding:32px;'>
          <span class='sf-chip'>Dev Tool Platform</span>
          <h1 style='margin:.7rem 0 0;'>Construa, aprove e opere projetos com IA no mesmo workspace</h1>
          <p class='sf-muted' style='font-size:1rem;max-width:840px;'>
            Interface inspirada em VS Code, Cursor e Lovable, mantendo toda a orquestração
            do MOAI e dos agentes da Synapse Forge.
          </p>
        </section>
        """,
        unsafe_allow_html=True,
    )

    c1, c2 = st.columns(2)
    with c1:
        if st.button("Começar agora", type="primary", use_container_width=True):
            st.session_state.current_page = "login"
            st.rerun()
    with c2:
        if st.button("Entrar no Dashboard", use_container_width=True):
            st.session_state.current_page = "dashboard"
            st.rerun()

    st.markdown("### Features")
    f1, f2, f3 = st.columns(3)
    with f1:
        st.markdown("<div class='sf-card'><h4>⚡ Fluxo Rápido</h4><p class='sf-muted'>Comandos, automações e contexto por projeto.</p></div>", unsafe_allow_html=True)
    with f2:
        st.markdown("<div class='sf-card'><h4>🧠 MOAI + Agentes</h4><p class='sf-muted'>Análise, proposta, código, qualidade e documentação.</p></div>", unsafe_allow_html=True)
    with f3:
        st.markdown("<div class='sf-card'><h4>📈 Operação Unificada</h4><p class='sf-muted'>Métricas, logs, backup e monitoramento em um só lugar.</p></div>", unsafe_allow_html=True)

    st.markdown("### Como Funciona")
    s1, s2, s3 = st.columns(3)
    s1.markdown("<div class='sf-card'><h4>1. Capture requisitos</h4><p class='sf-muted'>Estruture problema, objetivos e escopo.</p></div>", unsafe_allow_html=True)
    s2.markdown("<div class='sf-card'><h4>2. Revise e aprove</h4><p class='sf-muted'>Central de Aprovações com governança.</p></div>", unsafe_allow_html=True)
    s3.markdown("<div class='sf-card'><h4>3. Entregue e opere</h4><p class='sf-muted'>Execução assistida por agentes e relatórios contínuos.</p></div>", unsafe_allow_html=True)
