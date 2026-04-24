texto = input("Escreva algo:")
VOGAIS = "AEIOU"

for letra in texto:
    if letra.upper() in VOGAIS:
        print(letra,end=" ")


print("sei la" end=f"ola {texto}")