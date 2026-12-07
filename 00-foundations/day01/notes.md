Day 1 — GenAI foundations and GitHub setup

Today's objectives:
1. Understand the relationship between AI, ML, Deep Learning and Generative AI.
2. Understand what LLMs and foundation models are.
3. Understand how an LLM generates a response.
4. Create your GitHub repository.
5. Write your first GenAI Python practical.
6. Start IBM Module 1.

Part 1 — Theory: Understand GenAI from the beginning
1. What is Artificial Intelligence (AI)?
Artificial Intelligence is a technology that enables computers to perform tasks that normally require human intelligence.

Examples:
- Recognizing faces.
- Understanding spoken language.
- Recommending movies.
- Detecting spam emails.
- Answering questions.
Imagine you have a mobile phone.

When your phone recognizes your face and unlocks, it is using AI technology.

<img width="1400" height="933" alt="image" src="https://github.com/user-attachments/assets/6c1c01d7-f099-48f0-84b1-910e4cdec4c3" />

medium.com


Remember: AI is the broad field. Generative AI is one part of AI.


2. What is Machine Learning (ML)?

Machine Learning is a subset of AI.

Instead of programming every rule manually, we provide data to a computer so that it can learn patterns and make predictions.

Example: Email spam detection.

Imagine we provide 10,000 emails to a machine learning model.
- Some emails are spam.
- Some emails are genuine.
- The model learns patterns from these examples.
- When a new email arrives, it predicts whether it is spam.

<img width="2315" height="1400" alt="image" src="https://github.com/user-attachments/assets/2d3e4d31-d6db-41c4-97f0-83df7f8a24ed" />


realpython.com


The important concept is that the model learns patterns from data.

Other examples:
- House price prediction.
- Fraud detection.
- Customer churn prediction.
- Movie recommendations.
3. What is Deep Learning?
  
Deep Learning is a subset of Machine Learning.

It uses artificial neural networks with multiple layers to learn complex patterns.

Think about how humans learn to recognize objects.

When you see a cat, your brain recognizes different features:
- Shape.
- Eyes.
- Ears.
- Fur.
- Overall appearance.
Deep learning models can learn similar types of patterns from large amounts of data.

<img width="1120" height="631" alt="image" src="https://github.com/user-attachments/assets/6e968a72-9330-4d84-ba38-487b47e98c40" />

ibm.com


Examples:
- Image recognition.
- Speech recognition.
- Language understanding.
- Object detection.
4. What is Generative AI?
  
This is one of the most important concepts in our course.

Generative AI is a type of AI that can generate new content based on patterns learned during training.

It can generate:
- Text.
- Images.
- Audio.
- Video.
- Computer code.
Examples:
Tool	What it generates
ChatGPT	Text and code
DALL·E	Images
Whisper-based applications	Speech transcription
Music generation models	Music/audio


<img width="980" height="653" alt="image" src="https://github.com/user-attachments/assets/34aa002b-b2ce-4adb-a6b9-891623aeb584" />


orrconsulting.ai


Practical example

Suppose you enter this prompt:

Write a Python program to calculate factorial.


A Generative AI model can generate the Python code based on patterns it learned during training.

Unlike a traditional spam classifier, which primarily predicts a category, a generative model produces new content.

5. Understand the relationship between all four
   
This is an important interview question.
Artificial Intelligence (AI)

Broad field of intelligent computer systems


Machine Learning (ML)

Learning patterns from data


Deep Learning (DL)

Learning with multilayer neural networks


Generative AI

Generating new content using learned patterns

Simplified learning hierarchy. Generative AI is not exclusively limited to deep learning, although modern generative AI is largely powered by deep learning.
Make sure you understand this relationship before moving ahead.

6. What are Foundation Models?

A Foundation Model is a model trained on broad and large datasets that can be adapted for many different tasks.

For example, imagine a model trained on a large amount of text.

It can be adapted to perform:

- Question answering.
- Summarization.
- Translation.
- Text generation.
- Code generation.
  
Instead of creating a completely new model for every task, developers can use an existing foundation model.

Examples include:
- GPT models.
- Llama models.
- Gemma models.
- Mistral models.

<img width="1440" height="863" alt="image" src="https://github.com/user-attachments/assets/07f677ab-d0a8-4fda-ac47-7ccab2da960b" />


api.samsungmobilepress.com


Important distinction:
- Foundation model: A broadly trained model that can support different applications.
- LLM: A language-focused model that processes and generates text.
- Not every foundation model is an LLM. Some foundation models work with images, audio or multiple types of data.
7. What is an LLM?
  
LLM stands for Large Language Model.

It is a model trained on large amounts of text to understand and generate language.

For example:

You ask:
What is Python?


The LLM processes your input and generates an answer.

But how does it generate that answer?

This leads to our next concept.

8. How does an LLM generate a response?

At a simplified level, an LLM works through the following process:

User prompt

"Explain Generative AI"


Tokenization

Converts text into tokens


Model processing

Processes token representations and context


Next-token prediction

Calculates possible next tokens


Generated response

Produces the answer token by token


Let's understand three important words.

Token: A piece of text processed by the model. It may be a complete word, part of a word, punctuation or another text unit.

For example:
I love Python.


A tokenizer might split this into tokens such as:
["I", " love", " Python", "."]


This is only an illustrative tokenization; actual token boundaries depend on the tokenizer.

Context window: The amount of input and generated content a model can consider within a single processing context. Its capacity depends on the model.

Next-token prediction: The model calculates probabilities for possible next tokens and selects one according to its generation settings. It repeats this process to generate a response.

This is a simplified explanation. Later, we'll study Transformers, attention and embeddings in detail.
