# Week 8 – Scaled Dot-Product Attention and Multi-Head Attention Using PyTorch

## Aim

To implement Scaled Dot-Product Attention and Multi-Head Attention from scratch using PyTorch.

## Objectives

1. Understand the Query, Key and Value matrices.
2. Implement Scaled Dot-Product Attention.
3. Calculate attention scores using matrix multiplication.
4. Apply scaling and Softmax operations.
5. Implement Multi-Head Attention using PyTorch.
6. Understand how attention heads are split and combined.
7. Verify the output using tensor shapes.

## Technologies Used

- Python
- PyTorch
- Torch Neural Network (`torch.nn`)
- Math module

## 1. Scaled Dot-Product Attention

Scaled Dot-Product Attention calculates the relationship between Query (Q), Key (K), and Value (V) matrices.

### Formula

\[
Attention(Q,K,V)=Softmax\left(\frac{QK^T}{\sqrt{d_k}}\right)V
\]

Where:

- **Q (Query):** Represents what information is being searched for.
- **K (Key):** Represents the information available for matching.
- **V (Value):** Contains the information to be weighted and combined.
- **dₖ:** Dimension of the Key vectors.

### Implementation Steps

1. Multiply Query with the transpose of Key.
2. Divide the scores by the square root of the Key dimension.
3. Apply a causal mask when required.
4. Apply Softmax to calculate attention weights.
5. Multiply attention weights with the Value matrix.
6. Return the attention output and weights.

### Test Configuration

| Parameter | Shape |
|---|---|
| Query (Q) | `[1, 3, 4]` |
| Key (K) | `[1, 3, 4]` |
| Value (V) | `[1, 3, 4]` |
| Attention Weights | `[1, 3, 3]` |
| Attention Output | `[1, 3, 4]` |

## 2. Multi-Head Attention

Multi-Head Attention allows the model to perform multiple attention operations in parallel.

Instead of using a single attention mechanism, the input is divided into multiple heads. Each head processes a different representation of the input.

### Implementation Steps

1. Initialize the embedding dimension and number of heads.
2. Create linear layers for Query, Key and Value.
3. Generate Q, K and V from the input.
4. Split Q, K and V into multiple attention heads.
5. Apply Scaled Dot-Product Attention to each head.
6. Combine the attention outputs.
7. Apply the final linear projection.
8. Return the final output and attention weights.

### Test Configuration

| Parameter | Value |
|---|---:|
| Embedding Dimension | 8 |
| Number of Heads | 2 |
| Batch Size | 1 |
| Sequence Length | 3 |
| Head Dimension | 4 |

### Output Tensor Shapes

| Parameter | Shape |
|---|---|
| Input | `[1, 3, 8]` |
| Attention Weights | `[1, 2, 3, 3]` |
| Final Output | `[1, 3, 8]` |

## 3. Execution

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run the Program

```bash
python main.py
```

The project uses PyTorch to perform tensor operations and implement both attention mechanisms.

## 4. Experimental Results

The program executed successfully and produced the following results.

### Scaled Dot-Product Attention

- Query shape: `[1, 3, 4]`
- Key shape: `[1, 3, 4]`
- Value shape: `[1, 3, 4]`
- Attention weights shape: `[1, 3, 3]`
- Output shape: `[1, 3, 4]`

### Multi-Head Attention

- Input shape: `[1, 3, 8]`
- Number of attention heads: `2`
- Attention weights shape: `[1, 2, 3, 3]`
- Output shape: `[1, 3, 8]`

Both implementations completed successfully without runtime errors.

## 5. Key Observations

1. Scaled Dot-Product Attention calculates attention weights from Query and Key matrices.
2. Softmax converts attention scores into normalized weights.
3. The Value matrix is multiplied by the attention weights to produce the output.
4. Multi-Head Attention divides the embedding dimension into multiple heads.
5. Two attention heads were successfully implemented.
6. The final output retained the original input shape of `[1, 3, 8]`.
7. The experiment demonstrated how attention mechanisms process sequence data.

## 6. Conclusion

The experiment successfully implemented Scaled Dot-Product Attention and Multi-Head Attention using PyTorch. The execution demonstrated matrix multiplication, scaling, Softmax normalization, causal masking, splitting attention heads and combining their outputs.

The expected tensor shapes were obtained for both attention mechanisms, confirming that the implementations worked correctly.

## 7. Repository Contents

- `main.py` – Implementation of Scaled Dot-Product Attention and Multi-Head Attention.
- `requirements.txt` – PyTorch dependency.
- `README.md` – Practical documentation.

## 8. Learning Outcomes

- Understood the role of Query, Key and Value matrices.
- Learned the mathematical formula behind Scaled Dot-Product Attention.
- Implemented attention using PyTorch tensor operations.
- Understood Softmax and causal masking.
- Learned how Multi-Head Attention works.
- Understood how attention heads are split and combined.
- Verified tensor dimensions during attention computation.
