# Script de generation de mot de passe aleatoire

import random
import string

def generate_password(length):
    characters = string.ascii_letters + string.digits
    password = ""
    for i in range(length):
        password += random.choice(characters)
    return password

print(generate_password(10))
