import streamlit as st
import requests
import urllib.parse
import io
import random
from PIL import Image

# -----------------------------
# PAGE CONFIG
# -----------------------------
st.set_page_config(
    page_title="AI Image Studio",
    page_icon="🎨",
    layout="wide",
    initial_sidebar_state="expanded"
)

# -----------------------------
# CUSTOM CSS
# -----------------------------
st.markdown("""
<style>

/* Background */
.stApp{
    background: linear-gradient(135deg,#0f172a,#1e293b,#111827);
    background-attachment: fixed;
}

/* Sidebar */
[data-testid="stSidebar"]{
    background: rgba(17,24,39,0.92);
    backdrop-filter: blur(20px);
    border-right:1px solid rgba(255,255,255,.08);
}

/* Main Text & Headings to ensure readability on dark background */
html, body, [class*="css"], .stApp, .stApp p, .stApp h1, .stApp h2, .stApp h3, .stApp h4, .stApp h5, .stApp h6, .stApp label, .stApp li, div[data-testid="stMarkdownContainer"] p, div[data-testid="stMarkdownContainer"] li {
    color: #f8fafc !important;
}

/* Buttons */
.stButton>button{
    width:100%;
    height:55px;
    border:none;
    border-radius:14px;
    background:linear-gradient(90deg,#7c3aed,#3b82f6);
    color:white;
    font-size:17px;
    font-weight:600;
    transition:0.3s;
}

.stButton>button:hover{
    transform:translateY(-2px);
    box-shadow:0 12px 30px rgba(59,130,246,.4);
}

/* Input Box */
input{
    background:#1f2937 !important;
    color:white !important;
    border-radius:12px !important;
}

/* Sliders */
[data-baseweb="slider"]{
    padding-top:15px;
}

/* Cards */
.card{
    background:rgba(255,255,255,.05);
    border-radius:20px;
    padding:25px;
    border:1px solid rgba(255,255,255,.08);
}



</style>
""", unsafe_allow_html=True)

# -----------------------------
# SIDEBAR
# -----------------------------
with st.sidebar:

    st.markdown("## ⚙️ Generation Settings")

    st.markdown("Customize your AI artwork")

    art_style = st.selectbox(
        "🎨 Art Style",
        [
            "Photorealistic",
            "Anime",
            "Cinematic",
            "Digital Art",
            "Cyberpunk",
            "Fantasy",
            "3D Render"
        ]
    )

    img_width = st.slider(
        "📏 Width",
        256,
        1280,
        768,
        step=64
    )

    img_height = st.slider(
        "📐 Height",
        256,
        1280,
        768,
        step=64
    )

    magic_enhance = st.checkbox(
        "✨ Magic Enhance"
    )

    st.markdown("---")

    st.info(
        """
        **Tips**

        • Describe the scene clearly.

        • Mention lighting.

        • Mention camera angle.

        • Add quality words for realistic images.
        """
    )

# -----------------------------
# SURPRISE PROMPTS
# -----------------------------
SURPRISE_PROMPTS = [

    "An astronaut riding a horse on Mars",

    "A cyberpunk street food vendor in neon Tokyo",

    "A dragon made of stained glass flying over a medieval castle",

    "An underwater library with glowing jellyfish",

    "A tiny wizard inside a snow globe",

    "Floating islands connected by waterfalls",

    "A futuristic city inside a giant tree"

]

# -----------------------------
# HERO SECTION
# -----------------------------
st.markdown("""
<div style="text-align:center;padding-top:10px;">
<h1 style="font-size:52px;font-weight:800;margin-bottom:5px;color:#f8fafc;">🎨 AI Image Studio</h1>
<p style="font-size:20px;color:#cbd5e1;">Transform your imagination into stunning AI-generated artwork.</p>
</div>
""", unsafe_allow_html=True)

st.markdown("")

# -----------------------------
# PROMPT CARD
# -----------------------------
with st.container():

    st.markdown(
        '<div class="card">',
        unsafe_allow_html=True
    )

    st.subheader("Describe Your Image")

    prompt = st.text_input(
        "",
        placeholder="Example: A majestic white tiger walking through a glowing enchanted forest..."
    )

    st.markdown("</div>", unsafe_allow_html=True)

st.markdown("")

# -----------------------------
# BUTTONS
# -----------------------------
col1, col2 = st.columns([3,2])

with col1:
    generate_btn = st.button(
        "🚀 Generate Artwork",
        use_container_width=True
    )

with col2:
    surprise_btn = st.button(
        "🎲 Surprise Me",
        use_container_width=True
    )

# -------------------------------------------------------
# IMAGE GENERATION FUNCTION
# -------------------------------------------------------

def generate_image(prompt_text):
    """Generate an image using Pollinations AI."""

    final_prompt = f"{prompt_text}, {art_style.lower()} style"

    if magic_enhance:
        final_prompt += (
            ", masterpiece, ultra detailed, 8k, cinematic lighting,"
            " sharp focus, highly realistic, trending on artstation"
        )

    encoded_prompt = urllib.parse.quote(final_prompt)

    image_url = (
        f"https://image.pollinations.ai/prompt/{encoded_prompt}"
        f"?width={img_width}&height={img_height}&nologo=true"
    )

    with st.spinner("🎨 Creating your artwork..."):

        try:

            response = requests.get(image_url, timeout=60)

            if response.status_code != 200:
                st.error("Unable to generate image. Please try again.")
                return

            image = Image.open(io.BytesIO(response.content))

            st.success("✨ Artwork generated successfully!")

            st.markdown("---")

            st.markdown(
                f"""
                <div style="
                background:rgba(255,255,255,.05);
                border-radius:20px;
                padding:20px;
                border:1px solid rgba(255,255,255,.08);
                ">
                <h3 style="text-align:center;">
                🖼️ Generated Artwork
                </h3>
                </div>
                """,
                unsafe_allow_html=True,
            )

            st.image(
                image,
                use_container_width=True
            )

            st.download_button(
                label="⬇️ Download Image",
                data=response.content,
                file_name=f"{art_style.lower().replace(' ','_')}.png",
                mime="image/png",
                use_container_width=True,
            )

        except Exception as e:

            st.error(f"Error: {e}")


# -------------------------------------------------------
# BUTTON ACTIONS
# -------------------------------------------------------

if generate_btn:

    if prompt.strip():

        generate_image(prompt)

    else:

        st.warning("⚠️ Please enter a prompt first.")


if surprise_btn:

    random_prompt = random.choice(SURPRISE_PROMPTS)

    st.info(f"🎲 Surprise Prompt: **{random_prompt}**")

    generate_image(random_prompt)



