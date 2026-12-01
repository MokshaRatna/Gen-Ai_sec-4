import torch
import matplotlib.pyplot as plt
from transformers import AutoTokenizer, AutoModel

model_name = "gpt2"
print("Loading GPT-2...")
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModel.from_pretrained(model_name, attn_implementation="eager")
model.eval()

# Predefined sentence; edit this variable to try another sentence
text = "The student is learning Python."
inputs = tokenizer(text, return_tensors="pt")
tokens = tokenizer.convert_ids_to_tokens(inputs["input_ids"][0])
display_tokens = [token.replace("Ġ", " ") for token in tokens]
print("Tokens:", display_tokens)

with torch.no_grad():
    outputs = model(**inputs, output_attentions=True)

attentions = outputs.attentions
print("Number of layers:", len(attentions))
print("Attention shape:", attentions[0].shape)

layer, head = 0, 0
attention = attentions[layer][0, head].cpu().numpy()
print("\nAttention Matrix:\n", attention)

plt.figure(figsize=(9, 7))
plt.imshow(attention, cmap="Reds", vmin=0, vmax=1)
plt.colorbar(label="Attention Weight")
plt.xticks(range(len(display_tokens)), display_tokens, rotation=45, ha="right")
plt.yticks(range(len(display_tokens)), display_tokens)
plt.xlabel("Key Tokens")
plt.ylabel("Query Tokens")
plt.title(f"GPT-2 - Layer {layer + 1}, Head {head + 1}")
plt.tight_layout()
plt.savefig("gpt2_attention.png", dpi=200)
print("Saved gpt2_attention.png")
plt.show()
