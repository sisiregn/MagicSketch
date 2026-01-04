# MagicSketch ✨🪄

![MagicSketch Application Demo](assets/sample-screenshot.png)

**MagicSketch** is a playful web application that turns hand-drawn sketches into photorealistic, 3D Pixar-style rendered characters using the power of **Google Gemini 3**.

Designed with children in mind, it provides a magical experience where a simple drawing transforms into a high-fidelity masterpiece in seconds.

---

## 🚀 Features

- **Drag & Drop Upload**: Easily upload sketches by dragging them onto the canvas.
- **Multimodal AI Magic**: Leverages Google's latest Gemini 3 model to interpret and render sketches.
- **Side-by-Side Comparison**: View the original drawing next to its magical transformation.
- **Bouncy, Playful UI**: A design system optimized for kids, featuring soft colors and smooth animations.
- **Downloadable Results**: Save your magic creations as high-quality PNGs.

## 🛠️ Tech Stack

- **Backend**: Python, [Flask](https://flask.palletsprojects.com/)
- **AI Engine**: [Google Generative AI (Gemini 3)](https://ai.google.dev/)
- **Frontend**: Vanilla JavaScript (ES6+), CSS3 (Flexbox/Animations), Semantic HTML5
- **Image Processing**: PIL (Pillow)

---

## ⚙️ Installation & Setup

### 1. Prerequisites
- Python 3.9+
- A Google Gemini API Key. Get one at [Google AI Studio](https://aistudio.google.com/).

### 2. Clone the Repository
```bash
git clone https://github.com/your-username/MagicSketch.git
cd MagicSketch
```

### 3. Install Dependencies
```bash
pip install -r requirements.txt
```

### 4. Configure Environment
Create a `.env` file in the root directory and add your API key:
```env
GOOGLE_API_KEY=your_actual_api_key_here
```

### 5. Run the Application
```bash
python app.py
```
Visit `http://127.0.0.1:5000` in your browser to start the magic!

---

## 📂 Project Structure

```text
MagicSketch/
├── app.py              # Main Flask server & route handling
├── ai_service.py       # Integration with Gemini AI
├── assets/             # Project documentation assets (screenshots, etc.)
│   └── sample-screenshot.png
├── static/
│   ├── script.js       # Frontend UI logic & API calls
│   └── style.css       # Playful design & animations
├── templates/
│   └── index.html      # Main application interface
├── uploads/            # Temporary storage for processing
├── requirements.txt    # Python dependencies
└── .env                # Secret API keys (not for version control)
```

---

## 🎨 Design Philosophy

MagicSketch uses a **"Soft & Bouncy"** design system. 
- **Colors**: A pastel palette of light pinks and blues.
- **Typography**: Uses *Varela Round* for a friendly, approachable look.
- **Interactions**: Subtle micro-animations (like the waving magic wand) provide visual feedback during processing.

---

## 📄 License

This project is open-source and available under the [MIT License](LICENSE).

---

*Made with ✨ and AI.*
