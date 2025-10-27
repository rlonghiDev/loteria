from tkinter import *
janela = Tk()
janela.title("Biblioteca")
janela.iconbitmap("books.ico")
janela['bg']=('#FFEFD5') #PapayaWhip  //  https://www.homehost.com.br/blog/tutoriais/tabela-de-cores-html/
janela.geometry('500x400+50+20')
Etiqueta1 = Label(janela, height=10,width=40,text="Olá pessoal",cursor = 'dot',bg = '#FFEFD5')
Etiqueta1.pack()
Etiqueta2 = Label(janela, height=10, width=40, fg = 'red', bg = '#FFEFD5', text = 'Olá pessoal',relief='groove')
Etiqueta2.pack()

janela.mainloop()