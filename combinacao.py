from random import choice, sample
from datetime import datetime

combinacoes = int(input("Digite o número de jogos/combinações que deseja\n"))
# print("""
#       Escolha o tipo de loteria que deseja apostar (Loterias Caixa): 
      
#       1 - Mega-Sena  -> 1 - 60 [6]
#       2 - Quina -> 1 - 80 [5]
#       3 - Loto Fácil -> 1 - 25 [11]
#       4 - Loto Mania
#       5 - Time Mania 
      
#       """)


max_num = int(input("Digite 80 para quina ou 60 para Mega-Sena\n"))
num_de_componentes = int(input("Informe o quantos números cada combinação deve conter\n"))
repeticoes = int(input("Informe a quantidade de ciclos de aleatoriedade deseja que o programa realize\n"))

#print(choice(range(0,61)))
combinacao = []
x = 0
filename = ""
linha = ""

for c in range(0,repeticoes):
    
    for i in range(0,combinacoes):
        
        combinacao = sample(range(1,(max_num + 1)),num_de_componentes)
        combinacao.sort()
        
        if c < 1 and filename == "":
            filename = datetime.now()
            filename = str(filename)+".txt"
            print("\n",filename,"\n")
            with open(filename,"wt",encoding="utf-8") as f:
                f.writelines(linha) 
            
            
        if c < 1:
            x += 1
            linha1 = str(x)+"-"+str(combinacao)
            linha = str(x)+"-"+str(combinacao)+"\n"
            print(linha1)
            with open(filename,"at",encoding="utf-8") as f:
                f.writelines(linha)          
            combinacao.clear()
            
exit(0)
            
        
        