# Week 6 – Gemini Golden Question Set Evaluation

This version keeps the original 30-question golden set, keyword-coverage scoring, 60% PASS threshold, and CSV output, but uses Google Gemini instead of local Ollama.

## 1. Configure your existing Gemini API key

Create a file named `.env` in this Week6 folder. Add your existing Gemini API key from Week 2/3 in this format:

```text
GEMINI_API_KEY=PASTE_YOUR_EXISTING_KEY_HERE
```

Do not put quotation marks around the key, and do not share it in screenshots or chat. Keep `.env` private.

Optional: choose a different Gemini model by adding a second line, for example:

```text
GEMINI_MODEL=gemini-2.5-flash
```

## 2. Install dependencies

In the VS Code terminal (with your `.venv` activated), run:

```powershell
python -m pip install -r requirements.txt
```

## 3. Run the practical

```powershell
python main.py
```

The program evaluates all 30 questions from `golden_set.json`. It prints each Gemini answer, compares it with the expected keywords, and assigns PASS (60% or higher) or REVIEW.

## 4. Output

The results are saved as `baseline_results.csv` in this folder. The CSV includes the question, expected answer, Gemini answer, matched/missing keywords, score, status, source, model, and release.

## Troubleshooting

- `GEMINI_API_KEY was not found`: check that `.env` is in the same folder as `main.py` and the line is exactly `GEMINI_API_KEY=...`.
- `400` or model-not-found error: verify the model name configured in `GEMINI_MODEL` is available to your API key.
- `401` or `403`: check that the API key is valid and that the Gemini API is enabled for its Google Cloud/AI Studio project.
- `429`: the API rate limit or quota has been reached; wait and retry later.
- Never upload or commit `.env` to GitHub.
