from psutil import process_iter


def compte(chaine):
    indx = 0
    for i in chaine:
        indx = indx + 1
    return indx

def voy(chaine):
    compte = 0
    voy = ["a","e","i","o","u","y"]
    for i in chaine:
        for j in voy:
            if i == j:
                compte = compte + 1
    return compte

def test_wagon(chaine):
    chaine_test = "wagon"
    test = False
    indx_chaine_test,cmpt, index = 0, 0, 0
    for i in chaine:
        print(i,indx_chaine_test,cmpt,index )
        if i == chaine_test[indx_chaine_test]:
            indx_chaine_test = indx_chaine_test + 1
        else:
            indx_chaine_test = 0
        if not test:
            index += 1
        if indx_chaine_test == 3:
            if chaine[index+1] == chaine_test[4]:
                test = True
                cmpt += 1
                indx_chaine_test = 0
            else:
                indx_chaine_test = 0
    if test:
        return index,cmpt
    else:
        return -1,-1


def fct():
    chaine = str(input("Donner votre phrase : "))
    chaine = chaine.lower()
    chaine = chaine[:-1]
    chaine_contract = chaine.replace(" ","")
    nb = compte(chaine_contract)
    prct_voy = (voy(chaine)/nb)*100
    presece,nb_fois = test_wagon(chaine)
    if presece == -1:
        presece = False
    print(f"La chaine de caractere fait {nb} de caractere, contient {round(prct_voy,2)} % de voyelle et le retrouve {nb_fois} dedans dont la 1er fois en {presece}eme position.")

fct()