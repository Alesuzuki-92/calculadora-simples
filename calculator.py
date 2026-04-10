while True:
    operacao = input("Digite a operação (+, -, *, /) ou 'saida': ").strip().lower()

    if operacao == "saida":
        print("Tchau! 👋")
        break

    if operacao not in ["+", "-", "*", "/"]:
        print("Operação inválida. Tente novamente.")
        continue

    try:
        n1 = float(input("Digite o primeiro número: "))
        n2 = float(input("Digite o segundo número: "))
    except ValueError:
        print("Você digitou algo que não é número. Tente de novo.")
        continue

    if operacao == "+":
        resultado = n1 + n2
    elif operacao == "-":
        resultado = n1 - n2
    elif operacao == "*":
        resultado = n1 * n2
    elif operacao == "/":
        if n2 == 0:
            print("Não pode dividir por zero 😅")
            continue
        resultado = n1 / n2

    print(f"Resultado: {resultado}")