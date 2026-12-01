# Week 9 – Visualize Real Attention Weights in BERT and GPT-2

## Aim
Visualize real attention weights produced by pretrained BERT and GPT-2 models.

## Files
- `bert_attention.py` – predefined sentence, BERT attention heatmap.
- `gpt2_attention.py` – predefined sentence, GPT-2 attention heatmap.
- `attentionheads.py` – interactive model, sentence, layer and head selection.
- `requirements.txt` – required Python packages.

## Setup (Windows PowerShell)

Open this folder in VS Code and run these commands in its terminal:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
```

If PowerShell blocks activation, run:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\.venv\Scripts\Activate.ps1
```

## Run each program

```powershell
python bert_attention.py
python gpt2_attention.py
python attentionheads.py
```

The first two programs use `The student is learning Python.` by default. Edit the `text` variable in either file to use another sentence.

The third program asks you to:
1. Choose `1` for BERT or `2` for GPT-2.
2. Enter your own sentence.
3. Choose a layer number.
4. Choose an attention head number.

Example inputs from the practical:
- Model: `2` (GPT-2)
- Sentence: `This is Gen AI course`
- Layer: `5`
- Head: `1`

## Expected outputs

The programs print token and attention information and display heatmaps. They also save:
- `bert_attention.png`
- `gpt2_attention.png`
- `attention_heads.png`

Pretrained models download automatically the first time they run, so an internet connection is required. The first run may take a few minutes.

## Notes
- BERT-base and GPT-2 each have 12 layers and 12 attention heads.
- Enter layer and head numbers starting from 1.
- Numerical attention values may vary slightly with library versions.
- Do not upload `.venv` to GitHub.
