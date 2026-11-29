import random
def card():
    new_card = []
    for i in range(1,4):
        for i in range(1,14):
            new_card.append(i)
    random.shuffle(new_card)
    return new_card
