import subprocess

def run_ollama(prompt: str, model: str = "phi") -> str:
    try:
        result = subprocess.run(
            ["ollama", "run", model],
            input=prompt.encode(),
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE,
        )
        return result.stdout.decode().strip()
    except Exception as e:
        return f"Error running model: {e}"
