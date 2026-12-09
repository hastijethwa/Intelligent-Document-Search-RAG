import streamlit as st


def show_sidebar():

    with st.sidebar:

        st.markdown("# 📄 Intelligent")
        st.markdown("## Document Search")

        st.caption(
            "AI-Powered Research Assistant"
        )

        st.divider()

        # ----------------------------------
        # Navigation
        # ----------------------------------

        page = st.radio(
            "📂 Navigation",
            [
                "🏠 Dashboard",
                "📄 Upload",
                "💬 Chat",
                "🕒 History"
            ]
        )

        st.divider()

        # ----------------------------------
        # Features
        # ----------------------------------

        st.markdown("### 🚀 Features")

        st.markdown("""
- 📄 PDF Upload
- 🔍 Semantic Search
- 🧠 AI Embeddings
- 📚 FAISS Vector Search
- 📑 Multi-page Retrieval
- 🎯 Keyword Highlighting
- 📊 Search Analytics
- 📈 Interactive Charts
- 📥 PDF Export
        """)

    return page