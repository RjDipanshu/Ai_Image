# 🎨 AI Image Studio

A premium, modern web application built using **Streamlit** and **Pollinations AI** that allows users to generate stunning, high-quality artwork directly from text prompts. With built-in art styles, dimension customization, and advanced enhancement options, it serves as a powerful studio for digital creativity.

---

## 🌟 Features

- **🎨 Multi-Style Canvas**: Choose from diverse styles including *Photorealistic, Anime, Cinematic, Digital Art, Cyberpunk, Fantasy, and 3D Render*.
- **📏 Custom Dimensions**: Fine-tune the width and height of the generated canvas.
- **✨ Magic Enhance**: Automatically injects professional keywords (`masterpiece`, `ultra-detailed`, `8k`, `cinematic lighting`, etc.) into your prompt for maximum quality.
- **🎲 Surprise Me**: Staves off writer's block with a random generator of highly creative prompt ideas.
- **⬇️ Instant Downloads**: Built-in download handler to immediately save your artwork as a PNG file.
- **🌌 Premium Dark Mode UI**: Custom-styled Streamlit interface featuring glassmorphism cards, glowing buttons, and rich visual styling.

---

## 📸 Visual Previews

### 🖼️ Frontend Screenshot
![AI Image Studio Interface](assets/frontend_screenshot.png)

### 🎥 Working Demo (15-30s Screen Recording)
![AI Image Studio Demo](assets/working_demo.webp)

---

## ⚙️ How It Works

1. **User Input**: The user enters a descriptive text prompt and selects the desired style and dimensions in the sidebar.
2. **Magic Enhancement**: If enabled, the prompt is enhanced with professional-grade photography/art keywords.
3. **API Integration**: The application constructs an encoded URL requesting the image from the **Pollinations AI** image generation service.
4. **Rendering**: The image is retrieved asynchronously as bytes, parsed using `Pillow`, displayed in the browser, and made available for direct download.

---

## 🚀 Setup & Installation

### Prerequisites
Make sure you have **Python 3.8+** installed on your system.

### 1. Clone the Repository
```bash
git clone <repository-url>
cd Ai_Image
```

### 2. Install Dependencies
Install the required Python libraries using `pip`:
```bash
pip install streamlit requests Pillow
```

### 3. Run the Application
Launch the Streamlit server:
```bash
streamlit run image.py
```

The application will launch and open in your default browser at `http://localhost:8501`.

---

## 📁 Project Structure

```
├── .streamlit/
│   └── config.toml          # Custom theme settings (colors & typography)
├── assets/
│   ├── frontend_screenshot.png
│   └── working_demo.webp    # 15-30 second screen recording of the app in action
├── gallery/                 # Saved images/gallery workspace
├── image.py                 # Core Streamlit application code
└── README.md                # Project documentation
```

---

*Created with ❤️ for the AI Image Studio Assignment.*
