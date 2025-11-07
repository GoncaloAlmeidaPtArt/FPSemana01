nomeUm = str(input())
ataqueUm = int(input())
defesaUm = int(input())
nomeDois = str(input())
ataqueDois = int(input())
defesaDois = int(input())
nomeTres = str(input())
ataqueTres = int(input())
defesaTres = int(input())

statusUm = (ataqueUm, defesaUm)
statusDois = (ataqueDois, defesaDois)
statusTres = (ataqueTres, defesaTres)

ListaListada = [
                [nomeUm, statusUm],
                [nomeDois, statusDois],
                [nomeTres, statusTres]
                ]

print(ListaListada)

if(ataqueUm > ataqueDois and ataqueUm > ataqueTres):
    print("Ataque " + str(nomeUm) + " " + str(ataqueUm))

elif(ataqueDois > ataqueUm and ataqueDois > ataqueTres):
    print("Ataque " + str(nomeDois) + " " + str(ataqueDois))

elif(ataqueTres > ataqueDois and ataqueTres > ataqueUm):
    print("Ataque " + str(nomeTres) + " " + str(ataqueTres))

elif(ataqueUm == ataqueDois and ataqueUm > ataqueTres):
    print("Ataque " + str(nomeUm) + " " + str(ataqueUm))

elif(ataqueUm == ataqueTres and ataqueUm > ataqueDois):
    print("Ataque " + str(nomeUm) + " " + str(ataqueUm))

elif(ataqueDois == ataqueTres and ataqueDois > ataqueUm):
    print("Ataque " + str(nomeDois) + " " + str(ataqueDois))

elif(ataqueDois == ataqueTres and ataqueDois == ataqueUm):
    print("Ataque " + str(nomeUm) + " " + str(ataqueUm))


if(defesaUm > defesaDois and defesaUm > defesaTres):
    print("Defesa " + str(nomeUm) + " " + str(defesaUm))

elif(defesaDois > defesaUm and defesaDois > defesaTres):
    print("Defesa " + str(nomeDois) + " " + str(defesaDois))

elif(defesaTres > defesaDois and defesaTres > defesaUm):
    print("Defesa " + str(nomeTres) + " " + str(defesaTres))

elif(defesaUm == defesaDois and defesaUm > defesaTres):
    print("Defesa " + str(nomeUm) + " " + str(defesaUm))

elif(defesaUm == defesaTres and defesaUm > defesaDois):
    print("Defesa " + str(nomeUm) + " " + str(defesaUm))

elif(defesaDois == defesaTres and defesaDois > defesaUm):
    print("Defesa " + str(nomeDois) + " " + str(defesaDois))

elif(defesaDois == defesaTres and defesaDois == defesaUm):
    print("Defesa " + str(nomeUm) + " " + str(defesaUm))