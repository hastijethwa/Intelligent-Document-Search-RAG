import streamlit as st
from datetime import datetime
import os
import fitz
import time

from utils.pdf_loader import DocumentLoader
from utils.chunking import TextChunker
from utils.embeddings import EmbeddingGenerator
from utils.vector_store import VectorStore
from utils.rebuild_index import rebuild_index
from utils.clear_documents import clear_uploaded_documents


def upload():

    st.title("📄 Upload Documents")
    st.caption("Upload PDF documents to build your intelligent knowledge base.")

    st.divider()

    upload_folder = "data/uploaded_documents"
    os.makedirs(upload_folder, exist_ok=True)

    if "uploaded_files" not in st.session_state:
        st.session_state["uploaded_files"] = []

    if "documents" not in st.session_state:
        st.session_state["documents"] = 0

    if "last_file" not in st.session_state:
        st.session_state["last_file"] = None

    if "pdf_text" not in st.session_state:
        st.session_state["pdf_text"] = ""

    if "total_chunks" not in st.session_state:
        st.session_state["total_chunks"] = 0

    uploaded_files = st.file_uploader(
        "Choose PDF Files",
        type=["pdf"],
        accept_multiple_files=True
    )

    if uploaded_files:

        progress = st.progress(0)
        status = st.empty()

        for index, uploaded_file in enumerate(uploaded_files):

            status.info(f"Processing {uploaded_file.name}...")

            save_path = os.path.join(upload_folder, uploaded_file.name)

            with open(save_path, "wb") as f:
                f.write(uploaded_file.getbuffer())

            pdf = fitz.open(save_path)

            total_pages = len(pdf)

            text = ""

            for page in pdf:
                text += page.get_text()

            pdf.close()

            pages = DocumentLoader.load_pdf(save_path)

            chunker = TextChunker()
            chunks = chunker.create_chunks(pages)

            generator = EmbeddingGenerator()
            embedded_chunks = generator.generate_embeddings(chunks)

            store = VectorStore()

            store.create_index(embedded_chunks)
            store.save_index()

            st.session_state["total_chunks"] = len(store.metadata)

            if uploaded_file.name not in st.session_state["uploaded_files"]:
                st.session_state["uploaded_files"].append(uploaded_file.name)

            st.session_state["documents"] = len(
                st.session_state["uploaded_files"]
            )

            st.session_state["last_file"] = uploaded_file.name

            st.session_state["pdf_text"] = text

            total_words = len(text.split())
            total_characters = len(text)

            file_size = round(
                uploaded_file.size / (1024 * 1024),
                2
            )

            progress.progress(
                (index + 1) / len(uploaded_files)
            )

            time.sleep(0.3)

            st.success(
                f"🎉 {uploaded_file.name} uploaded and indexed successfully!"
            )

            st.subheader("📑 Document Information")

            c1, c2 = st.columns(2)

            with c1:

                st.metric("📄 Pages", total_pages)
                st.metric("📝 Words", total_words)
                st.metric("📦 Size", f"{file_size} MB")

            with c2:

                st.metric("🔤 Characters", total_characters)
                st.metric("🧩 Chunks", len(embedded_chunks))
                st.metric("🟢 Status", "Indexed")

            st.info(
                f"🕒 Uploaded at: {datetime.now().strftime('%d-%m-%Y %I:%M %p')}"
            )

            with st.expander("📖 View Extracted Text"):

                st.text_area(
                    "",
                    text,
                    height=250
                )

            st.divider()

        status.success("🎉 All documents processed successfully!")

    # ---------------- Clear Uploaded Documents ---------------- #

    if st.button(
        "🗑 Clear Uploaded Documents",
        use_container_width=True,
        type="primary"
    ):

        clear_uploaded_documents()

        st.success(
            "✅ All uploaded documents have been removed."
        )

        st.rerun()

    # ---------------- Upload Summary ---------------- #
        st.markdown("## 📊 Upload Summary")
        st.caption("Current upload status")

    col1, col2, col3 = st.columns(3)

    with col1:

        st.metric(
            "Documents",
            len([
                f
                for f in os.listdir(upload_folder)
                if f.endswith(".pdf")
            ])
        )

    with col2:

        st.metric(
            "Last File",
            st.session_state.get(
                "last_file",
                "None"
            )
        )

    with col3:

        st.metric(
            "System",
            "Ready"
        )

    st.divider()

    # ---------------- Uploaded Documents ---------------- #

    st.markdown("## 📂 Uploaded Documents")
    st.caption("Manage uploaded PDF documents")

    files = sorted([

        file

        for file in os.listdir(upload_folder)

        if file.endswith(".pdf")

    ])

    if len(files) == 0:

        st.info(
            "📂 No uploaded documents yet.\n\n"
            "Upload your first PDF to begin semantic searching."
        )

    else:

        for file in files:

            file_path = os.path.join(
                upload_folder,
                file
            )

            file_size = round(
                os.path.getsize(file_path) / (1024 * 1024),
                2
            )

            with st.container():

                st.markdown("---")

                col1, col2 = st.columns([6, 1])

                with col1:

                    st.markdown(
                        f"### 📄 {file}"
                    )

                    st.write(
                        f"📦 **Size:** {file_size} MB"
                    )

                    st.write(
                        "📑 **Type:** PDF Document"
                    )

                    if file == st.session_state.get("last_file"):

                        st.success(
                            "⭐ Last Uploaded File"
                        )

                with col2:

                    st.write("")
                    st.write("")

                    if st.button(
                        "🗑 Delete",
                        key=f"delete_{file}",
                        use_container_width=True
                    ):

                        os.remove(file_path)

                        rebuild_index()

                        if file in st.session_state["uploaded_files"]:

                            st.session_state["uploaded_files"].remove(file)

                        st.session_state["documents"] = len(
                            st.session_state["uploaded_files"]
                        )

                        if st.session_state["last_file"] == file:

                            if st.session_state["uploaded_files"]:

                                st.session_state["last_file"] = (
                                    st.session_state["uploaded_files"][-1]
                                )

                            else:

                                st.session_state["last_file"] = None

                        st.success(
                            f"✅ {file} deleted successfully."
                        )

                        st.rerun()
                        
            st.markdown("---")

    st.success(
        "🚀 Documents are indexed and ready for semantic search."
    )

    st.caption(
        "💡 Tip: Use '🗑 Clear Uploaded Documents' to remove all uploaded PDFs and rebuild your knowledge base from scratch."
    )