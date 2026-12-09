from random import *


def minuscule(password): #on vérifie si le mot de passe contient une minuscule
    for i in password:
        if i.islower():
            return True
    return False

def majuscule(password): #on vérifie si le mot de passe contient une majuscule
    for i in password:
        if i.isupper():
            return True
    return False

def chiffre(password): #on vérifie si le mot de passe contient un chiffre
    for i in password:
        if i.isdigit():
            return True
    return False

def special(password): #on vérifie si le mot de passe contient un caractère spécial
    for i in password:
        if not i.isalnum():
            return True
    return False

def longueur(password): #on vérifie si le mot de passe contient plus de 8 caractères 
    if len(password)>8:
        return True
    return False

def force(password): #pour chaque critère rempli, on ajoute 1 au score du mot de passe
    score=0
    if minuscule(password)==True:
        score+=1
    if majuscule(password)==True:
        score+=1
    if chiffre(password)==True:
        score+=1
    if special(password)==True:
        score+=1
    if longueur(password)==True:
        score+=1

    return score #et on retourne le score final du mot de passe


def analyse(password): #On regarde le résultat de force() et on affiche le score du mot de passe
    if len(password)==0: #On verifie si le mot de passe est vide
        print("Mot de passe vide")
        return "Empty"
    score=(force(password))
    if score<=2:
        print("Score:",score ,"/ 5")
        return "Weak"
    elif score<=4:
        print("Score:",score ,"/ 5")
        return "Medium"
    else:
        print("Score:",score ,"/ 5")
        return "Strong"
        

def generer_mdp():
    caracteres = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789!@#$%^&*()_+-/"
    longueurmdp=randint(0,16)
    mdp=""
    for i in range (longueurmdp):
        mdp+=caracteres[randint(0, len(caracteres)-1)]

    return mdp

Play=True
while Play:
    password = generer_mdp()
    print(password)
    print(analyse(password))
    reponse = input("Refaire un mot de passe ? (oui/non) : ").lower()
    if reponse != "oui":
        Play=False


