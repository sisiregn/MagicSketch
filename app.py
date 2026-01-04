"""
MagicSketch Web Application
===========================
This Flask application serves as the backend for MagicSketch.
It handles:
1. Serving the main user interface.
2. Receiving sketch uploads from the frontend.
3. Invoking the Gemini-powered AI service to transform sketches.
4. Returning the generated photorealistic images to the client.
"""

import os
import secrets
import io
from flask import Flask, render_template, request, send_file, jsonify
from dotenv import load_dotenv
from ai_service import transform_sketch_to_reality

# Load environment variables from .env file (e.g., Google API Key)
load_dotenv()

# Initialize the Flask application
app = Flask(__name__)

# A secret key is required for secure session management and CSRF protection.
# We generate a random hex string for each application instance.
app.secret_key = secrets.token_hex(16)

# Directory to temporarily store uploaded images before processing.
UPLOAD_FOLDER = 'uploads'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@app.route('/')
def home():
    """
    Renders the main MagicSketch interface.
    """
    return render_template('index.html')

@app.route('/transform', methods=['POST'])
def transform():
    """
    API Endpunkt: Transforms a sketch image into a photorealistic render.
    Expects a Multipart Form-Data 'image' file.
    """
    # 1. Validation: Check if the request contains an image part
    if 'image' not in request.files:
        return jsonify({'error': 'No image uploaded'}), 400
    
    file = request.files['image']
    
    # 2. Validation: Ensure a filename exists
    if file.filename == '':
        return jsonify({'error': 'No selected file'}), 400

    try:
        # 3. Temporary storage: Save the uploaded file to disk for the AI service
        temp_path = os.path.join(UPLOAD_FOLDER, file.filename)
        file.save(temp_path)

        # 4. AI Processing: Call the Gemini-based transformation service
        generated_image_bytes = transform_sketch_to_reality(temp_path)

        # 5. Cleanup: Remove the temporary uploaded file immediately
        if os.path.exists(temp_path):
            os.remove(temp_path)

        # 6. Response: Return the generated image or an error
        if generated_image_bytes:
            # Wrap bytes in a file-like object for Flask's send_file
            return send_file(
                io.BytesIO(generated_image_bytes),
                mimetype='image/png',
                as_attachment=False,
                download_name='magic_result.png'
            )
        else:
            return jsonify({'error': 'The magic fizzled out (AI produced no image)'}), 500

    except Exception as e:
        # Catch any unexpected errors during processing
        return jsonify({'error': f"Internal Magic Error: {str(e)}"}), 500

if __name__ == '__main__':
    # Start the development server
    app.run(debug=True, port=5000)
