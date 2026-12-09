import streamlit as st
import os
from collections import Counter
import plotly.express as px
import pandas as pd
from utils.vector_store import VectorStore
from utils.analytics import get_statistics


def dashboard():

    # ----------------------------------
    # Header
    # ----------------------------------

    st.markdown("""
    # 📄 Intelligent Document Search System
    ### <span style='color:gray;'>AI-Powered Research Assistant</span>
    """, unsafe_allow_html=True)

    st.markdown("---")

    # ----------------------------------
    # Welcome Banner
    # ----------------------------------

    st.success("""
    ## 🤖 Welcome to the Intelligent Document Search System

    Search information from:

    ✅ Uploaded PDF Documents

    ✅ AI Semantic Search

    ✅ FAISS Vector Database

    ✅ Research Paper Dataset

    Ask questions naturally and receive intelligent answers in seconds.
    """)

    st.markdown("---")

    # ----------------------------------
    # Example Questions
    # ----------------------------------

    st.subheader("💡 Example Questions")

    col1, col2 = st.columns(2)

    with col1:

        st.success("📖 What is Machine Learning?")
        st.success("🧠 Explain Neural Networks")
        st.success("📌 What is the conclusion?")

    with col2:

        st.success("📑 Summarize Chapter 2")
        st.success("👤 Who is the author?")
        st.success("📊 Explain Big Data")

    st.markdown("---")

    # ----------------------------------
    # Live Statistics
    # ----------------------------------

    upload_folder = "data/uploaded_documents"

    if os.path.exists(upload_folder):

        documents = len([
            file
            for file in os.listdir(upload_folder)
            if file.endswith(".pdf")
        ])

    else:

        documents = 0

    questions = len(
        st.session_state.get(
            "history",
            []
        )
    )

    last_file = (
        st.session_state.get("last_file")
        if st.session_state.get("last_file")
        else "None"
    )

    total_chunks = 0

    try:

        store = VectorStore()

        store.load_index()

        total_chunks = len(store.metadata)

    except Exception:

        total_chunks = 0

    # ----------------------------------
    # System Statistics
    # ----------------------------------

    st.markdown("## 📈 System Statistics")
    st.caption("Live statistics of your document search system")

    col1, col2, col3, col4, col5 = st.columns(5)

    with col1:

        st.metric(
            "📄 Uploaded PDFs",
            documents
        )

    with col2:

        st.metric(
            "🧩 Indexed Chunks",
            total_chunks
        )

    with col3:

        st.metric(
            "💬 Questions",
            questions
        )

    with col4:

        st.metric(
            "📂 Last File",
            last_file
        )

    with col5:

        st.metric(
            "📚 Research Papers",
            "5000"
        )

    st.markdown("---")

    st.success(
        "🟢 AI Engine Ready | Semantic Search Active | FAISS Index Loaded"
    )

    st.markdown("---")

    # ----------------------------------
    # Search Analytics
    # ----------------------------------

    stats = get_statistics()

    st.markdown("## 📊 Search Analytics")
    st.caption("Track search performance and usage")
    
    col1, col2 = st.columns(2)

    with col1:

        st.metric(
            "🔍 Total Searches",
            stats["total_searches"]
        )

        st.metric(
            "📄 Most Searched Document",
            stats["top_document"]
        )

        st.metric(
            "⭐ Average Similarity",
            f"{stats['average_similarity']}%"
        )

    with col2:

        st.metric(
            "📑 Most Viewed Page",
            stats["top_page"]
        )

        st.metric(
            "🕒 Last Search",
            stats["last_search"]
            if stats["last_search"]
            else "None"
        )

    st.markdown("---")

    # ----------------------------------
    # Recent Searches
    # ----------------------------------

    st.markdown("## 🔥 Recent Searches")
    st.caption("Your latest search queries")

    if len(stats["recent_searches"]) == 0:

        st.info("No searches yet.")

    else:

        for i, search in enumerate(stats["recent_searches"], start=1):

            st.write(f"**{i}.** {search}")

    st.markdown("---")

    # ----------------------------------
    # System Overview
    # ----------------------------------

    # ----------------------------------
    # Search Statistics
    # ----------------------------------

    st.markdown("## 📊 Search Statistics")
    st.caption("Interactive visualization of search activity")

    history = st.session_state.get("history", [])

    if len(history) == 0:

        st.info("📈 Charts will appear after you perform searches.")

    else:

        col1, col2 = st.columns(2)

        # ----------------------------------
        # Chart 1 - Question Length
        # ----------------------------------

        question_lengths = [
            len(item["question"].split())
            for item in history
        ]

        df_questions = pd.DataFrame({
            "Question Length": question_lengths
        })

        fig1 = px.histogram(
            df_questions,
            x="Question Length",
            nbins=8,
            title="Question Length Distribution",
            color_discrete_sequence=["#4F46E5"]
        )

        fig1.update_layout(
            height=350,
            margin=dict(l=20, r=20, t=50, b=20),
            template="plotly"
        )

        with col1:
            st.plotly_chart(
                fig1,
                use_container_width=True
            )
            
        # ----------------------------------
        # Chart 2 - Searches per Document
        # ----------------------------------

        document_names = [
            item["document"]
            for item in history
        ]

        counts = Counter(document_names)

        df_documents = pd.DataFrame({
            "Document": list(counts.keys()),
            "Searches": list(counts.values())
        })

        fig2 = px.bar(
            df_documents,
            x="Document",
            y="Searches",
            title="Searches per Document",
            color="Searches",
            color_continuous_scale="Blues"
        )

        fig2.update_layout(
            height=350,
            margin=dict(l=20, r=20, t=50, b=20),
            template="plotly",
            coloraxis_showscale=False,
            xaxis_title="",
            yaxis_title="Number of Searches"
        )

        fig2.update_xaxes(tickangle=20)

        with col2:
            st.plotly_chart(
                fig2,
                use_container_width=True
            )

    st.markdown("---")
    
    # ----------------------------------
    # Footer
    # ----------------------------------

    st.markdown(
        """
        <div style='text-align:center; padding:20px; color:gray;'>

        <hr>

        <h4>Developed By</h4>

        <b>Hasti Jethwa</b><br>
        <b>Kavya Rajput</b>

        <br><br>

        <h4>Technologies Used</h4>

        Python • Streamlit • FAISS • Sentence Transformers •
        Pandas • NumPy • PyMuPDF • ReportLab

        <br><br>

        <small>
        Intelligent Document Search System
        </small>

        </div>
        """,
        unsafe_allow_html=True
    )