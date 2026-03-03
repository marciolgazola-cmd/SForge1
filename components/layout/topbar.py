import streamlit as st


def render_topbar(title: str, subtitle: str = "", user_name: str = "CVO") -> str:
    st.markdown("<div class='sf-topbar'>", unsafe_allow_html=True)
    left, middle, right = st.columns([1.7, 1.2, 0.7])
    with left:
        logo_col, text_col = st.columns([0.45, 1.55])
        with logo_col:
            st.image("logo_sforge.jpg", use_container_width=True)
        with text_col:
            st.markdown(
                f"""
                <div class="sf-chip">Synapse Forge</div>
                <div style="font-size:1.1rem;font-weight:700;margin-top:.35rem;">{title}</div>
                <div class="sf-muted" style="font-size:.9rem;">{subtitle}</div>
                """,
                unsafe_allow_html=True,
            )
    with middle:
        st.markdown(
            "<div class='sf-chip' style='margin-bottom:.35rem;'>Workspace</div>",
            unsafe_allow_html=True,
        )
        query = st.text_input(
            "Buscar",
            key=f"search_{title}",
            placeholder="Buscar comandos, projetos, logs...",
            label_visibility="collapsed",
        )
    with right:
        st.markdown(
            f"""
            <div style="display:flex;justify-content:flex-end;align-items:center;gap:.6rem;flex-wrap:wrap;">
                <span class="sf-chip">⌘K</span>
                <span class="sf-chip">👤 {user_name}</span>
            </div>
            """,
            unsafe_allow_html=True,
        )
    st.markdown("</div>", unsafe_allow_html=True)
    return query
