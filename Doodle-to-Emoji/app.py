import streamlit as st
from utils.ollama_runner import run_ollama
from streamlit_drawable_canvas import st_canvas
from PIL import Image
import numpy as np
import io

st.set_page_config(page_title="Doodle to Emoji", page_icon="🎨")
st.title("🎨 Doodle-to-Emoji Bot")
st.markdown("Draw a simple doodle and let the AI guess the emoji!")

# Canvas for doodling
st.subheader("🖌️ Draw here")
canvas_result = st_canvas(
    fill_color="black",  # Drawing color
    stroke_width=10,
    stroke_color="black",
    background_color="white",
    height=300,
    width=300,
    drawing_mode="freedraw",
    key="canvas",
)

# If the user has drawn something
if canvas_result.image_data is not None:
    # Convert to PIL image
    image = Image.fromarray((canvas_result.image_data).astype(np.uint8))
    st.image(image, caption="Your Doodle", use_column_width=False)

    # Ask user to describe the doodle
    user_desc = st.text_input("Describe your doodle in one sentence:")

    if st.button("Guess Emoji"):
        if user_desc.strip() == "":
            st.warning("Please describe your doodle.")
        else:
            with open("prompts/emoji_guess.txt", "r") as file:
                template = file.read()

            prompt = template.replace("{{input}}", user_desc)
            response = run_ollama(prompt, model="phi")

            st.subheader("🔍 Matching Emoji")
            st.success(response)
