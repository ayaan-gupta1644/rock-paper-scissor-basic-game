import random
while True:
    inp=int(input("Enter 1 to play, 2 to exit: "))
    if(inp==1):
        win=0
        loss=0
        for i in range(0,3):
            opt=int(input("Enter 1 for rock, 2 for paper, 3 for scissors: "))
            resp=random.randint(1,3)
            if(resp==opt):
                print("TIE!")
            elif((resp==1 and opt==2) or (resp==2 and opt==3) or (resp==3 and opt==1)):
                print("You WIN!")
                win+=1
            elif((resp==1 and opt==3) or (resp==2 and opt==1) or (resp==3 and opt==2)):
                print("You LOSE!")
                loss+=1
        print(f"Your final score is {win}:{loss}")
        if(win>loss):
            print("You WIN the series!")
        elif(win==loss):
            print("The series ends in a TIE!")
        else:
            print("You LOSE the series!")
    elif(inp==2):
        print("Thank you for playing!")
        break
    else:
        print("Invalid input, please try again!")