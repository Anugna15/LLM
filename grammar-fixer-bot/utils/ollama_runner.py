import ollama

def run_ollama(prompt: str, model: str = "phi") -> str:
    try:
        response = ollama.chat(
            model=model,
            messages=[
                {"role": "user", "content": prompt}
            ]
        )
        return response['message']['content'].strip()
    except Exception as e:
        return f"Error running model: {e}"
