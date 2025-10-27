from tkinter import *
from tkinter import ttk

janela = Tk()
janela.title("Loteria")
#janela.iconbitmap("dollar-coins.ico")
janela['bg']=("white")
janela.geometry('600x500+50+20')

label1 = Label(janela, fg = 'black', bg='white',text="Escolha a Loteria que deseja apostar")
label1.place(relx=0.3, rely=0.05)

# Lista opções do combo box
opcoes = ['Mega-Sena','Loto-Facil','Quina','Milionaria','Loto Mania','Time Mania','Dupla-Sena','Dia de Sorte','Super Sete']

combobox = ttk.Combobox(janela,values=opcoes)

combobox.place(relx = 0.35, rely = 0.1)


janela.mainloop()
