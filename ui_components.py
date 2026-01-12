"""
UI Components for the Image Analysis application
"""

import streamlit as st
import numpy as np
from PIL import Image
from typing import Tuple
from constants import MIN_CROP_SIZE, MATRIX_DISPLAY_SIZE
from image_utils import (
    create_default_image, 
    load_image, 
    crop_image,
    scale_image_brightness,
    add_gaussian_noise
)


def render_header():
    """Render application header"""
    st.markdown(
        '<div class="main-header">🖼️ Image Representation & Analysis: From Matrix to Visual</div>', 
        unsafe_allow_html=True
    )
    
    st.markdown("""
    <div class="info-box">
        <strong>Educational Objective:</strong> This application demonstrates that digital images are 
        fundamentally 2D matrices where each pixel value represents brightness/amplitude at position (x,y).
        Explore how mathematical operations on these matrices affect the visual representation.
    </div>
    """, unsafe_allow_html=True)


def render_sidebar_upload() -> Tuple[Image.Image, np.ndarray]:
    """
    Render sidebar upload section and return loaded image
    
    Returns:
        Tuple of (PIL Image, numpy array)
    """
    st.sidebar.title("📁 Image Upload & Controls")
    st.sidebar.markdown("---")
    
    # Image upload
    uploaded_file = st.sidebar.file_uploader(
        "Upload an Image",
        type=["png", "jpg", "jpeg"],
        help="Upload a PNG or JPG image to analyze"
    )
    
    # Load image or use default
    if uploaded_file is not None:
        image = load_image(uploaded_file)
        if image is None:
            st.error("Failed to load image. Using default image.")
            image = create_default_image()
    else:
        st.sidebar.info("ℹ️ No image uploaded. Using default gradient image.")
        image = create_default_image()
    
    # Convert to numpy array for processing
    image_array = np.array(image)
    
    st.sidebar.markdown("---")
    st.sidebar.markdown("### 🎛️ Processing Parameters")
    
    return image, image_array


def render_section_1_image_as_matrix(image: Image.Image, image_array: np.ndarray):
    """
    Render Section 1: Image as a Matrix
    
    Args:
        image: PIL Image object
        image_array: Image as numpy array
    """
    st.markdown(
        '<div class="section-header">📊 Section 1: Image as a Matrix</div>', 
        unsafe_allow_html=True
    )
    
    st.markdown("""
    **Concept:** Digital images are 2D arrays where **f(x,y)** represents the amplitude/brightness 
    at position (x,y). Each pixel is a numerical value stored in a matrix.
    """)
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.image(image, caption="Original Image", width="stretch")
    
    with col2:
        st.markdown("### 📋 Image Metadata")
        
        height, width, channels = image_array.shape
        
        metadata_info = f"""
        - **Dimensions:** {height} × {width} pixels
        - **Height:** {height} pixels
        - **Width:** {width} pixels
        - **Color Channels:** {channels} (RGB)
        - **Data Type:** {image_array.dtype}
        - **Shape:** {image_array.shape}
        - **Total Pixels:** {height * width:,}
        - **Total Values:** {image_array.size:,}
        - **Memory Size:** {image_array.nbytes / 1024:.2f} KB
        """
        
        st.markdown(metadata_info)
        
        st.markdown("### 🔢 Mathematical Representation")
        st.latex(r"f(x,y) = \text{Amplitude/Brightness at position } (x,y)")
        st.markdown(f"Where: $x \in [0, {width-1}]$ and $y \in [0, {height-1}]$")


def display_matrix_values(cropped_array: np.ndarray):
    """
    Display matrix values for RGB channels
    
    Args:
        cropped_array: Cropped image array
    """
    st.markdown("### 🔢 Matrix Values (First 5×5 pixels)")
    
    display_size = min(MATRIX_DISPLAY_SIZE, cropped_array.shape[0], cropped_array.shape[1])
    
    if display_size > 0:
        # Red channel
        st.markdown("**Red Channel:**")
        red_channel = cropped_array[:display_size, :display_size, 0]
        st.dataframe(red_channel, width="stretch")
        
        # Green channel
        st.markdown("**Green Channel:**")
        green_channel = cropped_array[:display_size, :display_size, 1]
        st.dataframe(green_channel, width="stretch")
        
        # Blue channel
        st.markdown("**Blue Channel:**")
        blue_channel = cropped_array[:display_size, :display_size, 2]
        st.dataframe(blue_channel, width="stretch")
        
        st.info("💡 These are the actual numerical values stored in the image matrix!")
    else:
        st.warning("Crop region too small to display matrix values")


def render_section_2_cropping(image_array: np.ndarray):
    """
    Render Section 2: Cropping (Matrix Slicing)
    
    Args:
        image_array: Image as numpy array
    """
    st.markdown(
        '<div class="section-header">✂️ Section 2: Cropping (Matrix Slicing)</div>', 
        unsafe_allow_html=True
    )
    
    st.markdown("""
    **Concept:** Cropping is simply extracting a sub-matrix from the original image matrix. 
    This demonstrates that we can manipulate images using array indexing operations.
    """)
    
    # Cropping controls in sidebar
    st.sidebar.markdown("#### ✂️ Crop Parameters")
    
    max_height, max_width = image_array.shape[0], image_array.shape[1]
    
    col_crop1, col_crop2 = st.sidebar.columns(2)
    
    with col_crop1:
        start_y = st.slider("Start Y", 0, max_height - 50, 0, key="start_y")
        start_x = st.slider("Start X", 0, max_width - 50, 0, key="start_x")
    
    with col_crop2:
        end_y = st.slider("End Y", start_y + MIN_CROP_SIZE, max_height, 
                         min(start_y + 100, max_height), key="end_y")
        end_x = st.slider("End X", start_x + MIN_CROP_SIZE, max_width, 
                         min(start_x + 100, max_width), key="end_x")
    
    # Perform cropping
    cropped_array = crop_image(image_array, start_y, end_y, start_x, end_x)
    cropped_image = Image.fromarray(cropped_array)
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.image(cropped_image, 
                caption=f"Cropped Image [{start_y}:{end_y}, {start_x}:{end_x}]", 
                width="stretch")
        st.markdown(f"**Cropped Dimensions:** {cropped_array.shape[0]} × {cropped_array.shape[1]}")
    
    with col2:
        display_matrix_values(cropped_array)


