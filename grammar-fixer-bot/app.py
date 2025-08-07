import streamlit as st
from utils.ollama_runner import run_ollama
import streamlit.components.v1 as components


# Page settings
st.set_page_config(page_title="Grammar Fixer Bot", page_icon="📝")

components.html("""
<style>
  body {
    margin: 0;
    overflow-x: hidden;
  }
  .bg-container {
    position: fixed;
    top: 0;
    left: 0;
    width: 100%;
    height: 100%;
    z-index: -1;
    pointer-events: none;
  }
  .letter {
    position: absolute;
    font-size: 3em;
    font-weight: bold;
    color: rgba(0, 0, 0, 0.05);
    animation: float 20s linear infinite;
  }

  @keyframes float {
    0% {
      transform: translateY(100vh) rotate(0deg);
    }
    100% {
      transform: translateY(-100vh) rotate(360deg);
    }
  }
</style>

<div class="bg-container">
  <div class="letter" style="left: 5%; top: 80%;">A</div>
  <div class="letter" style="left: 15%; top: 85%;">B</div>
  <div class="letter" style="left: 25%; top: 90%;">C</div>
  <div class="letter" style="left: 35%; top: 75%;">D</div>
  <div class="letter" style="left: 45%; top: 70%;">E</div>
  <div class="letter" style="left: 55%; top: 60%;">F</div>
  <div class="letter" style="left: 65%; top: 50%;">G</div>
  <div class="letter" style="left: 75%; top: 40%;">H</div>
  <div class="letter" style="left: 85%; top: 30%;">I</div>
  <div class="letter" style="left: 95%; top: 20%;">J</div>
</div>
""", height=0)


# App Title
st.title("📝 Grammar Fixer Bot")
st.markdown("Fix your grammar and spelling using a local AI model (**Phi** via Ollama).")

# Text input
st.subheader("✏️ Enter Your Sentence")
user_input = st.text_area("Type a sentence with grammar mistakes:", height=100, placeholder="e.g., he go to school yesterday")

# Layout
col1, col2 = st.columns([1, 5])

# Button to trigger correction
with col1:
    fix = st.button("🔧 Fix Grammar", use_container_width=True)

# If clicked
if fix:
    if user_input.strip() == "":
        st.warning("Please enter a sentence.")
    else:
        with open("prompts/correct_grammar.txt", "r") as file:
            prompt_template = file.read()

        prompt = prompt_template.replace("{{input}}", user_input)

        with st.spinner("Correcting grammar..."):
            response = run_ollama(prompt, model="phi")

        # Show result
        st.subheader("✅ Corrected Sentence")
        st.success(response)
        st.code(response, language="text")
        st.button("📋 Copy to Clipboard", on_click=lambda: st.toast("Copied!"))
