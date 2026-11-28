# Week 5 – Tokenization and Token Economics

## Aim

To compare tokenization approaches for English, Telugu, and Hindi text, and understand token consumption, LLM API cost calculation, budgeting, and context window usage.

## Objectives

1. Compare BPE, WordPiece, and SentencePiece tokenizers.
2. Analyse token counts and token ratios for different languages.
3. Calculate input and output token costs.
4. Estimate daily and monthly LLM API expenses.
5. Calculate context window usage and remaining capacity.

## Technologies Used

- Python
- Hugging Face Transformers
- GPT-2 Tokenizer
- Multilingual BERT Tokenizer
- mT5 Tokenizer
- CSV

## Part 1 – Tokenization Comparison

Three pretrained tokenizers were used:

| Tokenizer | Model |
|---|---|
| BPE | GPT-2 |
| WordPiece | Multilingual BERT |
| SentencePiece | mT5 |

### Languages Tested

- English
- Telugu
- Hindi

The program calculates:
- Word count
- Token count
- Token ratio

**Token Ratio Formula:**

`Token Ratio = Number of Tokens / Number of Words`

### Generated Output

The comparison results are exported to:

`week5_token_comparison.csv`

The CSV contains the language, tokenizer name, word count, token count, and token ratio.

## Part 2 – LLM API Cost Calculation

A hypothetical student chatbot usage scenario was used to estimate API costs.

### Input Assumptions

| Parameter | Value |
|---|---:|
| Number of students | 1,000 |
| Requests per student per day | 10 |
| Input tokens per request | 1,500 |
| Output tokens per request | 500 |
| Days per month | 30 |
| Input rate per million tokens | $0.50 |
| Output rate per million tokens | $2.00 |

### Calculation Formulas

**Total requests per day**

`Students × Requests per student`

**Total input tokens**

`Total requests × Input tokens per request`

**Total output tokens**

`Total requests × Output tokens per request`

**Input cost**

`(Total input tokens × Input rate) / 1,000,000`

**Output cost**

`(Total output tokens × Output rate) / 1,000,000`

**Total cost**

`Input cost + Output cost`

**Monthly cost**

`Daily cost × Number of days`

*Note: The API rates used are hypothetical values from the practical, not current provider pricing.*

## Part 3 – Context Window Calculation

The experiment uses a context window of 128,000 tokens.

| Parameter | Tokens |
|---|---:|
| Maximum context window | 128,000 |
| System tokens | 2,000 |
| Conversation tokens | 10,000 |
| Current user input tokens | 1,500 |
| Total used context | 13,500 |
| Remaining context | 114,500 |

**Formula:**

`Remaining Context = Maximum Context − Total Used Context`

## Execution

Install the required dependencies:

```bash
pip install -r requirements.txt
```

Run the Python program:

```bash
python main.py
```

## Key Observations

- Different tokenizers produce different token counts for the same text.
- Token ratios help compare how efficiently tokenizers represent different languages.
- Input and output tokens both contribute to API costs.
- Higher request volumes increase total token consumption and expenses.
- Context window calculations help determine how much additional text a model can process.

## Conclusion

The experiment demonstrated multilingual tokenization comparison and the economics of using Large Language Models. It provided practical understanding of token counts, token ratios, API cost estimation, daily and monthly budgeting, and context window calculations.

## Repository Contents

- `main.py` – Tokenization, cost calculation, and context window implementation.
- `requirements.txt` – Required Python dependencies.
- `week5_token_comparison.csv` – Generated tokenizer comparison results.
- `README.md` – Practical documentation.

## Learning Outcomes

- Understood BPE, WordPiece, and SentencePiece tokenization.
- Compared tokenization across English, Telugu, and Hindi.
- Learned how LLM API costs are calculated.
- Estimated daily and monthly chatbot expenses.
- Understood context window usage and remaining token capacity.
