"""
analytics.py

Stores and returns search analytics.
"""

import streamlit as st
from datetime import datetime


def initialize():

    if "analytics" not in st.session_state:

        st.session_state["analytics"] = {

            "total_searches": 0,
            "documents": {},
            "pages": {},
            "similarities": [],
            "last_search": None,
            "recent_searches": []
        }


def add_search(question, results):

    initialize()

    analytics = st.session_state["analytics"]

    analytics["total_searches"] += 1

    analytics["last_search"] = datetime.now().strftime(
        "%d-%m-%Y %I:%M %p"
    )

    analytics["recent_searches"].insert(
        0,
        question
    )

    analytics["recent_searches"] = analytics["recent_searches"][:5]

    for result in results:

        # -----------------------------
        # Uploaded PDF
        # -----------------------------
        if result.get("source") == "Uploaded PDF":

            doc = result["file_name"]

            page = f"{doc} - Page {result['page']}"

        # -----------------------------
        # Research Dataset
        # -----------------------------
        else:

            doc = result["title"]

            page = result["title"]

        analytics["documents"][doc] = (

            analytics["documents"].get(doc, 0) + 1

        )

        analytics["pages"][page] = (

            analytics["pages"].get(page, 0) + 1

        )

        analytics["similarities"].append(

            result["similarity"]

        )


def get_statistics():

    initialize()

    analytics = st.session_state["analytics"]

    if analytics["documents"]:

        top_document = max(

            analytics["documents"],

            key=analytics["documents"].get

        )

    else:

        top_document = "None"

    if analytics["pages"]:

        top_page = max(

            analytics["pages"],

            key=analytics["pages"].get

        )

    else:

        top_page = "None"

    if analytics["similarities"]:

        average_similarity = round(

            sum(analytics["similarities"])

            /

            len(analytics["similarities"]),

            2

        )

    else:

        average_similarity = 0

    return {

        "total_searches": analytics["total_searches"],

        "top_document": top_document,

        "top_page": top_page,

        "average_similarity": average_similarity,

        "last_search": analytics["last_search"],

        "recent_searches": analytics["recent_searches"]

    }