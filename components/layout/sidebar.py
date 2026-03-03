from typing import Dict, Tuple

import streamlit as st


NAV_ITEMS = [
    ("landing", "🚀 Landing"),
    ("login", "🔐 Login"),
    ("register", "🧾 Registro"),
    ("dashboard", "🌟 Dashboard Executivo"),
    ("requisitos", "📝 Entrada de Requisitos"),
    ("aprovacoes", "✅ Central de Aprovações"),
    ("timeline", "⏳ Linha do Tempo do Projeto"),
    ("project_management", "🚧 Gestão de Projetos"),
    ("relatorios", "📊 Relatórios Detalhados"),
    ("chat_moai", "💬 Comunicação com MOAI"),
    ("documentation", "📚 Módulo de Documentação"),
    ("code_viewer", "💻 Visualizador de Código"),
    ("infra_backup", "⚙️ Infraestrutura e Backup"),
    ("settings", "🛠️ Configurações"),
    ("sobre", "ℹ️ Sobre o CognitoLink"),
]


def render_sidebar(current_page: str, pending_count: int = 0) -> str:
    with st.sidebar:
        st.image("logo_sforge.jpg", use_container_width=True)
        st.markdown("## Synapse Forge")
        st.caption("CognitoLink | Developer Command Center")
        st.markdown("### Navegação")

        options = []
        labels_map: Dict[str, str] = {}
        for key, label in NAV_ITEMS:
            rendered = f"{label} ({pending_count})" if key == "aprovacoes" else label
            options.append(rendered)
            labels_map[rendered] = key

        current_label = next(
            (lbl for k, lbl in [(k, f"{l} ({pending_count})" if k == "aprovacoes" else l) for k, l in NAV_ITEMS] if k == current_page),
            options[0],
        )

        selected_label = st.radio(
            "Menu",
            options,
            index=options.index(current_label) if current_label in options else 0,
            label_visibility="collapsed",
        )

        st.markdown("---")
        st.caption("Tema e densidade ficam em Configurações.")

    return labels_map[selected_label]
