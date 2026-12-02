def count_words(sentence):
    word_count={}
    words = sentence.split()
    for word in words:
        if word in word_count:
            word_count[word]+=1
        else :
            word_count[word]=1
    for word,count in word_count.items():
        print(f"{word} : {count}")
sentence = "GenAI is interesting and GenAI is powerful"
count_words(sentence)