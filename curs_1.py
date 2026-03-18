# x = 52 # int
# y = 22.2 # float
# z = "22" # str
# w = True # bool

# # functii de conversie: int(), float(), str(), bool()


# print("Hello World!")

# nume = input("Cum va numiti?")

# text_de_afisat = "Salut " + nume

# print(text_de_afisat)



nr_1 = float(input("Introduceti primul numar: "))
nr_2 = float(input("Introduceti al doilea numar: "))
operatie = input("Introduceti operatia: ")


# and - echivalentul && din C++
# or - echivalentul || din C++


if operatie == "+":
    rezultat = nr_1 + nr_2
    print("Suma celor doua numere este: " + str(rezultat))
elif operatie == "-":
    rezultat = nr_1 - nr_2
    print("Diferenta celor doua numere este: " + str(rezultat))
elif operatie == "*":
    rezultat = nr_1 * nr_2
    print("Produsul celor doua numere este: " + str(rezultat))
elif operatie == "/" and nr_2 != 0:
    rezultat = nr_1 / nr_2
    print("Catul celor doua numere este: " + str(rezultat))    
else:
    print("Nu ati introdus o operatie valida!")

    






    





    








































