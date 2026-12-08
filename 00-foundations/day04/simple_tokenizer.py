def tokenize(text, vocab):
    # Split the sentence into tokens
    tokens = text.split()
    # Create an empty list for token IDs
    token_id=[]
    # Use a loop to access each token
    for i in tokens:  
    # Find its ID from the vocabulary
        token_id.append(vocab[i])
    # Return the list of token IDs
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