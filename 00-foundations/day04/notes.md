# Day 04 – Transformers and Tokenization

## Learning Objectives

- Understand Transformer architecture.
- Understand tokenization and vocabulary.
- Learn about token IDs.
- Understand one-hot encoding and its limitations.
- Understand word embeddings.
- Understand positional encoding.
- Implement a simple tokenizer using Python.

## 1. Transformer Architecture

A Transformer is a deep learning architecture that uses attention mechanisms to understand relationships between tokens in a sequence.

It was introduced in 2017 in the research paper "Attention Is All You Need".

### Advantages of Transformers

- Supports parallel processing during training.
- Captures long-range dependencies.
- Understands contextual relationships.
- Widely used in modern Large Language Models (LLMs).

### RNN vs Transformer

| Feature | RNN | Transformer |
|---|---|---|
| Processing | Sequential | Attention-based |
| Main mechanism | Hidden state | Attention |
| Parallel training | Limited | Supported |
| Long-term dependencies | Difficult | Generally better |

## 2. Tokenization

Tokenization is the process of breaking text into smaller units called tokens.

A token can be a word, subword, character or punctuation.

### Example

Input:

`the cat sat on the mat`

Tokens:

`["the", "cat", "sat", "on", "the", "mat"]`

### Types of Tokenization

- Word tokenization
- Character tokenization
- Subword tokenization
- Sentence tokenization

Modern LLMs commonly use subword or byte-based tokenization.

## 3. Vocabulary and Token IDs

A vocabulary is a collection of unique tokens known to a tokenizer.

Each token is associated with a numerical identifier called a token ID.

| Token | Token ID |
|---|---|
| the | 1 |
| cat | 2 |
| sat | 3 |
| on | 4 |
| mat | 5 |

Input:

`the cat sat on the mat`

Token IDs:

`[1, 2, 3, 4, 1, 5]`

Token IDs are numerical identifiers and do not directly represent semantic meaning.

## 4. One-Hot Encoding

One-hot encoding represents each token as a binary vector containing a single 1 and remaining values as 0.

| Token | One-Hot Vector |
|---|---|
| the | [1, 0, 0, 0, 0] |
| cat | [0, 1, 0, 0, 0] |
| sat | [0, 0, 1, 0, 0] |
| on | [0, 0, 0, 1, 0] |
| mat | [0, 0, 0, 0, 1] |

### Limitations

- High dimensionality.
- Sparse representation.
- Does not capture semantic relationships.

## 5. Word Embeddings

Word embeddings are dense numerical vector representations of tokens that can capture semantic relationships.

### Illustrative Example

| Word | Embedding |
|---|---|
| Dog | [0.91, 0.82, 0.15] |
| Puppy | [0.89, 0.80, 0.17] |
| Cat | [0.85, 0.76, 0.21] |
| Car | [0.12, 0.20, 0.95] |

These values are illustrative, not actual model-generated embeddings.

Semantically related words can have similar embedding vectors.

### Representation Comparison

| Feature | Token ID | One-Hot | Embedding |
|---|---|---|---|
| Representation | Integer | Binary vector | Dense vector |
| Semantic meaning | No | No | Can capture meaning |
| Dimensions | Single value | Vocabulary size | Model-dependent |

### Applications

- Semantic search
- Recommendation systems
- Large Language Models
- Vector databases
- Retrieval-Augmented Generation (RAG)

## 6. Positional Encoding

Positional encoding provides information about the position of tokens in a sequence.

Example:

- Dog bites man.
- Man bites dog.

Both sentences contain the same words but have different meanings because of word order.

In the original Transformer:

Input Representation = Token Embedding + Positional Encoding

Modern Transformers may use other positional mechanisms.

## 7. Transformer Input Workflow

Input Text → Tokenization → Token IDs → Embeddings → Positional Information → Transformer

Modern Transformers generally use embedding lookups directly without explicitly creating one-hot vectors.

## 8. Python Practical – Simple Tokenizer

File: `simple_tokenizer.py`

### Objective

Convert an input sentence into token IDs using a vocabulary dictionary.

### Implementation

```python
def tokenize(text, vocab):
    tokens = text.split()
    token_id = []

    for i in tokens:
        token_id.append(vocab[i])

    return token_id


vocab = {
    "the": 1,
    "cat": 2,
    "sat": 3,
    "on": 4,
    "mat": 5
}

text = "the cat sat on the mat"

result = tokenize(text, vocab)

print("Token IDs:", result)
```

### Output

```text
Token IDs: [1, 2, 3, 4, 1, 5]
```

### Python Concepts Used

- Strings
- Lists
- Dictionaries
- Functions
- For loops
- split()
- append()
- return

### Complexity Analysis

Let m be the number of input characters and n be the number of tokens.

- Time Complexity: O(m + n), under average-case dictionary lookup.
- Space Complexity: O(m + n), including the split tokens and output list.
- Average dictionary lookup: O(1) with respect to vocabulary size, excluding key hashing cost.

### Edge Cases

| Input | Expected Output |
|---|---|
| "cat sat" | [2, 3] |
| "the the the" | [1, 1, 1] |
| "" | [] |
| "the dog" | KeyError |
| "Cat" | KeyError |

### Handling Unknown Tokens

Unknown tokens can be handled using:

```python
token_id.append(vocab.get(i, 0))
```

Here, 0 represents a reserved unknown-token ID.

### Limitation

This is a simple whitespace-based educational tokenizer, not a production LLM tokenizer.

## 9. Interview Questions

**Q1. What is a Transformer?**

A deep learning architecture that uses attention mechanisms to process relationships between tokens.

**Q2. What is tokenization?**

The process of splitting text into smaller units called tokens.

**Q3. What is a vocabulary?**

A collection of unique tokens known to a tokenizer.

**Q4. What is one-hot encoding?**

A binary vector representation containing exactly one 1 and remaining values as 0.

**Q5. Why are embeddings preferred over one-hot encoding?**

Embeddings provide dense representations that can capture semantic relationships.

**Q6. Why is positional encoding required?**

It provides information about token order.

**Q7. What happens when a dictionary key does not exist?**

Direct dictionary access raises a KeyError. The get() method can provide a default value.

## 10. Key Takeaways

- Transformers use attention mechanisms.
- Tokenization converts text into smaller units.
- Token IDs identify tokens.
- One-hot encoding does not capture semantic relationships.
- Embeddings can capture semantic relationships.
- Positional information helps represent token order.
- Python dictionaries can map tokens to numerical IDs.

## Learning Progress

- Theory: Completed
- Theory Assessment: 6/6
- Python Implementation: Completed
- Code Review: Passed
- Practical Assessment: Pending
