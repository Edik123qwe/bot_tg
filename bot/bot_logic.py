import random

def gen_pass(pass_length):
    elements = "+-/*!&$#?=@<>123456789"
    password = ""
    for i in range(pass_length):
        password += random.choice(elements)
    return password

def coin():
    comp = random.randint(1,2)
    if comp == 1:
        return 'орел'
    else:
        return 'решка'
