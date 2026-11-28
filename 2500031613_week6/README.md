# Week 6 – LLM Evaluation Using a Golden Dataset

## Aim

To evaluate Large Language Model (LLM) responses using a predefined golden question dataset containing expected answers, keywords, and reference sources.

## Objectives

1. Create and use a golden question dataset.
2. Generate answers using an LLM.
3. Compare generated answers with expected answers.
4. Evaluate responses using keyword-based scoring.
5. Identify successful responses and responses requiring review.

## Technologies Used

- Python
- Google Gemini API
- JSON
- CSV
- python-dotenv

## Implementation

This practical uses a golden dataset containing **30 predefined questions** related to Generative AI and Large Language Models.

Each question contains:

- Question ID
- Question
- Expected answer
- Evaluation keywords
- Reference source

The Python program processes the questions using the Gemini API and evaluates the generated responses.

### Evaluation Process

1. Load the golden question set from `golden_set.json`.
2. Send each question to the Gemini model.
3. Receive the generated response.
4. Compare the response with the expected keywords.
5. Calculate the keyword coverage score.
6. Classify the response as PASS or REVIEW.
7. Save the evaluation results.

## Keyword-Based Evaluation

The evaluation checks how many expected keywords appear in the generated response.

**Scoring Formula:**

`Score = (Matched Keywords / Total Expected Keywords) × 100`

### Evaluation Criteria

| Score | Status |
|---|---|
| 60% or above | PASS |
| Below 60% | REVIEW |

This scoring method measures keyword coverage and does not represent a complete semantic evaluation of answer quality.

## Gemini API Configuration

The Gemini API is used to generate responses.

The API key is stored securely in a `.env` file.

Example:

```env
GEMINI_API_KEY=your_api_key_here
```

The actual API key should never be uploaded to GitHub.

## Execution

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Configure the API Key

Create a `.env` file in the Week6 folder and add your Gemini API key.

### 3. Run the Program

```bash
python main.py
```

The program processes the predefined golden questions and generates the evaluation results.

## Output

The experiment processes all 30 questions and generates LLM responses.

The evaluation workflow records:

- Generated answers
- Expected answers
- Matched keywords
- Missing keywords
- Keyword coverage scores
- PASS or REVIEW status

The evaluation results are saved in:

`baseline_results.csv`

## Key Observations

- A golden dataset provides a consistent basis for evaluating LLM responses.
- The same predefined questions can be used for repeatable evaluation.
- Keyword matching provides a simple way to measure response coverage.
- Responses may contain relevant information without matching every expected keyword.
- API-based LLM evaluation requires a valid API key and an internet connection.

## Conclusion

The practical demonstrated how to evaluate LLM-generated responses using a golden question dataset. The Gemini API was integrated to generate answers, and keyword-based scoring was used to assess response coverage and classify results.

## Repository Contents

- `main.py` – Main Python implementation for LLM evaluation.
- `requirements.txt` – Required Python dependencies.
- `golden_set.json` – Dataset containing 30 predefined questions, expected answers, keywords, and sources.
- `baseline_results.csv` – Generated evaluation results, if retained.
- `.env` – Stores the Gemini API key locally; do not upload.
- `README.md` – Practical documentation.

## GitHub Security

Add the following entries to `.gitignore`:

```gitignore
.venv/
__pycache__/
*.pyc
.env
```

Never commit your actual Gemini API key.

## Learning Outcomes

- Understood the concept of golden datasets.
- Learned how to integrate an LLM through an API.
- Practised automated question-and-answer evaluation.
- Implemented keyword-based scoring.
- Understood PASS and REVIEW classifications.
- Learned how to export evaluation results into CSV format.
