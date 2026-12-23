
import secrets
import string

print("=" * 40)
print("          GERADOR DE SENHAS")
print("=" * 40)

while True:
    print("\nVamos criar uma nova senha!")

    letras = input("\nDeseja incluir letras? (sim/nao): ").lower()
    numeros = input("Deseja incluir números? (sim/nao): ").lower()
    simbolos = input("Deseja incluir símbolos? (sim/nao): ").lower()

    caracteres = ""

    if letras == "sim":
        caracteres += string.ascii_letters

    if numeros == "sim":
        caracteres += string.digits

    if simbolos == "sim":
        caracteres += string.punctuation

    if caracteres == "":
        print("\nEscolha pelo menos uma opção!")
        continue

    senha = ""

    for i in range(16):
        senha += secrets.choice(caracteres)

    print("\nSua nova senha:", senha)

    continuar = input("\nDeseja gerar outra senha? (sim/nao): ").lower()

    if continuar != "sim":
        print("\nPrograma encerrado!")
        break
