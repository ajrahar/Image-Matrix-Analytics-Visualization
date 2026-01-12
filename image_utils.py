"""
Image processing utilities for the Image Analysis application
"""

import numpy as np
from PIL import Image
from typing import Optional
from constants import DEFAULT_IMAGE_WIDTH, DEFAULT_IMAGE_HEIGHT


def create_default_image() -> Image.Image:
    """
    Create a default gradient image for demonstration
    
    Returns:
        PIL Image with gradient pattern
    """
    image = np.zeros((DEFAULT_IMAGE_HEIGHT, DEFAULT_IMAGE_WIDTH, 3), dtype=np.uint8)
    
    # Create RGB gradient pattern
    for i in range(DEFAULT_IMAGE_HEIGHT):
        for j in range(DEFAULT_IMAGE_WIDTH):
            image[i, j] = [
                int(255 * i / DEFAULT_IMAGE_HEIGHT),  # Red channel
                int(255 * j / DEFAULT_IMAGE_WIDTH),   # Green channel
                128                                    # Blue channel
            ]
    
    return Image.fromarray(image)


def load_image(uploaded_file) -> Optional[Image.Image]:
    """
    Load and convert uploaded image to RGB
    
    Args:
        uploaded_file: Streamlit uploaded file object
        
    Returns:
        PIL Image in RGB mode or None if error
    """
    try:
        image = Image.open(uploaded_file)
        if image.mode != 'RGB':
            image = image.convert('RGB')
        return image
    except Exception as e:
        from streamlit import error
        error(f"Error loading image: {e}")
        return None


def scale_image_brightness(image_array: np.ndarray, scalar: float) -> np.ndarray:
    """
    Scale image brightness by multiplying matrix values
    Formula: I'(x,y) = A * I(x,y)
    
    Args:
        image_array: Input image as numpy array
        scalar: Scaling factor
        
    Returns:
        Scaled image array (uint8)
    """
    # Convert to float for calculations
    scaled_image = image_array.astype(np.float32)
    
    # Multiply by scalar
    scaled_image = scaled_image * scalar
    
    # Clip values to valid range [0, 255] to handle overflow
    scaled_image = np.clip(scaled_image, 0, 255)
    
    # Convert back to uint8
    return scaled_image.astype(np.uint8)


def add_gaussian_noise(image_array: np.ndarray, sigma: float) -> np.ndarray:
    """
    Add Gaussian noise to image
    Formula: I'(x,y) = I(x,y) + Noise(x,y)
    
    Args:
        image_array: Input image as numpy array
        sigma: Standard deviation of Gaussian noise
        
    Returns:
        Noisy image array (uint8)
    """
    # Convert to float for calculations
    noisy_image = image_array.astype(np.float32)
    
    # Generate Gaussian noise with mean=0 and std=sigma
    noise = np.random.normal(0, sigma, image_array.shape)
    
    # Add noise to image
    noisy_image = noisy_image + noise
    
    # Clip values to valid range [0, 255]
    noisy_image = np.clip(noisy_image, 0, 255)
    
    # Convert back to uint8
    return noisy_image.astype(np.uint8)


def crop_image(image_array: np.ndarray, start_y: int, end_y: int, 
               start_x: int, end_x: int) -> np.ndarray:
    """
    Crop image using array slicing
    
    Args:
        image_array: Input image as numpy array
        start_y, end_y: Y-axis crop boundaries
        start_x, end_x: X-axis crop boundaries
        
    Returns:
        Cropped image array
    """
    return image_array[start_y:end_y, start_x:end_x]
