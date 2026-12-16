import httpx
print("httpx loaded")

url = "http://127.0.0.1:11434/v1/chat/completions"

# body = the REQUEST we send to Ollama (our instructions: model, messages, temperature).
# It never contains results; we can't know the answer or token counts before asking.

body = {
    "model": "qwen2.5:3b-instruct-q4_K_M",
    "temperature" : 0.7, "seed": 42,
    "max_tokens": 100,
    "messages": [
        #{"role": "system", "content": "You are a pirate. Answer in pirate speak."},
        #{"role": "system", "content": "You are a Rapper. Answer in Rapper speak."},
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
print("Finish reason:", data["choices"][0]["finish_reason"])

'''
output: [no temperature setting]
httpx loaded
AI governance refers to the framework, principles, and regulations designed to ensure the ethical, responsible, and effective development and use of AI technologies.
Model: qwen2.5:3b-instruct-q4_K_M
Used 38 tokens in, 29 tokens out
id:  chatcmpl-WYGE3ERLVTQBEQJUGBUAPFNZSM

output: [temperature = 0]
run1:
httpx loaded
AI governance refers to the establishment and implementation of policies, regulations, and practices to ensure the ethical, safe, and effective development and use of artificial intelligence.
Model: qwen2.5:3b-instruct-q4_K_M
Used 38 tokens in, 32 tokens out
id:  chatcmpl-CNRJSMEGXW5K3PWK56MZ4XXFEJ

run2:
httpx loaded
AI governance refers to the establishment and implementation of policies, regulations, and frameworks to ensure the responsible and ethical development and use of artificial intelligence.
Model: qwen2.5:3b-instruct-q4_K_M
Used 38 tokens in, 29 tokens out
id:  chatcmpl-VE6W64ADB3DWRASLLIWWWHZ2OD

run3:
httpx loaded
AI governance refers to the establishment and implementation of policies, regulations, and frameworks to ensure the responsible and ethical development and use of artificial intelligence.
Model: qwen2.5:3b-instruct-q4_K_M
Used 38 tokens in, 29 tokens out
id:  chatcmpl-NPTB2WJQOAFH5HBHEPZVQAHYC7

not identical, almost identical:
- The model calculates probabilities using floating-point numbers, which carry tiny rounding errors.
- When two words are nearly tied (say "practices" 30.01% vs "frameworks" 30.00%), those tiny errors can flip the winner.
- Run 1 was probably the cold start run, with the model just loaded into memory, which can make the calculations happen in a slightly different order.

output:[temperature = 0.7, seed = 52]
run1:
httpx loaded
AI governance refers to the establishment and implementation of policies, regulations, and oversight mechanisms to ensure the ethical, safe, and beneficial use of AI technologies.
Model: qwen2.5:3b-instruct-q4_K_M
Used 38 tokens in, 31 tokens out
id:  chatcmpl-A5PDQY2SOSOBLQPFRR5N5WAONB
Finish reason: stop

run2:
httpx loaded
AI governance refers to the establishment and implementation of policies, regulations, and oversight mechanisms to ensure the ethical, safe, and beneficial use of AI technologies.
Model: qwen2.5:3b-instruct-q4_K_M
Used 38 tokens in, 31 tokens out
id:  chatcmpl-475HOPMRPIULAJDW7DMXCJ4LOG
Finish reason: stop

run3:
httpx loaded
AI governance refers to the establishment and implementation of policies, regulations, and oversight mechanisms to ensure the ethical, safe, and beneficial use of AI technologies.
Model: qwen2.5:3b-instruct-q4_K_M
Used 38 tokens in, 31 tokens out
id:  chatcmpl-NFJ32RTHUL7JJ2CV4MU3QG4P4G
Finish reason: stop

What a seed does?
A computer can't produce truly random numbers. 
It uses a formula that generates a sequence that looks random, starting from a number called the seed.

Temperature decides how spread out the probabilities are.
Seed decides which random numbers land on them.
Temperature > 0 with a seed gives you varied-sounding text that you can still reproduce.
Without a seed you get a new sequence each run, so a different answer.

role: pirate speak
output:
httpx loaded
AI governance dears is the rules by which we kep our robotic crewin' tae our ship safe and sound.
Model: qwen2.5:3b-instruct-q4_K_M
Used 32 tokens in, 25 tokens out
id:  chatcmpl-LKKK2CMPAIRD3GGESE4Q2FJ2I2

rapper speak:
httpx loaded
AI governance is like making sure your robot butler doesn't try to take over the house and control everything, but in a digital world where rules and protocols are set for these smart systems.
Model: qwen2.5:3b-instruct-q4_K_M
Used 34 tokens in, 39 tokens out
id:  chatcmpl-7BBD5VK7M3UQICUR3D4M5X3F6W
'''