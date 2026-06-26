import tkinter as tk
from tkinter import messagebox
import random,time

N=4

class Puzzle:
    def __init__(self,root):
        self.root=root
        root.title("15 Puzzle Game")
        self.moves=0
        self.start=time.time()
        self.tiles=list(range(1,16))+[0]
        self.shuffle()

        top=tk.Frame(root); top.pack(pady=5)
        self.lm=tk.Label(top,text="Moves: 0"); self.lm.pack(side="left",padx=10)
        self.lt=tk.Label(top,text="Time: 00:00"); self.lt.pack(side="left",padx=10)

        self.f=tk.Frame(root); self.f.pack()
        self.btn=[]
        for i in range(16):
            b=tk.Button(self.f,width=4,height=2,font=("Arial",18),
                        command=lambda i=i:self.click(i))
            b.grid(row=i//4,column=i%4,padx=2,pady=2)
            self.btn.append(b)

        tk.Button(root,text="Restart",command=self.restart).pack(pady=8)
        self.draw(); self.tick()

    def shuffle(self):
        while True:
            random.shuffle(self.tiles)
            if self.solvable() and self.tiles!=list(range(1,16))+[0]:
                break

    def solvable(self):
        inv=0
        a=[x for x in self.tiles if x]
        for i in range(len(a)):
            for j in range(i+1,len(a)):
                if a[i]>a[j]: inv+=1
        blank_row_from_bottom=4-(self.tiles.index(0)//4)
        return (inv+blank_row_from_bottom)%2==0

    def draw(self):
        for i,v in enumerate(self.tiles):
            self.btn[i]["text"]="" if v==0 else str(v)

    def click(self,i):
        b=self.tiles.index(0)
        if (abs(i-b)==1 and i//4==b//4) or abs(i-b)==4:
            self.tiles[b],self.tiles[i]=self.tiles[i],self.tiles[b]
            self.moves+=1
            self.lm.config(text=f"Moves: {self.moves}")
            self.draw()
            if self.tiles==list(range(1,16))+[0]:
                t=int(time.time()-self.start)
                messagebox.showinfo("Winner",f"You solved it!\nMoves: {self.moves}\nTime: {t}s")

    def restart(self):
        self.moves=0
        self.start=time.time()
        self.lm.config(text="Moves: 0")
        self.tiles=list(range(1,16))+[0]
        self.shuffle()
        self.draw()

    def tick(self):
        s=int(time.time()-self.start)
        self.lt.config(text=f"Time: {s//60:02}:{s%60:02}")
        self.root.after(1000,self.tick)

root=tk.Tk()
Puzzle(root)
root.mainloop()
