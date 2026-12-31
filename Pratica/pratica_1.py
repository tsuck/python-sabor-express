
# Exercicio 1
# numero = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# nomes = ['Ana', 'Bruno', 'Carlos', 'Daniela']
# ano = [1997, 2026]



# Exercicio 2
# lista = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 'Ana', 'Bruno', 'Carlos', 'Daniela', 1997, 2026]

# for item in lista:
#     print(item)



# Exercicio 3
# impares = 0
# for n in numero:
#     if n % 2 != 0:
#         impares += n
# print(impares)

# Exercicio 4
# for nun in range(10, 0, -1):
#     print(nun)


# Exercicio 5
# numero_1 = int(input("Digite um número: "))
# for mul in range(1, 11):
#     print((numero_1 * mul))



# Exercicio 6
# numeros = [10, 5, 8, 3, 7]
# soma = 0

# try:
#     for n in numeros:
#         soma += n
#     print(f"Soma dos elementos: {soma}")
# except:
#     print("Ocorreu um erro: ")


#Exercicio 7
valores = [15, 20, 25, 30]
soma = 0

try:
    for v in valores:
        soma += v
    media = soma / len(valores)
    print(f"Média dos valores: {media}")
except ZeroDivisionError:
    print("A lista está vazia, não é possível calcular a média.")
except Exception as e:
    print("Ocorreu um erro: ")