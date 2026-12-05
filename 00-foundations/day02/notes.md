# Day 02 – Neural Networks

## 1. What is a Neural Network?

A Neural Network is a machine learning model that learns patterns from data using interconnected artificial neurons.

**Example:**

A neural network can learn to identify whether an image contains a cat or a dog by learning patterns from many images.

### Main points
- Learns patterns from data.
- Uses interconnected artificial neurons.
- Adjusts weights and biases during training.
- Produces predictions based on learned patterns.

## 2. Biological Neuron

A biological neuron is a nerve cell in the human nervous system.

Its main function is to receive, process and transmit signals.

### Main Parts
1. **Dendrites:** Receive signals.
2. **Cell Body:** Processes incoming signals.
3. **Axon:** Carries signals away from the cell body.
4. **Axon Terminals:** Pass signals to other cells.

**Remember:** A biological neuron receives and processes signals.

## 3. Artificial Neuron

An artificial neuron is a mathematical unit used in a neural network.

It receives numerical inputs, applies weights and bias, and passes the result through an activation function.

### Main Components

**1. Inputs (X)**

Inputs are numerical values provided to the artificial neuron.

Example:
- X1 = 5
- X2 = 80
- X3 = 4

**2. Weights (W)**

Weights determine how strongly each input influences the neuron.

- Higher weight means stronger influence in the calculation.
- Weights are learned during model training.

**3. Bias (b)**

Bias is an additional learnable value added to the weighted sum.

It provides additional flexibility to the neuron's calculation.

**4. Activation Function**

An activation function transforms the weighted sum plus bias into the neuron's output.

It helps neural networks learn complex patterns.

## 4. Artificial Neuron Formula

### Weighted Sum

Z = (X1 × W1) + (X2 × W2) + (X3 × W3) + b

### General Formula

Output = Activation(Weighted Sum + Bias)

Mathematically:

Output = Activation(Σ XiWi + b)

### Meaning of Symbols

| Symbol | Meaning |
|---|---|
| X | Input |
| W | Weight |
| b | Bias |
| Z | Weighted sum plus bias |
| Activation | Activation function |

## 5. Example Calculation

Given:

- X1 = 5, X2 = 80, X3 = 4
- W1 = 0.8, W2 = 0.2, W3 = 0.5
- Bias = 3

Step 1: Multiply inputs by weights.

5 × 0.8 = 4

80 × 0.2 = 16

4 × 0.5 = 2

Step 2: Add the results.

4 + 16 + 2 = 22

Step 3: Add bias.

Z = 22 + 3 = 25

**Final weighted sum plus bias = 25**

The value 25 is then passed through an activation function to calculate the final output.

## 6. Biological Neuron vs Artificial Neuron

| Biological Neuron | Artificial Neuron |
|---|---|
| Found in the human nervous system | Used in neural networks |
| Receives biological signals | Receives numerical inputs |
| Processes signals | Calculates weighted sums |
| Transmits signals to other cells | Applies an activation function |
| Part of the biological brain | Part of a machine learning model |

## 7. Working Flow of an Artificial Neuron

Inputs  
↓  
Apply Weights  
↓  
Calculate Weighted Sum  
↓  
Add Bias  
↓  
Apply Activation Function  
↓  
Produce Output

## 8. Important Interview Questions

**Q1. What is a neural network?**

A neural network is a machine learning model that learns patterns from data using interconnected artificial neurons.

**Q2. What is an artificial neuron?**

An artificial neuron is a mathematical unit that processes numerical inputs using weights, bias and an activation function.

**Q3. What are weights?**

Weights determine how strongly each input influences the neuron's calculation.

**Q4. What is bias?**

Bias is an additional learnable value added to the weighted sum.

**Q5. What is an activation function?**

An activation function transforms the weighted sum plus bias into the neuron's output.

**Q6. What is the difference between biological and artificial neurons?**

Biological neurons process biological signals, whereas artificial neurons process numerical inputs using mathematical calculations.

## 9. Day 02 Key Takeaways

- Neural networks learn patterns from data.
- Artificial neurons are inspired by biological neurons.
- Inputs represent numerical information.
- Weights determine input influence.
- Bias provides additional flexibility.
- Activation functions transform calculated values into outputs.
- Neural networks contain interconnected artificial neurons arranged in layers.

### Important Formula to Remember

Output = Activation(Σ XiWi + b)
