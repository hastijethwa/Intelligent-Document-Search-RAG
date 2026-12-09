import streamlit as st


def history():

    st.title("🕒 Chat History")

    st.write("View all previously asked questions.")

    st.divider()

    if "history" not in st.session_state:

        st.session_state["history"] = []

    history = st.session_state["history"]

    if len(history) == 0:

        st.info("No chat history available.")

        return

    for i, item in enumerate(reversed(history), start=1):

        with st.expander(f"Question {i}"):

            st.write(f"**❓ Question:** {item['question']}")

            st.write(f"**📄 Document:** {item['document']}")

            st.write("**🤖 Answer:**")

            st.success(item["answer"])

    st.divider()

    if st.button("🗑 Clear History"):

        st.session_state["history"] = []

        st.success("History Cleared Successfully!")

        st.rerun()
    