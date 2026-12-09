import os
import shutil

import streamlit as st

from config import (
    UPLOAD_DIR,
    VECTOR_DB_DIR
)


def clear_uploaded_documents():
    """
    Deletes uploaded PDFs, processed data,
    FAISS index and metadata.
    """

    # -------------------------
    # Uploaded PDFs
    # -------------------------

    if os.path.exists(UPLOAD_DIR):

        shutil.rmtree(UPLOAD_DIR)

    os.makedirs(
        UPLOAD_DIR,
        exist_ok=True
    )

    # -------------------------
    # Vector Database
    # -------------------------

    if os.path.exists(VECTOR_DB_DIR):

        shutil.rmtree(VECTOR_DB_DIR)

    os.makedirs(
        VECTOR_DB_DIR,
        exist_ok=True
    )

    # -------------------------
    # Reset Session
    # -------------------------

    st.session_state["uploaded_files"] = []

    st.session_state["last_file"] = None