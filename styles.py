"""
Styling utilities for the Image Analysis application
"""

import streamlit as st
from constants import COLOR_PRIMARY, COLOR_SECONDARY, COLOR_TEXT_LIGHT


def apply_custom_styles():
    """Apply custom CSS styling to the application"""
    st.markdown(f"""
        <style>
        .main-header {{
            font-size: 2.5rem;
            font-weight: bold;
            color: {COLOR_PRIMARY};
            text-align: center;
            margin-bottom: 1rem;
        }}
        .section-header {{
            font-size: 1.8rem;
            font-weight: bold;
            color: {COLOR_SECONDARY};
            margin-top: 2rem;
            margin-bottom: 1rem;
            border-bottom: 2px solid {COLOR_SECONDARY};
            padding-bottom: 0.5rem;
        }}
        .info-box {{
            background-color: rgba(31, 119, 180, 0.15);
            padding: 1rem;
            border-radius: 0.5rem;
            border-left: 4px solid {COLOR_PRIMARY};
            margin: 1rem 0;
            color: {COLOR_TEXT_LIGHT};
        }}
        .info-box strong {{
            color: {COLOR_PRIMARY};
        }}
        </style>
    """, unsafe_allow_html=True)
