import os
import fitz
import streamlit as st


def show_pdf(file_name, page_number):
    """
    Display a PDF page with Previous/Next navigation.
    """

    upload_folder = "data/uploaded_documents"

    pdf_path = os.path.join(
        upload_folder,
        file_name
    )

    if not os.path.exists(pdf_path):
        st.error("PDF file not found.")
        return

    pdf = fitz.open(pdf_path)

    total_pages = len(pdf)

    if "viewer_page" not in st.session_state:
        st.session_state.viewer_page = page_number

    col1, col2, col3 = st.columns([1, 2, 1])

    with col1:

        if st.button("⬅ Previous"):

            if st.session_state.viewer_page > 1:
                st.session_state.viewer_page -= 1

    with col2:

        st.markdown(
            f"### 📄 Page {st.session_state.viewer_page} of {total_pages}"
        )

    with col3:

        if st.button("Next ➡"):

            if st.session_state.viewer_page < total_pages:
                st.session_state.viewer_page += 1

    page = pdf.load_page(
        st.session_state.viewer_page - 1
    )

    pix = page.get_pixmap(matrix=fitz.Matrix(2, 2))

    image = pix.tobytes("png")

    st.image(
        image,
        use_container_width=True
    )

    pdf.close()