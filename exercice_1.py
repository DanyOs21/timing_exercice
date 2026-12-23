import time





def user_choice():
        choice = input('1: Oeufs à la coque 3 minutes \n2: Oeufs mollets 6 minutes \n3: Oeufs durs 9 minutes\nChoissisez la cuisson: ')
        choice_int = int(choice)
        time = 0
        if choice_int == 1:
                    time = 70
                    print('Vous avez choisi oeufs à la coque')
        elif choice_int == 2:
                        time = 6*60
                        print('Vous avez choisi oeufs mollets')
        elif choice_int == 3:
                        time = 9*60
                        print('Vous avez choisi oeufs durs')
        else: 
                        print('Vous devez entrer 1 / 2 / 3')
        return time

timer = user_choice()
minutes = timer//60
secondes = timer-minutes*60

def show_time():
                print(f"Temps restant: {minutes:02d}:{secondes:02d}", end="", flush=True)

def show_points():
    global timer,minutes,secondes
    for i in range(10):
        time.sleep(1)
        print(".", end="", flush= True)
        secondes = secondes - 1
        if secondes == 0:
                minutes = minutes - 1
                secondes = 60
        elif timer == 0:
                break
        else:
                timer = timer - 1             

while timer != 0 :
    if timer == 0:
            break
    else:
            show_time()
            show_points()
    print("")
    print("Fin de cuisson.")

