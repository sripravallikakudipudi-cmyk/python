card=[]
while True:
    print("_____________________________________________")
    print("1.add items to the list(like add card)")
    print("2.view the items in the list" )
    print("3.remove the items from the list (like remove item for the addcard)")
    print("4.TO view the length of the item ")
    print("5.exit")
    print("_____________________________________________")
    choice=int(input("enter the choice:"))
    if choice == 1:
        item=(input("enter the item name to add card:"))
        card.append(item)
        print("{} is addcard successfully".format(item))
    elif choice == 2:
        if card==[]:
            print("list is empty please add the item to the list")
        else:
             print("the items in your add card is:")
             print(card)
    elif choice == 3:
        if card==[]:
                    print("list is empty please add the item to the list")
        else:
             removeitem=(input("enter the item name to remove from the add card:"))

             if removeitem in card:
                  card.remove(removeitem)
                  print("{} is removed successfully".format(removeitem))
             else:
                  print("item is not found in the add card")         
    elif choice == 4:
        print("the length of the item in the add card is:")
        print(len(card))
    elif choice == 5:
        print("thank you for shopping with us")
        break
    else:
        print("invalid choice please enter the valid choice")