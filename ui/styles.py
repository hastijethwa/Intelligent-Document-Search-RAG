import streamlit as st


def load_styles():

    st.markdown(
        """
        <style>

        /* Main App */

        .block-container{
            padding-top:2rem;
            padding-bottom:2rem;
            padding-left:3rem;
            padding-right:3rem;
        }

        /* Headings */

        h1{
            font-weight:700;
        }

        h2{
            font-weight:600;
        }

        h3{
            font-weight:600;
        }
        
        /* Success */

        div[data-testid="stAlert"]{

            border-radius:12px;

        }

        /* Metric Cards */

        div[data-testid="metric-container"]{

            border:1px solid #E5E7EB;

            border-radius:12px;

            padding:12px;

            background:transparent;

            box-shadow:0px 2px 6px rgba(0,0,0,0.05);

        }

        /* Buttons */

        .stButton>button{

            border-radius:10px;

            font-weight:600;

        }

        /* Download Buttons */

        .stDownloadButton>button{

            border-radius:10px;

            font-weight:600;

        }

        /* Expander */

        .streamlit-expanderHeader{

            font-weight:bold;

        }

        /* Divider spacing */

        hr{

            margin-top:25px;

            margin-bottom:25px;

        }

        </style>
        """,
        unsafe_allow_html=True
    )