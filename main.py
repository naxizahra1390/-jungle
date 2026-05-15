from colorama import Fore ,Back,Style
from random import choices
from copy import deepcopy 

def create_jungle(n):
    return [choices("SFG",k=n) for _ in range (n)]

def colour_jungle():
    for rows in jungle: 
        for cell in rows:

            if cell == "S":
                print(Fore.BLACK + Back.WHITE + cell ,end = " ")

            elif cell == "F":
                print(Fore.CYAN + Back.RED + cell ,end = " ")

            else:
                print(Fore.WHITE + Back.GREEN + cell ,end = " ")

        print(Style.RESET_ALL)

def new_year():
    copy_j=deepcopy(jungle)
    for i,row in enumerate(jungle):
        for j,cell in enumerate (row):
            match cell:
                case "G":
                    if j+1 < len(row) and jungle[i][j+1] == "F":
                            copy_j[i][j] = "F"
                    
                    if i + 1 < len(row) and jungle [i+1][j] == "F" :
                            copy_j[i][j] = "F"
                
                    if j > 0 and jungle[i][j-1] == "F":
                            copy_j[i][j] = "F"

                    if i > 0 and jungle[i-1][j] == "F":
                            copy_j[i][j] = "F"

                case "F":
                         copy_j[i][j] = "S"
                    
                case "S":
                            copy_j[i][j] = "G"
    return copy_j
            
if __name__ == "__main__":
    count = 0
    size=int(input("enter a number:"))
    jungle=create_jungle(size)
    while True:
        colour_jungle()
        input("show next year ... ")
        jungle=new_year()
        count += 1
        if count == 3 :
            count = 0
            cont = input("Do you want to continue? Y/N:")
            
            if cont == "N" or cont == "n" or cont ==  "no":
                break

    
          

