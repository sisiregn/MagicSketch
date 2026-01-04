/**
 * MagicSketch Frontend Logic
 * This script manages the user interface (UI) states, file uploads, 
 * and interactions with the Flask backend.
 */
document.addEventListener('DOMContentLoaded', () => {
    // --- UI Elements ---
    const uploadSection = document.getElementById('upload-section');
    const loadingSection = document.getElementById('loading-section');
    const resultSection = document.getElementById('result-section');

    const dropZone = document.getElementById('drop-zone');
    const fileInput = document.getElementById('file-input');
    const errorMsg = document.getElementById('error-msg');

    const originalImage = document.getElementById('original-image');
    const magicImage = document.getElementById('magic-image');
    const downloadBtn = document.getElementById('download-btn');
    const resetBtn = document.getElementById('reset-btn');

    // --- Drag and Drop Logic ---

    // Highlight drop zone when dragging over
    dropZone.addEventListener('dragover', (e) => {
        e.preventDefault();
        dropZone.classList.add('dragover');
    });

    // Remove highlight when leaving drop zone
    dropZone.addEventListener('dragleave', () => {
        dropZone.classList.remove('dragover');
    });

    // Process file when dropped
    dropZone.addEventListener('drop', (e) => {
        e.preventDefault();
        dropZone.classList.remove('dragover');
        if (e.dataTransfer.files.length > 0) {
            handleFile(e.dataTransfer.files[0]);
        }
    });

    // Process file when selected via button click
    fileInput.addEventListener('change', (e) => {
        if (e.target.files.length > 0) {
            handleFile(e.target.files[0]);
        }
    });

    /**
     * Validates the file and initializes the preview/upload process.
     * @param {File} file 
     */
    function handleFile(file) {
        // Simple type check to ensure we only process images
        if (!file.type.match('image.*')) {
            errorMsg.textContent = "Please upload a picture (JPG or PNG)!";
            return;
        }
        errorMsg.textContent = "";

        // Create a local preview of the uploaded drawing immediately
        const reader = new FileReader();
        reader.onload = (e) => {
            originalImage.src = e.target.result;
        };
        reader.readAsDataURL(file);

        // Start the server-side magic
        uploadImage(file);
    }

    /**
     * Sends the image file to the Flask backend and handles the response.
     * @param {File} file 
     */
    async function uploadImage(file) {
        // Step 1: Switch to Loading State (Magic Wand Animation)
        uploadSection.classList.add('hidden');
        loadingSection.classList.remove('hidden');

        const formData = new FormData();
        formData.append('image', file);

        try {
            // Step 2: POST the image to the /transform endpoint
            const response = await fetch('/transform', {
                method: 'POST',
                body: formData
            });

            // Handle server-side errors (e.g., API issues)
            if (!response.ok) {
                const err = await response.json();
                throw new Error(err.error || "Magic spell failed!");
            }

            // Step 3: Process the returned binary image data
            const blob = await response.blob();
            const imageUrl = URL.createObjectURL(blob);

            // Step 4: Update the Result View with the generated "magic" image
            magicImage.src = imageUrl;
            downloadBtn.href = imageUrl;

            // Step 5: Switch to Result State
            loadingSection.classList.add('hidden');
            resultSection.classList.remove('hidden');

        } catch (error) {
            // Handle network or processing errors
            console.error(error);
            errorMsg.textContent = "Oops! The magic fizzled out: " + error.message;
            loadingSection.classList.add('hidden');
            uploadSection.classList.remove('hidden');
        }
    }

    /**
     * Resets the app to the initial upload state.
     */
    resetBtn.addEventListener('click', () => {
        // Clear all previews and inputs
        fileInput.value = '';
        magicImage.src = '';
        originalImage.src = '';
        errorMsg.textContent = '';

        // Switch UI back to upload view
        resultSection.classList.add('hidden');
        uploadSection.classList.remove('hidden');
    });
});
