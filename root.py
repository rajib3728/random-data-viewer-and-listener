from tkinter import *
from tkinter import messagebox
import pandas as pd
import matplotlib.pyplot as plt
import random
import os
import winsound as ws

top = Tk()

top.geometry("500x500")
top.configure(bg='black')
top.resizable(False, False)
top.iconbitmap('icon.ico')


top.title("Random Data Visualization")
def datacount():
    try:
        df = pd.read_csv('data.csv')
        count = len(df)
       
        messagebox.showinfo("Data Count", f"Total data points: {count}")
    except FileNotFoundError:
        messagebox.showerror("Error", "Data not found")

def show1():
    try:

        df = pd.read_csv('data.csv')

        print(df.to_string()) 
        plt.scatter(df['x'], df['y'])
        plt.xlabel('x')
        plt.ylabel('y')
        plt.title('Scatter Plot of x vs y')
        plt.show()
    except FileNotFoundError:
        messagebox.showerror("Error", "Data not found")

def show2():
    try:
        df = pd.read_csv('data.csv')

        print(df.to_string()) 
        plt.bar(df['x'], df['y'])
        plt.xlabel('x')
        plt.ylabel('y')
        plt.title('Bar Plot of x vs y')
        plt.show()
    except:
        messagebox.showerror("Error", "Data not found")
def show3():
    try:

        df = pd.read_csv('data.csv')

        print(df.to_string()) 
        plt.plot(df['x'], df['y'])
        plt.xlabel('x')
        plt.ylabel('y')
        plt.title('Line Plot of x vs y')
        plt.show()
    except:
        messagebox.showerror("Error", "Data not found")
def show4():
    try:
        df = pd.read_csv('data.csv')

        print(df.to_string()) 
        plt.hist(df['y'], bins=20)
        plt.xlabel('y')
        plt.ylabel('Frequency')
        plt.title('Histogram of y')
        plt.show()
    except:
        messagebox.showerror("Error", "Data not found") 

def randgen():
    try:
        n=slider1.get()
        for i in range(n):
            with open("data.csv", "a") as f:
                if i == 0:
                    f.write("x,y\n")    
        
                f.write(f"{i},{random.randint(1, 100)}\n") 
        messagebox.showinfo("Success", "Data generated successfully")
    except:
        messagebox.showerror("Error", "Unable to generate data") 
def randdel():
    if os.path.exists("data.csv"):
        os.remove("data.csv")
        messagebox.showinfo("Success", "Data deleted successfully")
    else:
        messagebox.showinfo("Info", "File does not exist")  
def playsound():
    try:
        
        duration=slider.get()
        df = pd.read_csv('data.csv')
        for i in df['y']:
            
            freq=int(i)
            if freq<10:
                ws.Beep(freq*100,duration)
            else:
                ws.Beep(freq*10,duration)
    except:
        messagebox.showerror("Error","Some error occured!")
         


l1 = Label(top, text="Random Data Visualization", font=("Arial", 16), bg='black', fg='lightgreen')
l1.pack(pady=0)
img=PhotoImage(file="logo.png")
l2 = Label(top, image=img, bg='black')
l2.pack(pady=0)
   
B1 = Button(top, text ="Scatter Plot", bg='lightgreen', command = show1)
B1.place(x=50,y=50)
B2 = Button(top, text ="Bar Plot", bg='lightgreen', command = show2)
B2.place(x=150,y=50)
B3 = Button(top, text ="Line Plot", bg='lightgreen', command = show3)
B3.place(x=250,y=50)
B4 = Button(top, text ="Histogram", bg='lightgreen', command = show4)
B4.place(x=350,y=50)
B5 = Button(top, text ="Generate Random Data", bg='lightgreen', command = randgen)
B5.place(x=50,y=100)
B6 = Button(top, text ="Delete Data", bg='lightgreen', command = randdel)
B6.place(x=200,y=100)
B7 = Button(top, text ="Total Data Points", bg='lightgreen', command = datacount)
B7.place(x=290,y=100)
B8=B7 = Button(top, text ="Play Sound", bg='lightgreen', command = playsound)
B8.place(x=300,y=205)

l2=Label(top,text="Select Duration(ms)", bg='black', fg='lightgreen')
l2.place(x=50,y=170)
slider = Scale(
    top,
    from_=100,          # Minimum value
    to=500,           # Maximum value
    orient="horizontal",  # Horizontal orientation
    length=200,       # Length of the slider in pixels
    tickinterval=100,  # Show tick marks every 20 units
   # Step size (0.5 means half steps)
    # Function to call on change
  
)
slider.place(x=50,y=190)

# Label to display current slider value

# Set initial slider value
slider.set(200)

# Run the Tkinter event loop

l3=Label(top,text="Select Data Count", bg='black', fg='lightgreen')
l3.place(x=50,y=280)

slider1 = Scale(
    top,
    from_=100,          # Minimum value
    to=500,           # Maximum value
    orient="horizontal",  # Horizontal orientation
    length=200,       # Length of the slider in pixels
    tickinterval=100,  # Show tick marks every 20 units
   # Step size (0.5 means half steps)
    # Function to call on change
  
)
slider1.place(x=50,y=300)
slider1.set(100)



top.mainloop()