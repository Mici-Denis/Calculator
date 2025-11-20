import math
import operator
import os.path
from functools import reduce


def calculator(alegere,rezultat=None, istoric=None):
    '''Prin returnarea sumei, diferentri, ...., inseamna ca rezultatul va primi valoarea lor pentru urmatorul calcul'''
    if istoric is None:
        istoric=[]
    try:
        valori=tuple(input("Introduceti valorile: ").split())
    except ValueError:
        print("Introduceti numere valide")
    if alegere == str(1):
        if rezultat is None:
            suma=sum(float(valoare) for valoare in valori)
            calc_str="+".join(valori) + f" ={suma}"
        else:
            suma=rezultat+ sum(float(valoare) for valoare in valori)
            calc_str=f"{rezultat} + {'+'.join(valori)} = {suma}"
        istoric.append(calc_str)
        print(f"Rezultatul adunarii este: {suma}")
        return suma,istoric

    elif alegere == str(2):
        if rezultat is None:
            diferenta= float(valori[0])
            diferenta -= sum(float(valoare) for valoare in valori[1:])
            calc_str='-'.join(valori) + f"= {diferenta}"
        else:
            diferenta=rezultat - sum(float(valoare) for valoare in valori)
            calc_str= f"{rezultat} - {'-'.join(valori)} = {diferenta}"

        istoric.append(calc_str)
        print(f"Rezultatul scaderii este: {diferenta}")
        return diferenta,istoric

    elif alegere == str(3):
        if rezultat is None:
            produs = math.prod(float(valoare) for valoare in valori)
            calc_str='*'.join(valori) + f"= produs"
        else:
            produs= rezultat * math.prod(float(valoare) for valoare in valori)
            calc_str= f"{rezultat} * {'*'.join(valori)} = {produs}"
        istoric.append(calc_str)
        print(f"Rezultatul inmultirii este {produs}")
        return produs,istoric
    else:

        try:
            if rezultat is None:
                 rez=reduce(operator.truediv, (float(valoare) for valoare in valori))
                 calc_str= '/'.join(valori) + f"={rez}"
            else:
                rez=rezultat/ reduce(operator.truediv, (float(valoare) for valoare in valori))
                calc_str=f"{rezultat} / {'/'.join(valori)} = {rez}"
            istoric.append(calc_str)
            print(f"Rezultatul impartirii este {rez}")
            return rez,istoric
        except ZeroDivisionError as e:
            print(f"Impartire la zero! {e}")


def incarca_istoric(fisier="istoric.txt"):
    '''Incarc din fisier istoricul intr-o variabila'''
    if os.path.exists(fisier):
        try:
             with open (fisier,'r') as wr:
                 return [linie.strip() for linie in wr.readlines()]
        except FileNotFoundError:
            print("Eroare la incarcarea fisierului")
    return[]

def salveaza_istoric(istoric,fisier='istoric.txt'):
    '''Incarc istoricul in fisier'''
    try:
        with open(fisier,'a') as wf:
            if istoric:
                wf.write(istoric[-1]+'\n')
                print("Istoricul a fost incarcat cu succes")
    except Exception as e:
        print(f"Fisierul nu a putut fi incarcat {e}")

def afisare_istoric(istoric):
    for rand,linie in enumerate (istoric,1):
        print(f"{rand}: {linie}")
def sterge_istoric(fisier='istoric.txt'):
    if os.path.exists(fisier):
        os.remove(fisier)
    print("Fisierul a fost sters")


def main():
    meniu= [' Apasati 1 pentru suma',
           'Apasati 2 pentru diferenta',
           'Apasati 3 pentru produs',
           "Apasati 4 pentru impartire",
            "Apasa 5 pentru a reseta rezultatul",
            "Apasa 6 pentru a visualiza istoricul",
            "Apasa 7 pentru a sterge istoricul"
            "Tastati EXIT pentru iesire"
            ]
    print('\n'.join(meniu))
    varianta= input("Alegeti varianta: ")
    rezultat=None
    istoric=incarca_istoric()
    while varianta.lower() != 'exit':
        if varianta == str(5):
            rezultat=None
        elif varianta == str(6):
            istoric=incarca_istoric()
            afisare_istoric(istoric)
        elif varianta == str(7):
           istoric= sterge_istoric()
        elif varianta.lower() !='exit' and int(varianta)<1 or int(varianta)>7:
            print("Introduceti o varianta din cele mentionate! ")
        else :
            rezultat,istoric=calculator(varianta,rezultat, istoric)
            salveaza_istoric(istoric)
        varianta=input("Alegeti varianta: ")

    print("La revedere!")

if __name__ == "__main__":
    main()