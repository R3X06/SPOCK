import httpx

url = "http://127.0.0.1:11434/api/chat"   # Ollama's own endpoint: reports timings

models = [
    "qwen2.5:3b-instruct-q4_K_M",
    "qwen2.5:3b-instruct-q5_K_M",
    "qwen2.5:3b-instruct-q8_0",
]


# Ask one model one question. Returns (tokens per second, answer text).
def ask(model, question):
    body = {
        "model": model,
        "messages": [{"role": "user", "content": question}],
        "stream": False,
        "options": {"temperature": 0, "seed": 42, "num_predict": 800},
        "keep_alive": 0,   # unload after answering, so models don't pile up in RAM
    }
    response = httpx.post(url, json=body, timeout=300)
    data = response.json()
    count = data["eval_count"]
    duration_s = data["eval_duration"] / 1_000_000_000   # nanoseconds -> seconds
    tokps = count / duration_s
    answer = data["message"]["content"]
    return tokps, answer


# Read questions.txt into a list, one question per line (skip blank lines)
with open("scripts/questions.txt", encoding="utf-8") as f:
    questions = [line.strip() for line in f if line.strip()]

# Open the results file ONCE: "w" empties it, so it must not be inside a loop
out = open("results/answers.md", "w", encoding="utf-8")
out.write("# Quant comparison answers\n\n")

for model in models:                         # runs 3 times
    speeds = []
    for question in questions:               # runs 10 times per model
        speed, answer = ask(model, question)
        speeds.append(speed)
        out.write(f"## {model}\n**Q:** {question}\n\n{answer}\n\n")
        out.write(f"Speed: {round(speed, 1)} tok/s | Quality: __/5\n\n---\n\n")
        print(f"  {model}: {round(speed, 1)} tok/s")   # progress, so you know it's alive
    average = sum(speeds) / len(speeds)
    print(model, "average tok/s:", round(average, 1))

out.close()                                  # runs once, at the end
print("Answers saved to results/answers.md")


'''
{'model': 'qwen2.5:3b-instruct-q4_K_M', 'created_at': '2026-12-16T11:25:34.7841923Z', 
'message': {'role': 'assistant', 
'content': 'IMDA stands for Infocomm Media Development Authority. 
It is a government agency in Singapore responsible for developing the
media and information communications and technology (ICT) sectors in the country.'}, 
 'done': True, 'done_reason': 'stop', 'total_duration': 13084810600, 
 'load_duration': 9039153700, 'prompt_eval_count': 36, 
 'prompt_eval_cached_count': 0, 'prompt_eval_duration': 967481000, 
 'eval_count': 37, 'eval_duration': 3059500000}
'''