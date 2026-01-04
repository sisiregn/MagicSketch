"""
MagicSketch AI Service
======================
This module interacts with the Google Gemini API to transform 
user drawings into high-quality 3D renders.
"""

from google import genai
from google.genai import types
from PIL import Image
import os

def transform_sketch_to_reality(image_path):
    """
    Transforms a sketch into a photorealistic 3D rendered character.
    
    Args:
        image_path (str): The local path to the sketch image file (JPG/PNG).
        
    Returns:
        bytes: The binary data of the generated PNG image, or None if failed.
        
    Raises:
        ValueError: If the GOOGLE_API_KEY is missing.
        Exception: If the API call or image processing fails.
    """
    # 1. Authentication: Retrieve the API key from environment variables
    api_key = os.environ.get("GOOGLE_API_KEY")
    if not api_key:
        raise ValueError("GOOGLE_API_KEY environment variable not found. Please check your .env file.")

    # 2. Connection: Initialize the Google GenAI Client
    client = genai.Client(api_key=api_key)

    try:
        # 3. Preparation: Load the sketch image for the multimodal prompt
        image = Image.open(image_path)
        
        # 4. Prompt Engineering: Define the transformation logic
        # We instruct the model to act as a concept artist and improve the sketch's fidelity
        # while keeping the core pose and colors.
        prompt = (
            "You are an expert concept artist. "
            "Transform this child's sketch into a photorealistic, 3D Pixar-style character render. "
            "Interpret the intent of the drawing (limbs, head, face) and render it with high-quality textures like fur, fabric, or plastic. "
            "Place the character in a soft, magical, blurred background suitable for the subject. "
            "Maintain the pose and basic color scheme of the sketch, but massively improve the fidelity. "
            "Output ONLY the generated image."
        )

        # 5. Execution: Call the Gemini model (using the preview for multimodal generation)
        response = client.models.generate_content(
            model="gemini-3-pro-image-preview",
            contents=[prompt, image],
            config=types.GenerateContentConfig(
                response_modalities=['IMAGE']
            )
        )

        # 6. Response Extraction: The model returns a list of candidates, we need the image part
        if response.candidates:
            for part in response.candidates[0].content.parts:
                if part.inline_data:
                    # 'part.inline_data.data' contains the raw image bytes
                    return part.inline_data.data
        
        return None

    except Exception as e:
        # Logging errors for debugging (important for API-heavy code)
        print(f"Error calling Gemini API: {e}")
        raise e
