import streamlit as st
from transformers import pipeline

st.title("GPT-2 Generator – Bhai ka Simple App!")

# Model online load (fast, no local files needed)
model_path = "openai-community/gpt2"  # Ya "distilgpt2" agar chhota/faster chahiye
pipe = pipeline("text-generation", model=model_path)

# Baaki code same...
prompt = st.text_area("Prompt daalo (e.g., 'Ek baar ek sheher tha...'):", height=100)
length = st.slider("Kitna lamba text? (50-200 words)", 50, 200, 100)

if st.button("Generate!"):
    if prompt:
        with st.spinner("Generating..."):
            result = pipe(prompt, max_length=length, num_return_sequences=1, temperature=0.7)
            text = result[0]['generated_text']
            st.subheader("Yahan generated text:")
            st.write(text)
    else:
        st.error("Bhai, prompt to daalo!")

st.write("Made with ❤️ for easy use!")