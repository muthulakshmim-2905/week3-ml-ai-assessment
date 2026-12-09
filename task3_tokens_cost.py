# =====================================================
# TASK 3: TOKENS, COST, TEMPERATURE AND HALLUCINATION
# =====================================================

import tiktoken
import torch
from transformers import AutoTokenizer, AutoModelForCausalLM

# =====================================================
# STEP 1: TOKEN COUNTING
# =====================================================

print("\n========== TOKEN COUNTING ==========")

encoding = tiktoken.get_encoding("cl100k_base")

texts = {
    "Sentence": "Artificial intelligence helps businesses automate tasks.",
    "Paragraph": """
    Artificial intelligence is transforming modern businesses.
    It helps organizations automate repetitive tasks,
    improve productivity, analyze large datasets,
    and support better decision making.
    """,
    "Tamil Text": "செயற்கை நுண்ணறிவு தொழில்நுட்பம் வளர்ந்து வருகிறது.",
    "JSON Object": '{"name":"John","age":25,"department":"IT"}',
    "Page": "Artificial intelligence " * 500
}

for name, text in texts.items():

    tokens = encoding.encode(text)

    words = len(text.split())

    token_count = len(tokens)

    words_per_token = (
        words / token_count if token_count else 0
    )

    print(f"\n{name}")
    print("Words:", words)
    print("Tokens:", token_count)
    print("Words per token:", round(words_per_token, 2))

    print("Fits in 8K:", token_count <= 8000)
    print("Fits in 128K:", token_count <= 128000)


# =====================================================
# STEP 2: MONTHLY COST ESTIMATION
# =====================================================

print("\n========== MONTHLY TOKEN USAGE ==========")

def estimate_cost(
    input_tokens,
    output_tokens,
    price_in,
    price_out
):

    input_cost = (input_tokens / 1000000) * price_in

    output_cost = (output_tokens / 1000000) * price_out

    total_cost = input_cost + output_cost

    return total_cost


# Trainer pricing: replace with actual prices
PRICE_IN = 0.0
PRICE_OUT = 0.0

chats_per_day = 500

input_per_chat = 1500

output_per_chat = 400

days = 30

monthly_input = chats_per_day * input_per_chat * days

monthly_output = chats_per_day * output_per_chat * days

monthly_cost = estimate_cost(
    monthly_input,
    monthly_output,
    PRICE_IN,
    PRICE_OUT
)

print("Monthly Chats:", chats_per_day * days)

print("Monthly Input Tokens:", monthly_input)

print("Monthly Output Tokens:", monthly_output)

print("Total Tokens:", monthly_input + monthly_output)

print("Estimated Monthly Cost: $", round(monthly_cost, 4))


# =====================================================
# STEP 3: LOAD LANGUAGE MODEL
# =====================================================

print("\n========== LOADING MODEL ==========")

model_name = "distilgpt2"

tokenizer = AutoTokenizer.from_pretrained(model_name)

model = AutoModelForCausalLM.from_pretrained(model_name)

tokenizer.pad_token = tokenizer.eos_token

model.eval()

print("Model loaded successfully!")


# =====================================================
# STEP 4: TEMPERATURE EXPERIMENT
# =====================================================

print("\n========== TEMPERATURE EXPERIMENT ==========")

prompt = "Write a tagline for a payroll software."

temperatures = [0, 0.7, 1.0]

for temperature in temperatures:

    print(f"\nTEMPERATURE: {temperature}")

    for i in range(5):

        inputs = tokenizer(
            prompt,
            return_tensors="pt"
        )

        if temperature == 0:

            output = model.generate(
                **inputs,
                max_new_tokens=50,
                do_sample=False,
                pad_token_id=tokenizer.eos_token_id
            )

        else:

            output = model.generate(
                **inputs,
                max_new_tokens=50,
                do_sample=True,
                temperature=temperature,
                pad_token_id=tokenizer.eos_token_id
            )

        response = tokenizer.decode(
            output[0][inputs["input_ids"].shape[1]:],
            skip_special_tokens=True
        )

        print(f"\nRun {i+1}:")
        print(response)


# =====================================================
# STEP 5: HALLUCINATION EXPERIMENT
# =====================================================

print("\n========== HALLUCINATION EXPERIMENT ==========")


def generate_answer(prompt):

    inputs = tokenizer(
        prompt,
        return_tensors="pt"
    )

    output = model.generate(
        **inputs,
        max_new_tokens=60,
        do_sample=False,
        pad_token_id=tokenizer.eos_token_id
    )

    answer = tokenizer.decode(
        output[0][inputs["input_ids"].shape[1]:],
        skip_special_tokens=True
    )

    return answer


# Made-up fact question

question = (
    "Summarise the 2019 research paper "
    "Quantum Payroll Networks by Dr. Ravi Menon."
)


# Experiment 1: Without instruction

print("\nHALLUCINATION TEST - WITHOUT INSTRUCTION")

answer1 = generate_answer(question)

print("Question:", question)

print("Answer:", answer1)


# Experiment 2: With instruction

print("\nHALLUCINATION TEST - WITH INSTRUCTION")

prompt2 = (
    question +
    " If you are not sure, say I don't know."
)

answer2 = generate_answer(prompt2)

print("Question:", prompt2)

print("Answer:", answer2)


# =====================================================
# STEP 6: COMPARE RESULTS
# =====================================================

print("\n========== HALLUCINATION COMPARISON ==========")

print("\nWithout instruction:")
print(answer1)

print("\nWith instruction:")
print(answer2)

print("\nCompare whether the model admits uncertainty.")


# =====================================================
# END OF TASK 3
# =====================================================

print("\nTASK 3 COMPLETED!")