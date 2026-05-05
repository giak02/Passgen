import random 
import string

def pass_semplice():
    caratteri_pass = string.ascii_letters + string.digits
    password = ""

    for _ in range(8):
        password += random.choice(caratteri_pass)

    return password

def pass_complicata():
    caratteri_pass = string.printable
    password = ""

    for _ in range(20):
        password += random.choice(caratteri_pass)

    return password

scelta = input("Inserisci il tipo di password: ").lower()   #semplice o complicata

if scelta == "semplice":
    print("Password", pass_semplice())

elif scelta == "complicata":
    print("Password: ", pass_complicata())

else:
    print("errore")