# Day 03 – Neural Network Limitations and Architectures

## 1. Why Do We Need Different Neural Network Architectures?

Different types of data require different neural network architectures.

Examples:

- Images: CNN
- Sequential data: RNN, LSTM and GRU
- Text and language: Transformers

Each architecture is designed to learn different types of patterns.

## 2. CNN – Convolutional Neural Network

CNN stands for Convolutional Neural Network.

It is commonly used for image processing and computer vision.

CNN identifies visual patterns such as:

- Edges
- Shapes
- Textures
- Objects

### How CNN Works

1. Input Image – Receives an image.
2. Convolution – Filters detect patterns in the image.
3. Feature Maps – Represent the detected patterns.
4. Pooling – Reduces the spatial dimensions of feature maps.
5. Dense Layer – Uses extracted features for classification.
6. Output – Predicts the class, such as Cat or Dog.

## 3. Pooling

Pooling reduces the spatial dimensions of feature maps.

### Max Pooling

Max Pooling selects the maximum value from a local region.

Example:

Input:

    1  3
    2  4

Output:

    4

Benefits:

- Reduces feature map dimensions.
- Keeps the strongest value in a local region.
- Helps reduce computation.

## 4. RNN – Recurrent Neural Network

RNN stands for Recurrent Neural Network.

It processes sequential information while maintaining information from earlier steps.

Examples:

- Stock prices
- Weather measurements
- Text and sentences
- Speech signals
- Sensor readings

### Hidden State

A hidden state is a learned numerical representation of information from the sequence processed so far.

It carries information from previous time steps to the next time step.

## 5. LSTM – Long Short-Term Memory

LSTM stands for Long Short-Term Memory.

It is a type of RNN designed to learn longer-term dependencies.

Basic RNNs can struggle to retain information across long sequences. One reason is the vanishing gradient problem.

LSTM uses gates and a cell state to manage information.

### Three Important Gates

1. Forget Gate – Decides what information to forget.
2. Input Gate – Decides what new information to store.
3. Output Gate – Decides what information to pass forward.

## 6. GRU – Gated Recurrent Unit

GRU stands for Gated Recurrent Unit.

It is another gated recurrent architecture and is often simpler than LSTM.

Important gates:

1. Update Gate
2. Reset Gate

Both LSTM and GRU are designed to help recurrent networks learn dependencies across sequences.

## 7. Transformers

Transformers use attention mechanisms to process relationships between tokens.

They are widely used in modern Large Language Models (LLMs).

Applications:

- Chatbots
- Text generation
- Translation
- Text summarization
- Question answering

### Attention Mechanism

Attention helps a model identify which other tokens are relevant to a particular token.

Unlike RNNs, Transformers can process relationships between tokens in parallel during training.

Note: Context length depends on the particular model. Not all Transformers support the same context length.

## 8. Architecture Comparison

| Architecture | Main Purpose | Important Concept |
|---|---|---|
| CNN | Image processing | Convolution |
| Pooling | Reduce feature map dimensions | Max Pooling |
| RNN | Sequential data | Hidden State |
| LSTM | Longer-term dependencies | Gates and Cell State |
| GRU | Sequential data | Update and Reset Gates |
| Transformer | Relationships between tokens | Attention |

## 9. Key Takeaways

- CNN is commonly used for images.
- Pooling reduces feature map dimensions.
- RNN processes sequential information.
- LSTM uses gates and a cell state.
- GRU uses update and reset gates.
- Transformers use attention mechanisms.
- Different architectures are suitable for different types of problems.

## 10. Interview Questions

**Q1. What is CNN?**

CNN is a neural network architecture commonly used for image processing.

**Q2. What is Max Pooling?**

Max Pooling selects the maximum value from a local region of a feature map.

**Q3. What is RNN?**

RNN processes sequential information and maintains information from previous time steps.

**Q4. What is LSTM?**

LSTM is a type of RNN designed to learn longer-term dependencies using gates and a cell state.

**Q5. What is GRU?**

GRU is a gated recurrent architecture that is often simpler than LSTM.

**Q6. What is a Transformer?**

A Transformer is a neural network architecture that uses attention mechanisms to process relationships between tokens.
