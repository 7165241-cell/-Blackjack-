# from data.game_card import card
def card_one(Deck_cards):
    deck_cards=Deck_cards
    card_list=[]
    card_list = deck_cards.pop()
    if card_list == 11 or card_list == 12 or card_list == 13:
        card_list = 10
    return card_list





