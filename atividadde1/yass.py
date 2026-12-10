

# # Solicita a quantidade de alunos
# quantidade = int(input("Digite a quantidade de alunos: "))

# # Variáveis para armazenar os resultados
# soma = 0
# maior_nota = 0
# menor_nota = 10
# aprovados = 0
# reprovados = 0

# # Laço for para cadastrar as notas
# for i in range(1, quantidade + 1):

#     nota = float(input(f"Digite a nota do aluno {i}: "))

#     # Soma das notas
#     soma += nota

#     # Verifica a maior nota
#     if nota > maior_nota:
#         maior_nota = nota

#     # Verifica a menor nota
#     if nota < menor_nota:
#         menor_nota = nota

#     # Verifica aprovação ou reprovação
#     if nota >= 7:
#         aprovados += 1
#     else:
#         reprovados += 1

# # Exibe os resultados
# print("\n===== RESULTADO DA TURMA =====")
# print(f"Média da turma: {media:.2f}")
# print(f"Maior nota: {maior_nota}")
# print(f"Menor nota: {menor_nota}")
# print(f"Alunos aprovados: {aprovados}")
# print(f"Alunos reprovados: {reprovados}")

# print("==============================")
# ```

# ## Exemplo de execução

# Considerando uma turma com 5 alunos:

# text

# ```text
# Digite a quantidade de alunos: 5

# # Digite a nota do aluno 1: 8
# # Digite a nota do aluno 2: 6
# # Digite a nota do aluno 3: 9
# # Digite a nota do aluno 4: 5
# # Digite a nota do aluno 5: 7

# # ===== RESULTADO DA TURMA =====
# # Média da turma: 7.00
# # Maior nota: 9.0
# # Menor nota: 5.0
# # Alunos aprovados: 3
# # Alunos reprovados: 2

# # SISTEMA DE PEDIDOS - LANCHONETE

# # total = 0
# # desconto = 0

# # while True:

# #     print("\n===== LANCHONETE =====")
# #     print("1 - Adicionar pedido")
# #     print("2 - Consultar total da conta")
# #     print("3 - Calcular desconto")
# #     print("4 - Finalizar pedido")

# #     opcao = int(input("Escolha uma opção: "))

# #     if opcao == 1:
#         valor = float(input("Digite o valor do produto: R$ "))
#         total += valor
#         print("Pedido adicionado com sucesso!")

#     elif opcao == 2:
#         print(f"Total da conta até o momento: R$ {total:.2f}")

#     elif opcao == 3:
#         if total >= 100:
#             desconto = total * 0.10
#             print(f"Desconto de 10%: R$ {desconto:.2f}")
#         else:
#             desconto = 0
#             print("Não há desconto disponível.")
#             print("O desconto é concedido para compras a partir de R$ 100,00.")

#     elif opcao == 4:
#         if total >= 100:
#             desconto = total * 0.10
#         else:
#             desconto = 0

#         valor_final = total - desconto

#         print("\n===== FECHAMENTO DO PEDIDO =====")
#         print(f"Valor total: R$ {total:.2f}")
#         print(f"Desconto: R$ {desconto:.2f}")
#         print(f"Valor final: R$ {valor_final:.2f}")
#         print("Obrigado pela preferência!")
#         break

#     else:
#         print("Opção inválida! Tente novamente.")
# ```

# ## Exemplo de execução

# text

# ```text
# ===== LANCHONETE =====
# 1 - Adicionar pedido
# 2 - Consultar total da conta
# 3 - Calcular desconto
# 4 - Finalizar pedido

# Escolha uma opção: 1
# Digite o valor do produto: R$ 60
# Pedido adicionado com sucesso!

# Escolha uma opção: 1
# Digite o valor do produto: R$ 50
# Pedido adicionado com sucesso!

# Escolha uma opção: 2
# Total da conta até o momento: R$ 110.00

# Escolha uma opção: 3
# Desconto de 10%: R$ 11.00

# Escolha uma opção: 4

# ===== FECHAMENTO DO PEDIDO =====
# Valor total: R$ 110.00
# Desconto: R$ 11.00
# Valor final: R$ 99.00
# Obrigado pela preferência!