#variaveis
nota = float(input("Digite sua nota: "))
if nota >= 9:
    print("Conceito A - Excelente!")
elif nota >= 7:
    print("Conceito B - bom")
elif nota >= 5:
    print("Conceito C - Regular")
else:
    print("Conceito D - Reprovado")