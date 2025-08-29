import random

question_list = []

for i in range(0, 10):
    a = 1
    while (a % 2) == 1: 
        a = random.randint(4, 120)
    sentence = random.choice([f"What is {a} halved?", f"Calculate {a} ÷ 2", f"Find half of {a}"])
    question_list.append(sentence)

for i in range(0, 10):
    a = random.randint(4, 120)
    sentence = random.choice([f"What is {a} halved?", f"Calculate {a} ÷ 2", f"Find half of {a}"])
    question_list.append(sentence)

random.shuffle(question_list)

for sentence in question_list:
    print(sentence)