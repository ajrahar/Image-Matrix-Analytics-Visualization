"""
Image Representation & Analysis: From Matrix to Visual
A Streamlit educational tool demonstrating that Digital Images are Matrices (f(x,y) functions)

Author: Senior Python Developer & Data Scientist
Libraries: streamlit, numpy, PIL, matplotlib
"""

import streamlit as st
from constants import APP_TITLE, APP_ICON, PAGE_LAYOUT
from styles import apply_custom_styles
from ui_components import (
    render_header,
    render_sidebar_upload,
    render_section_1_image_as_matrix,
    render_section_2_cropping,
    render_section_3_scaling,
    render_section_4_noise,
    render_footer
)


def main():
    """Main application entry point"""
    # Page configuration
    st.set_page_config(
        page_title=APP_TITLE,
        page_icon=APP_ICON,
        layout=PAGE_LAYOUT,
        initial_sidebar_state="expanded"
    )
    
    # Apply custom styling
    apply_custom_styles()
    
    # Render header
    render_header()
    
    # Sidebar: Upload & Controls
    image, image_array = render_sidebar_upload()
    
    # Section 1: Image as a Matrix
    render_section_1_image_as_matrix(image, image_array)
    
    # Section 2: Cropping
    render_section_2_cropping(image_array)
    
    # Section 3: Scaling & Brightness
    render_section_3_scaling(image, image_array)
    
    # Section 4: Noise Addition
    render_section_4_noise(image, image_array)
    
    # Footer
    render_footer()


if __name__ == "__main__":
    main()