def render_section_3_scaling(image: Image.Image, image_array: np.ndarray):
    """
    Render Section 3: Scaling & Brightness
    
    Args:
        image: PIL Image object
        image_array: Image as numpy array
    """
    st.markdown(
        '<div class="section-header">🔆 Section 3: Scaling & Brightness</div>', 
        unsafe_allow_html=True
    )
    
    st.markdown("""
    **Concept:** Multiplying the image matrix by a scalar changes the brightness. 
    This demonstrates linear operations on the matrix representation.
    """)
    
    st.markdown("### Mathematical Formula:")
    st.latex(r"I'(x,y) = A \cdot I(x,y)")
    st.markdown("Where **A** is the scaling factor (scalar multiplier)")
    
    # Scaling control in sidebar
    st.sidebar.markdown("#### 🔆 Brightness Scaling")
    scale_factor = st.sidebar.slider(
        "Multiply by Scalar (A)",
        min_value=0.1,
        max_value=3.0,
        value=1.0,
        step=0.1,
        help="Multiply image matrix values to adjust brightness"
    )
    
    # Apply scaling
    scaled_array = scale_image_brightness(image_array, scale_factor)
    scaled_image = Image.fromarray(scaled_array)
    
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.image(image, caption="Original Image", width="stretch")
        st.markdown(f"**Original Range:** [{image_array.min()}, {image_array.max()}]")
    
    with col2:
        st.image(scaled_image, caption=f"Scaled Image (× {scale_factor})", width="stretch")
        st.markdown(f"**Scaled Range (before clipping):** "
                   f"[{int(image_array.min() * scale_factor)}, {int(image_array.max() * scale_factor)}]")
        st.markdown(f"**After clipping to [0, 255]:** [{scaled_array.min()}, {scaled_array.max()}]")
    
    st.info("""
    💡 **Note:** Values are converted to float, multiplied, then clipped to [0, 255] using `np.clip()` 
    to handle overflow, and finally converted back to uint8 for display.
    """)


def render_section_4_noise(image: Image.Image, image_array: np.ndarray):
    """
    Render Section 4: Noise Addition
    
    Args:
        image: PIL Image object
        image_array: Image as numpy array
    """
    st.markdown(
        '<div class="section-header">📡 Section 4: Noise Addition</div>', 
        unsafe_allow_html=True
    )
    
    st.markdown("""
    **Concept:** Adding random noise to an image demonstrates that images are matrices that can be 
    modified through mathematical operations. Noise is another matrix added element-wise.
    """)
    
    st.markdown("### Mathematical Formula:")
    st.latex(r"I'(x,y) = I(x,y) + \text{Noise}(x,y)")
    st.markdown("Where **Noise(x,y)** is sampled from a Gaussian distribution: $\\mathcal{N}(0, \\sigma^2)$")
    
    # Noise controls in sidebar
    st.sidebar.markdown("#### 📡 Noise Parameters")
    add_noise = st.sidebar.checkbox("Add Gaussian Noise", value=False)
    
    noise_sigma = st.sidebar.slider(
        "Noise Intensity (σ)",
        min_value=0,
        max_value=100,
        value=25,
        step=5,
        help="Standard deviation of Gaussian noise",
        disabled=not add_noise
    )
    
    if add_noise:
        # Apply noise
        noisy_array = add_gaussian_noise(image_array, noise_sigma)
        noisy_image = Image.fromarray(noisy_array)
        
        col1, col2 = st.columns([1, 1])
        
        with col1:
            st.image(image, caption="Original Image", width="stretch")
        
        with col2:
            st.image(noisy_image, caption=f"Noisy Image (σ = {noise_sigma})", width="stretch")
        
        st.markdown("### 📊 Noise Statistics")
        col_stat1, col_stat2, col_stat3 = st.columns(3)
        
        with col_stat1:
            st.metric("Noise Mean (μ)", "0")
        with col_stat2:
            st.metric("Noise Std Dev (σ)", f"{noise_sigma}")
        with col_stat3:
            st.metric("Distribution", "Gaussian")
        
        st.info("""
        💡 **Process:** 
        1. Convert image to float32
        2. Generate random Gaussian noise: `np.random.normal(0, σ, shape)`
        3. Add noise to image matrix
        4. Clip values to [0, 255]
        5. Convert back to uint8
        """)
    else:
        st.info("☑️ Check 'Add Gaussian Noise' in the sidebar to see the effect of noise on the image matrix.")


def render_footer():
    """Render application footer"""
    st.markdown("---")
    st.markdown("""
    <div style="text-align: center; color: #666; padding: 2rem;">
        <strong>Image Representation & Analysis</strong><br>
        Educational Tool | Digital Images as Matrices | f(x,y) Functions<br>
        Built with Streamlit, NumPy, PIL, and Matplotlib
    </div>
    """, unsafe_allow_html=True)
