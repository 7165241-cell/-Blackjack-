from data.game_card import card
from Functions.wan_card import card_one
from Functions.input_player import player_name
from Functions.big_twenty_one import twenty_one
from Functions.small_card import small
def main():
    name = player_name()
    Deck_cards = card()
    cont_plyer = 0
    cont_computer =0
    add_plyer = []
    add_computer = []
    plyar = card_one(Deck_cards),card_one(Deck_cards)
    computer = card_one(Deck_cards),card_one(Deck_cards)

    for i in plyar:
        cont_plyer += i
    while True:

        if twenty_one(cont_plyer) == False:
            print(f"""
            === Blackjack ===
            Your hand: {plyar},{add_plyer} 
            Total : {cont_plyer}

            computer hand : {computer} ,{add_computer}
            Total : {cont_computer}
            You lost; the computer won. {cont_plyer}""")
            break

        elif twenty_one(cont_plyer) == True:
            add_card = input(f"Your card total is: {cont_plyer}  Would you like to add more cards  y/n ?")
            if add_card == "y":
                addi = card_one(Deck_cards)
                if addi ==1:
                    if cont_plyer <= 10:
                        cont_plyer +=10
                        add_plyer.append(10)
                    else:
                        cont_plyer +=1
                        add_plyer.append(1)
                else:
                    add_plyer.append(addi)
                    cont_plyer += addi
                continue
            elif add_card == "n":
                for car in computer:
                    cont_computer += car
                if cont_computer > 21:
                    print(f"""
                    === Blackjack ===
                    Your hand: {plyar},{add_plyer} 
                    Total : {cont_plyer}
        
                    computer hand : {computer},{add_computer} 
                    Total : {cont_computer}
                    You won; the computer failed.""")
                    break
                else:
                    if small(cont_computer) == True:
                        add_com = card_one(Deck_cards)
                        if add_com == 1:
                            if cont_computer <= 10:
                                cont_computer += 10
                                add_computer.append(10)
                            else:
                                cont_computer +=1
                                add_computer.append(1)
                        else:
                            add_computer.append(add_com)
                            cont_computer += add_com
                        
                    if small(cont_computer) == False:
                        if twenty_one(cont_computer) == False:
                            print(f"""
                            === Blackjack ===
                            Your hand: {plyar},{add_plyer} 
                            Total : {cont_plyer}
                
                            computer hand : {computer} ,{add_computer}
                            Total : {cont_computer}
                            You lost; the computer won. {cont_plyer}""")
                            break
        if cont_computer > cont_plyer:
            print(f"""
            === Blackjack ===
            Your hand: {plyar},{add_plyer} 
            Total : {cont_plyer}

            computer hand : {computer},{add_computer} 
            Total : {cont_computer}
            A computer won.""")
            break
        elif cont_plyer > cont_computer:
            print(f"""
            === Blackjack ===
            Your hand: {plyar},{add_plyer} 
            Total : {cont_plyer}

            computer hand : {computer},{add_computer} 
            Total : {cont_computer}
            {name} You won. """)
            break
        elif cont_computer == cont_plyer:
            print(f"""
            === Blackjack ===
            Your hand: {plyar},{add_plyer} 
            Total : {cont_plyer}

            computer hand : {computer},{add_computer} 
            Total : {cont_computer}
            draw""")
            break
        
        
if __name__ == '__main__':
    main()