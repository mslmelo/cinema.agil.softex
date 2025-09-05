# O programa pede a idade do cliente como entrada.
idade = int(input("Por favor, digite a idade do cliente: "))

# Verifica a idade e exibe o preço correspondente
if idade < 12:
# Se a idade for menor que 12, exibe o preço infantil.
    print("Preço Infantil: R$15,00")

else: 

# Caso contrário (idade >= 12), exibe o preço normal.
  print("Preço Normal: R$30,00") 

  # O programa agora pede a idade E se o cliente é estudante
idade = int(input("Por favor, digite a idade do cliente: ")) 
e_estudante = input("O cliente é estudante? (S/N): ").upper()

# A lógica principal agora verifica primeiro se o cliente é estudante

if e_estudante == 'S':

 # Se for estudante, o preço é R$15,00, independentemente da idade. 
  print("Preço Estudante: R$15,00")

 else: 

  # Se não for estudante, a lógica da Sprint 1 é aplicada aqui dentro
   if idade < 12:
        # Se a idade for menor que 12, exibe o preço infantil.
         print("Preço Infantil: R$15,00")
   else:
                 # Caso contrário (idade >= 12), exibe o preço normal
         print("Preço Normal: R$30,00")
   
