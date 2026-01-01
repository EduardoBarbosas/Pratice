convertRatio = 2.20462

def lb_to_kg_convert():
   lbNum = int(input("Enter a number in lbs: "))
   result =  lbNum / convertRatio
   print(f"{lbNum} is equal to {result} in kilos. (≧◡≦)")


def Kg_to_lbs_convert():
   kgnum = int(input("Enter a number in kg: "))
   result =  kgnum * convertRatio
   print(f"{kgnum} is equal to {result} in pounds. (≧◡≦)")


def main_menu():
    while True:
        print("\n--- WHEIGHT CONVERT MENU ---")
        print("1. lBS TO KG")
        print("2. KG TO LBS")
        print("3. Exit")
        
        choice = input("Select an option (1-3): ")

        if choice == '1':
            print("You chose: LBS TO KG (*^ -^*)")
            Kg_to_lbs_convert()
            
        elif choice == '2':
            print("You chose: KG TO LBS (*^ -^*)")
            # Call your summary function here
            lb_to_kg_convert()
        elif choice == '3':
            print("Goodbye! ヾ(＠＾▽＾＠)ﾉ")
            break  # This exits the loop and ends the program
            
        else:
            print("Invalid choice, please try again. ᕙ(⇀‸↼‶)ᕗ")

main_menu()




