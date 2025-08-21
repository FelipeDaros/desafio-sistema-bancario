menu = """
[D] Depositar
[S] Sacar
[E] Extrato
[Q] Sair
=> """

saldo = 0
limite = 500
extrato = ""
numero_saques = 0
LIMITE_SAQUES = 3

while True:
    opcao = input(menu)

    if opcao.lower() == "d":
        valor = float(input("Informe o valor do depósito: "))
        if valor <= 0:
            print("Valor inválido para depósito.")
            continue
        
        saldo += valor
        extrato += f"Depósito: R$ {valor:.2f}\n"
        print(f"✅ Depósito realizado. Seu saldo é de R$ {saldo:.2f}")
    elif opcao.lower() == "s":
        if(numero_saques >= LIMITE_SAQUES):
            print("Você atingiu o limite máximo de saques diários")
            continue

        valor = float(input("Informe o valor do saque: "))

        if(valor > limite):
            print("Limite para saques é de até R$ 500!")
            continue

        if(valor > saldo):
            print("Saldo insuficiente")
            continue

        saldo -= valor
        numero_saques += 1
        extrato += f"Saque: R$ {valor:.2f}\n"
        print(f"✅ Saque realizado. Seu saldo é de R$ {saldo:.2f}")
    elif opcao.lower() == "e":
        print("\n====== EXTRATO ======")
        print("Nenhuma movimentação realizada." if not extrato else extrato)
        print(f"Saldo atual: R$ {saldo:.2f}")
        print("=====================\n")
    elif opcao.lower() == "q":
        print("👋 Saindo do sistema...")
        break
    else:
        print("Operação inválida!")