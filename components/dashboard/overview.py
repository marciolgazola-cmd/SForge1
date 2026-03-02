import streamlit as st


def render_activity_feed(items):
    st.markdown("### Atividade Recente")
    if not items:
        st.info("Sem eventos recentes.")
        return

    for event in items:
        st.markdown(
            f"<div class='sf-card' style='margin-bottom:10px;'><div style='font-size:.92rem;'>"
            f"{event}</div></div>",
            unsafe_allow_html=True,
        )
