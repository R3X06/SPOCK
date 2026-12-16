import httpx
print("httpx loaded")

url = "http://127.0.0.1:11434/v1/chat/completions"

# body = the REQUEST we send to Ollama (our instructions: model, messages, temperature).
# It never contains results; we can't know the answer or token counts before asking.

body = {
    "model": "qwen2.5:3b-instruct-q4_K_M",
    "messages": [
        {"role": "user", "content": "In one sentence, what is AI governance?"}
    ],
}

response = httpx.post(url, json=body, timeout=120)
# data = the RESPONSE Ollama sends back. It contains things Ollama worked out:
#   data["choices"][0]["message"]["content"]  -> the answer text
#   data["usage"]                             -> token counts (Ollama counts them while answering)
data = response.json()
print(data["choices"][0]["message"]["content"])
# temperature: how random the word choices are.
#   0   = always pick the most likely next word -> same answer every run (good for testing)
#   0.7 = some variety, sounds more natural (typical default)
#   >1  = increasingly random and less accurate
print("Model:", data["model"])
print(f"Used {data['usage']['prompt_tokens']} tokens in, {data['usage']['completion_tokens']} tokens out")
print("id: ", data["id"])

'''
output:
httpx loaded
AI governance refers to the framework, principles, and regulations designed to ensure the ethical, responsible, and effective development and use of AI technologies.
Model: qwen2.5:3b-instruct-q4_K_M
Used 38 tokens in, 29 tokens out
id:  chatcmpl-WYGE3ERLVTQBEQJUGBUAPFNZSM

'''