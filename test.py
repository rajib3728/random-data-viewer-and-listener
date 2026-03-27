import random
for i in range(500):
    with open("data.csv", "a") as f:
        if i == 0:
            f.write("x,y\n")    
        
        f.write(f"{i},{random.randint(1, 100)}\n")