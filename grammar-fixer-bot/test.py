from utils.ollama_runner import run_ollama

with open("prompts/correct_grammar.txt", "r") as f:
    template = f.read()

bad_sentence = "he go to market and buy apple every day"
prompt = template.replace("{{input}}", bad_sentence)

response = run_ollama(prompt, model="phi")

print("🔹 Prompt Sent:\n", prompt)
print("\n🔸 Model Response:\n", response)
