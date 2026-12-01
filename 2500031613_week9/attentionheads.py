import torch
import matplotlib.pyplot as plt
from transformers import AutoTokenizer, AutoModel

print("1. BERT")
print("2. GPT-2")
choice = input("Select model (1 or 2): ").strip()
if choice == "1":
    model_name = "bert-base-uncased"
elif choice == "2":
    model_name = "gpt2"
else:
    raise ValueError("Enter 1 for BERT or 2 for GPT-2.")

print(f"Loading {model_name}...")
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModel.from_pretrained(model_name, attn_implementation="eager")
model.eval()

text = input("Enter a sentence: ").strip()
if not text:
    raise ValueError("Sentence cannot be empty.")

inputs = tokenizer(text, return_tensors="pt")
tokens = tokenizer.convert_ids_to_tokens(inputs["input_ids"][0])
tokens = [token.replace("Ġ", " ") for token in tokens]
print("\nTokens:", tokens)

with torch.no_grad():
    outputs = model(**inputs, output_attentions=True)

attentions = outputs.attentions
num_layers = len(attentions)
num_heads = attentions[0].shape[1]
print("Number of layers:", num_layers)
print("Heads per layer:", num_heads)
print("Total heads:", num_layers * num_heads)

layer_number = int(input(f"Enter layer (1-{num_layers}): "))
if not 1 <= layer_number <= num_layers:
    raise ValueError("Invalid layer number.")
layer = layer_number - 1

columns = 4
rows = (num_heads + columns - 1) // columns
fig, axes = plt.subplots(rows, columns, figsize=(18, 4 * rows), squeeze=False)
for head in range(num_heads):
    ax = axes[head // columns, head % columns]
    matrix = attentions[layer][0, head].cpu().numpy()
    ax.imshow(matrix, cmap="viridis", vmin=0, vmax=1)
    ax.set_title(f"Head {head + 1}")
    ax.set_xticks(range(len(tokens)))
    ax.set_yticks(range(len(tokens)))
    ax.set_xticklabels(tokens, rotation=90)
    ax.set_yticklabels(tokens)

for index in range(num_heads, rows * columns):
    axes[index // columns, index % columns].axis("off")

fig.suptitle(f"{model_name} - Layer {layer_number}", fontsize=16)
plt.tight_layout()
plt.savefig("attention_heads.png", dpi=200)
print("Saved attention_heads.png")
plt.show()

head_number = int(input(f"Enter head (1-{num_heads}): "))
if not 1 <= head_number <= num_heads:
    raise ValueError("Invalid head number.")
weights = attentions[layer][0, head_number - 1].cpu()
print("\nSelected Attention Matrix:\n", weights)

print("\nHighest Attention Relationships:")
for i, token in enumerate(tokens):
    max_index = torch.argmax(weights[i]).item()
    max_weight = weights[i, max_index].item()
    print(f"{token} --> {tokens[max_index]} : {max_weight:.4f}")

print("\nSum of attention weights per token:")
print(weights.sum(dim=-1))
