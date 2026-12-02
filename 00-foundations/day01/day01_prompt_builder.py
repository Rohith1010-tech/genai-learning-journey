def create_prompt(topic, level):
    prompt = f"""
     Explain {topic} in a {level} level.

    Include:
    1. Definition
    2. Real-world example
    3. Advantages
    4. Practical application
    """ 
    return prompt 

topic = input("Enter the topic you want to learn about: ")
level = input("Enter the level of explanation (beginner, intermediate, advanced): ")
prompt = create_prompt(topic, level)
print(prompt)
