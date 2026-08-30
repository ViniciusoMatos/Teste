print("Bem vindo ao programa de cálculo de lucro!")

print("Este programa calcula o lucro de um evento.")

#Para o login direto, testando sem banco de dados.
nome_cliente = "joao"
email_cliente = "joao@gmail.com"
senha_cliente = "Joao123!"


opcao = input("Deseja criar uma conta? (s,n): ").lower()

if opcao == "s":

    nome_cliente = input("Digite seu nome de usuário: ").strip()
    evento_empresa = input("Digite o nome do seu evento ou empresa: ").strip()  


    while True:

            email_cliente = input("Digite seu email: ").strip()

            i= email_cliente.find("@")

            if "@" in email_cliente and "." in email_cliente:

                print("Email válido!")
                break

            else:

                print("Email inválido, tente novamente.")

            if(i == -1):

                print("Email inválido, tente novamente.")
                break

            else: 

                print("Email válido!")

    while True:

            senha_cliente = input("Digite sua senha: ").strip()

            tem_maiuscula = any(c.isupper() for c in senha_cliente)
            tem_minuscula = any(c.islower() for c in senha_cliente)
            tem_numero= any(c.isdigit() for c in senha_cliente)
            tem_caractere_especial = any(not c.isalnum() for c in senha_cliente)

            if len(senha_cliente) < 8:

                print("Senha inválida, deve ter no mínimo 8 caracteres.")

            elif not tem_maiuscula:

                print("Senha inválida, deve conter pelo menos uma letra maiúscula.")

            elif not tem_minuscula:

                print("Senha inválida, deve conter pelo menos uma letra minúscula.")

            elif not tem_numero:

                print("Senha inválida, deve conter pelo menos um número.")

            elif not tem_caractere_especial:

                print("Senha inválida, deve conter pelo menos um caractere especial.")

            else:

                print("Senha válida!")

                break

    print("Conta criada com sucesso!")

else:

    print("Acesse sua conta para calcular o lucro do seu evento!")


    while True:

                usuario_login_nome = input("Digite seu nome de usuário: ").strip()

                if usuario_login_nome == nome_cliente:
                        
                        print("Nome de usuário válido!")
                        break
                    
                else:
                        print("Nome de usuário inválido, tente novamente.")

    while True:

                usuario_login_email= input("Digite seu email: ").strip()

                if usuario_login_email == email_cliente:
                    
                    print("Email válido!")
                    break
                
                else:

                    print("Email inválido, tente novamente.")
                    
    while True:
                usuario_login_senha = input("Digite sua senha: ").strip()

                if usuario_login_senha == senha_cliente:

                    print("Senha válida!")
                    break

                else:

                    print("Senha inválida, tente novamente.")

    if usuario_login_nome == nome_cliente and usuario_login_email == email_cliente and usuario_login_senha == senha_cliente:

        print("Login bem-sucedido!")

valor_arrecadado = float(input("Digite quanto foi arrecadado:"))

gasto = float(input("Digite quanto foi gasto:"))

imposto = valor_arrecadado * 0.1

lucro = valor_arrecadado - gasto - imposto

print("O lucro do seu evento é de", round(lucro, 1)) 

print("O imposto do seu evento é de", round(imposto, 1))

print("O gasto do seu evento é de", round(gasto, 1))

print("O valor arrecadado do seu evento é de", round(valor_arrecadado, 1))

print("Obrigado por usar o programa de cálculo de lucro!")