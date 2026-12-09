import streamlit as st
import time

from utils.analytics import add_search
from utils.pdf_export import create_pdf
from utils.retriever import Retriever
from utils.highlighter import highlight_text


def chat():

    st.title("💬 Chat with Documents")

    st.write(
        "Ask questions about your uploaded PDF documents "
        "or the Research Dataset."
    )

    st.divider()

    # -----------------------------------
    # Document Selection
    # -----------------------------------

    uploaded_files = ["All Documents"]

    if "uploaded_files" in st.session_state:

        uploaded_files.extend(
            st.session_state["uploaded_files"]
        )

    selected_file = st.selectbox(
        "📂 Search In",
        uploaded_files
    )

    # -----------------------------------
    # Filters
    # -----------------------------------

    st.divider()

    minimum_similarity = st.slider(
        "Minimum Similarity (%)",
        min_value=30,
        max_value=100,
        value=30,
        step=5
    )

    top_results = st.selectbox(
        "📑 Number of Results",
        [1, 2, 3, 5, 10],
        index=2
    )

    page_filter = st.text_input(
        "📄 Page Number (Optional)",
        placeholder="Example: 5"
    )

    st.divider()

    # -----------------------------------
    # Question
    # -----------------------------------

    question = st.text_input(
        "Enter your question",
        placeholder="Example: What is Machine Learning?"
    )

    ask = st.button(
        "🚀 Ask",
        use_container_width=True
    )

    if ask:

        # -----------------------------------
        # Validate Question
        # -----------------------------------

        if question.strip() == "":

            st.warning(
                "Please enter a question."
            )

            return

        # -----------------------------------
        # Page Number
        # -----------------------------------

        page = None

        if page_filter.strip():

            try:

                page = int(page_filter)

            except ValueError:

                st.warning(
                    "Page number must be numeric."
                )

                return

        try:

            start_time = time.time()

            # -----------------------------------
            # Loading Animation
            # -----------------------------------

            progress = st.progress(0)

            status = st.empty()

            status.info(
                "🧠 Generating query embedding..."
            )

            progress.progress(20)

            time.sleep(0.3)

            status.info(
                "📄 Searching uploaded documents..."
            )

            progress.progress(45)

            time.sleep(0.3)

            # -----------------------------------
            # Search Research Dataset only when
            # "All Documents" is selected
            # -----------------------------------

            if selected_file == "All Documents":

                status.info(
                    "📚 Searching research dataset..."
                )

            progress.progress(70)

            time.sleep(0.3)

            # -----------------------------------
            # Retrieve Results
            # -----------------------------------

            retriever = Retriever()

            # -----------------------------------
            # If a specific PDF is selected,
            # search only that PDF.
            #
            # If All Documents is selected,
            # search PDFs + Research Dataset.
            # -----------------------------------

            if selected_file == "All Documents":

                results = retriever.retrieve(

                    query=question,

                    top_k=top_results,

                    selected_file=selected_file,

                    minimum_similarity=minimum_similarity,

                    page_number=page
                )

            else:

                # Search only the selected PDF.
                # The Retriever itself normally
                # searches the dataset as well,
                # so we temporarily filter the
                # returned results to the selected PDF.

                results = retriever.retrieve(

                    query=question,

                    top_k=top_results,

                    selected_file=selected_file,

                    minimum_similarity=minimum_similarity,

                    page_number=page
                )

                results = [

                    result
                    for result in results

                    if (
                        result.get("source")
                        == "Uploaded PDF"
                    )

                ]

            # -----------------------------------
            # Ranking
            # -----------------------------------

            status.info(
                "⚡ Ranking most relevant results..."
            )

            progress.progress(90)

            time.sleep(0.3)

            status.success(
                "✅ Preparing final results..."
            )

            progress.progress(100)

            time.sleep(0.2)

            progress.empty()

            status.empty()

            search_time = round(
                time.time() - start_time,
                2
            )

            # -----------------------------------
            # No Results
            # -----------------------------------

            if len(results) == 0:

                st.error(
                    "❌ No sufficiently relevant results found."
                )

                st.info(
                    """
                    ### 💡 Try these suggestions

                    • 🔍 Rephrase your question

                    • 📝 Use more specific keywords

                    • 📂 Select **All Documents**

                    • 📄 Remove the page number filter

                    • 📚 Upload a document containing the required information

                    • 📊 Try a different question related to the document
                    """
                )

                return

            # -----------------------------------
            # Save Search Analytics
            # -----------------------------------

            add_search(
                question=question,
                results=results
            )

            # -----------------------------------
            # Search Success
            # -----------------------------------

            st.success(
                f"🎉 Found {len(results)} relevant result(s)"
            )

            st.info(
                f"⏱ Search completed in {search_time} seconds."
            )

            # -----------------------------------
            # Build Answer
            # -----------------------------------

            answer = ""

            for result in results:

                if result.get(
                    "source"
                ) == "Research Dataset":

                    answer += (

                        f"Title : "
                        f"{result['title']}\n\n"

                        f"Authors : "
                        f"{result['authors']}\n\n"

                        f"Category : "
                        f"{result['category']}\n\n"

                        f"{result['text']}\n\n"
                    )

                else:

                    answer += (

                        f"File : "
                        f"{result['file_name']}\n"

                        f"Page : "
                        f"{result['page']}\n\n"

                        f"{result['text']}\n\n"
                    )

            # -----------------------------------
            # Search History
            # -----------------------------------

            if "history" not in st.session_state:

                st.session_state["history"] = []

            st.session_state["history"].append({

                "question": question,

                "answer": answer,

                "document": selected_file

            })

            # -----------------------------------
            # Results Heading
            # -----------------------------------

            st.markdown(
                "## 📚 Search Results"
            )

            st.caption(
                "Most relevant matches for your query"
            )

            # ===================================
            # Display Results
            # ===================================

            for i, result in enumerate(results):

                with st.container():

                    st.markdown("---")

                    col1, col2 = st.columns(
                        [4, 1]
                    )

                    # -----------------------------------
                    # Research Dataset Result
                    # -----------------------------------

                    if result.get(
                        "source"
                    ) == "Research Dataset":

                        with col1:

                            st.markdown(
                                "### 📚 Research Dataset"
                            )

                            st.caption(
                                "Source: Kaggle Research Papers"
                            )

                            st.markdown(
                                f"**Title:** "
                                f"{result['title']}"
                            )

                            st.write(
                                f"👨‍🔬 **Authors:** "
                                f"{result['authors']}"
                            )

                            st.write(
                                f"🏷 **Category:** "
                                f"{result['category']}"
                            )

                    # -----------------------------------
                    # Uploaded PDF Result
                    # -----------------------------------

                    else:

                        with col1:

                            st.markdown(
                                "### 📄 Uploaded PDF"
                            )

                            st.caption(
                                "Source: User Uploaded Document"
                            )

                            st.markdown(
                                f"**File:** "
                                f"{result['file_name']}"
                            )

                            st.write(
                                f"📑 **Page:** "
                                f"{result['page']}"
                            )

                    # -----------------------------------
                    # Similarity Score
                    # -----------------------------------

                    with col2:

                        st.metric(
                            "Match",
                            f"{result['similarity']}%"
                        )

                    st.progress(
                        min(
                            1.0,
                            max(
                                0.0,
                                result["similarity"] / 100
                            )
                        )
                    )

                    # -----------------------------------
                    # Extracted Answer
                    # -----------------------------------

                    st.markdown(
                        "#### 📌 Extracted Answer"
                    )

                    highlighted = highlight_text(
                        result["text"],
                        question
                    )

                    st.markdown(
                        highlighted,
                        unsafe_allow_html=True
                    )

                    # -----------------------------------
                    # Save Result
                    # -----------------------------------

                    if result.get(
                        "source"
                    ) == "Research Dataset":

                        filename = (

                            result["title"]
                            .replace(
                                "/",
                                "_"
                            )
                            .replace(
                                "\\",
                                "_"
                            )
                        )

                    else:

                        filename = (

                            f"{result['file_name']}"
                            .replace(
                                "/",
                                "_"
                            )
                            .replace(
                                "\\",
                                "_"
                            )
                            .replace(
                                ".pdf",
                                ""
                            )
                        )

                    st.download_button(

                        label="📥 Save Result",

                        data=result["text"],

                        file_name=f"{filename}.txt",

                        mime="text/plain",

                        key=f"download_{i}",

                        use_container_width=True
                    )

            # ===================================
            # Download Search Results as PDF
            # ===================================

            st.divider()

            pdf = create_pdf(

                question=question,

                answer=answer,

                results=results
            )

            st.download_button(

                label="📥 Download Search Results as PDF",

                data=pdf,

                file_name="Search_Results.pdf",

                mime="application/pdf",

                use_container_width=True
            )

        except Exception as e:

            st.error(
                f"❌ {str(e)}"
            )