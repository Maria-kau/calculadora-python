import os
import math


# ============================================================
# FUNÇÕES AUXILIARES
# ============================================================

def limpa_tela():
    os.system("cls" if os.name == "nt" else "clear")


def marcador1():
    print("=" * 60)


def ler_inteiro(mensagem):
    while True:
        try:
            valor = int(input(mensagem))
            return valor

        except ValueError:
            print("Erro: digite apenas números inteiros.")


def ler_decimal(mensagem):
    while True:
        try:
            valor = float(input(mensagem))
            return valor

        except ValueError:
            print("Erro: digite um número válido.")


# ============================================================
# ADIÇÃO
# ============================================================

def adicao_sequencial():
    limpa_tela()

    quant = ler_inteiro("Quantos valores deseja somar? ")

    if quant <= 0:
        print("A quantidade deve ser maior que zero.")
        return

    result = 0
    resultados = []
    valores = []

    for q in range(quant):
        valor = ler_inteiro(f"Digite o {q + 1}° valor: ")

        resultados.append(result)
        valores.append(valor)

        result = result + valor

    limpa_tela()

    marcador1()
    print("                    HISTÓRICO DA SOMA")
    marcador1()

    for q in range(len(valores)):
        print(
            f"{resultados[q]:>10} + "
            f"{valores[q]:>10} = "
            f"{resultados[q] + valores[q]:>10}"
        )

    marcador1()
    print(f"Resultado final: {result}")
    marcador1()


def adicao_independente():
    limpa_tela()

    quant = ler_inteiro("Quantas somas deseja realizar? ")

    if quant <= 0:
        print("A quantidade deve ser maior que zero.")
        return

    resultados = []
    valor1 = []
    valor2 = []

    for q in range(quant):
        print(f"\nADIÇÃO {q + 1}")

        n1 = ler_inteiro("Digite o 1° valor: ")
        n2 = ler_inteiro("Digite o 2° valor: ")

        result = n1 + n2

        resultados.append(result)
        valor1.append(n1)
        valor2.append(n2)

    limpa_tela()

    marcador1()
    print("                  HISTÓRICO DA ADIÇÃO")
    marcador1()

    for q in range(len(resultados)):
        print(
            f"{valor1[q]:>10} + "
            f"{valor2[q]:>10} = "
            f"{resultados[q]:>10}"
        )

    result_final = 0

    for q in range(len(resultados)):
        result_final = result_final + resultados[q]

    marcador1()
    print(f"Resultado final: {result_final}")
    marcador1()


def adicao():
    limpa_tela()

    print("""
        ESCOLHA O TIPO DE ADIÇÃO

        1 - Sequencial
        2 - Independente
    """)

    tipo = ler_inteiro("Digite sua opção: ")

    if tipo == 1:
        adicao_sequencial()

    elif tipo == 2:
        adicao_independente()

    else:
        print("Opção inválida.")


# ============================================================
# SUBTRAÇÃO
# ============================================================

def subtracao_sequencial():
    limpa_tela()

    quant = ler_inteiro("Quantos valores deseja subtrair? ")

    if quant <= 0:
        print("A quantidade deve ser maior que zero.")
        return

    resultados = []
    valores = []

    result = ler_inteiro("Digite o 1° valor: ")

    for q in range(quant - 1):
        valor = ler_inteiro(f"Digite o {q + 2}° valor: ")

        resultados.append(result)
        valores.append(valor)

        result = result - valor

    limpa_tela()

    marcador1()
    print("                  HISTÓRICO DA SUBTRAÇÃO")
    marcador1()

    for q in range(len(valores)):
        print(
            f"{resultados[q]:>10} - "
            f"{valores[q]:>10} = "
            f"{resultados[q] - valores[q]:>10}"
        )

    marcador1()
    print(f"Resultado final: {result}")
    marcador1()


def subtracao_independente():
    limpa_tela()

    quant = ler_inteiro("Quantas subtrações deseja realizar? ")

    if quant <= 0:
        print("A quantidade deve ser maior que zero.")
        return

    resultados = []
    valor1 = []
    valor2 = []

    for q in range(quant):
        print(f"\nSUBTRAÇÃO {q + 1}")

        n1 = ler_inteiro("Digite o 1° valor: ")
        n2 = ler_inteiro("Digite o 2° valor: ")

        result = n1 - n2

        resultados.append(result)
        valor1.append(n1)
        valor2.append(n2)

    limpa_tela()

    marcador1()
    print("                  HISTÓRICO DA SUBTRAÇÃO")
    marcador1()

    for q in range(len(resultados)):
        print(
            f"{valor1[q]:>10} - "
            f"{valor2[q]:>10} = "
            f"{resultados[q]:>10}"
        )

    result_final = 0

    for q in range(len(resultados)):
        result_final = result_final + resultados[q]

    marcador1()
    print(f"Resultado final: {result_final}")
    marcador1()


def subtracao():
    limpa_tela()

    print("""
        ESCOLHA O TIPO DE SUBTRAÇÃO

        1 - Sequencial
        2 - Independente
    """)

    tipo = ler_inteiro("Digite sua opção: ")

    if tipo == 1:
        subtracao_sequencial()

    elif tipo == 2:
        subtracao_independente()

    else:
        print("Opção inválida.")


# ============================================================
# MULTIPLICAÇÃO
# ============================================================

def multiplicacao_sequencial():
    limpa_tela()

    quant = ler_inteiro("Quantos valores deseja multiplicar? ")

    if quant <= 0:
        print("A quantidade deve ser maior que zero.")
        return

    result = 1
    resultados = []
    valores = []

    for q in range(quant):
        valor = ler_inteiro(f"Digite o {q + 1}° valor: ")

        resultados.append(result)
        valores.append(valor)

        result = result * valor

    limpa_tela()

    marcador1()
    print("                HISTÓRICO DA MULTIPLICAÇÃO")
    marcador1()

    for q in range(len(valores)):
        print(
            f"{resultados[q]:>10} x "
            f"{valores[q]:>10} = "
            f"{resultados[q] * valores[q]:>10}"
        )

    marcador1()
    print(f"Resultado final: {result}")
    marcador1()


def multiplicacao_independente():
    limpa_tela()

    quant = ler_inteiro("Quantas multiplicações deseja realizar? ")

    if quant <= 0:
        print("A quantidade deve ser maior que zero.")
        return

    resultados = []
    valor1 = []
    valor2 = []

    for q in range(quant):
        print(f"\nMULTIPLICAÇÃO {q + 1}")

        n1 = ler_inteiro("Digite o 1° valor: ")
        n2 = ler_inteiro("Digite o 2° valor: ")

        result = n1 * n2

        resultados.append(result)
        valor1.append(n1)
        valor2.append(n2)

    limpa_tela()

    marcador1()
    print("              HISTÓRICO DA MULTIPLICAÇÃO")
    marcador1()

    for q in range(len(resultados)):
        print(
            f"{valor1[q]:>10} x "
            f"{valor2[q]:>10} = "
            f"{resultados[q]:>10}"
        )

    result_final = 0

    for q in range(len(resultados)):
        result_final = result_final + resultados[q]

    marcador1()
    print(f"Resultado final: {result_final}")
    marcador1()


def multiplicacao():
    limpa_tela()

    print("""
        ESCOLHA O TIPO DE MULTIPLICAÇÃO

        1 - Sequencial
        2 - Independente
    """)

    tipo = ler_inteiro("Digite sua opção: ")

    if tipo == 1:
        multiplicacao_sequencial()

    elif tipo == 2:
        multiplicacao_independente()

    else:
        print("Opção inválida.")


# ============================================================
# DIVISÃO
# ============================================================

def divisao_sequencial():
    limpa_tela()

    quant = ler_inteiro("Quantos valores deseja utilizar na divisão? ")

    if quant <= 0:
        print("A quantidade deve ser maior que zero.")
        return

    resultados = []
    valores = []

    result = ler_decimal("Digite o 1° valor: ")

    for q in range(quant - 1):
        while True:
            valor = ler_decimal(f"Digite o {q + 2}° valor: ")

            if valor != 0:
                break

            print("Erro: não é possível dividir por zero.")

        resultados.append(result)
        valores.append(valor)

        result = result / valor

    limpa_tela()

    marcador1()
    print("                  HISTÓRICO DA DIVISÃO")
    marcador1()

    for q in range(len(valores)):
        print(
            f"{resultados[q]:>10g} / "
            f"{valores[q]:>10g} = "
            f"{resultados[q] / valores[q]:>10g}"
        )

    marcador1()
    print(f"Resultado final: {result:g}")
    marcador1()


def divisao_independente():
    limpa_tela()

    quant = ler_inteiro("Quantas divisões deseja realizar? ")

    if quant <= 0:
        print("A quantidade deve ser maior que zero.")
        return

    resultados = []
    valor1 = []
    valor2 = []

    for q in range(quant):
        print(f"\nDIVISÃO {q + 1}")

        n1 = ler_decimal("Digite o 1° valor: ")

        while True:
            n2 = ler_decimal("Digite o 2° valor: ")

            if n2 != 0:
                break

            print("Erro: não é possível dividir por zero.")

        result = n1 / n2

        resultados.append(result)
        valor1.append(n1)
        valor2.append(n2)

    limpa_tela()

    marcador1()
    print("                  HISTÓRICO DA DIVISÃO")
    marcador1()

    for q in range(len(resultados)):
        print(
            f"{valor1[q]:>10g} / "
            f"{valor2[q]:>10g} = "
            f"{resultados[q]:>10g}"
        )

    result_final = 0

    for q in range(len(resultados)):
        result_final = result_final + resultados[q]

    marcador1()
    print(f"Resultado final: {result_final:g}")
    marcador1()


def divisao():
    limpa_tela()

    print("""
        ESCOLHA O TIPO DE DIVISÃO

        1 - Sequencial
        2 - Independente
    """)

    tipo = ler_inteiro("Digite sua opção: ")

    if tipo == 1:
        divisao_sequencial()

    elif tipo == 2:
        divisao_independente()

    else:
        print("Opção inválida.")


# ============================================================
# POTENCIAÇÃO
# ============================================================

def potencia_sequencial():
    limpa_tela()

    quant = ler_inteiro("Quantas operações deseja realizar? ")

    if quant <= 0:
        print("A quantidade deve ser maior que zero.")
        return

    resultados = []
    expoentes = []

    result = ler_inteiro("Digite a base inicial: ")

    for q in range(quant - 1):
        expoente = ler_inteiro(f"Digite o {q + 2}° expoente: ")

        if result == 0 and expoente < 0:
            print("Erro: zero não pode ter expoente negativo.")
            return

        resultados.append(result)
        expoentes.append(expoente)

        result = result ** expoente

    limpa_tela()

    marcador1()
    print("                HISTÓRICO DA POTENCIAÇÃO")
    marcador1()

    for q in range(len(expoentes)):
        print(
            f"{resultados[q]:>10} ^ "
            f"{expoentes[q]:>10} = "
            f"{resultados[q] ** expoentes[q]:>10}"
        )

    marcador1()
    print(f"Resultado final: {result}")
    marcador1()


def potencia_independente():
    limpa_tela()

    quant = ler_inteiro("Quantas potenciações deseja realizar? ")

    if quant <= 0:
        print("A quantidade deve ser maior que zero.")
        return

    resultados = []
    bases = []
    expoentes = []

    for q in range(quant):
        print(f"\nPOTENCIAÇÃO {q + 1}")

        base = ler_inteiro("Digite a base: ")
        expoente = ler_inteiro("Digite o expoente: ")

        if base == 0 and expoente < 0:
            print("Erro: zero não pode ter expoente negativo.")
            return

        result = base ** expoente

        bases.append(base)
        expoentes.append(expoente)
        resultados.append(result)

    limpa_tela()

    marcador1()
    print("                HISTÓRICO DA POTENCIAÇÃO")
    marcador1()

    for q in range(len(resultados)):
        print(
            f"{bases[q]:>10} ^ "
            f"{expoentes[q]:>10} = "
            f"{resultados[q]:>10}"
        )

    result_final = 0

    for q in range(len(resultados)):
        result_final = result_final + resultados[q]

    marcador1()
    print(f"Resultado final: {result_final}")
    marcador1()


def potencia():
    limpa_tela()

    print("""
        ESCOLHA O TIPO DE POTENCIAÇÃO

        1 - Sequencial
        2 - Independente
    """)

    tipo = ler_inteiro("Digite sua opção: ")

    if tipo == 1:
        potencia_sequencial()

    elif tipo == 2:
        potencia_independente()

    else:
        print("Opção inválida.")


# ============================================================
# RAIZ QUADRADA
# ============================================================

def raiz_quadrada():
    limpa_tela()

    quant = ler_inteiro("Quantas raízes quadradas deseja calcular? ")

    if quant <= 0:
        print("A quantidade deve ser maior que zero.")
        return

    valores = []
    resultados = []

    for q in range(quant):
        print(f"\nRAIZ QUADRADA {q + 1}")

        while True:
            valor = ler_decimal("Digite o número: ")

            if valor >= 0:
                break

            print("Erro: não existe raiz quadrada real de número negativo.")

        result = math.sqrt(valor)

        valores.append(valor)
        resultados.append(result)

    limpa_tela()

    marcador1()
    print("                HISTÓRICO DA RAIZ QUADRADA")
    marcador1()

    for q in range(len(resultados)):
        print(
            f"Raiz de {valores[q]:>10g} = "
            f"{resultados[q]:>10g}"
        )

    marcador1()
    print(f"Quantidade de raízes calculadas: {len(resultados)}")
    marcador1()


# ============================================================
# TERMINAL
# ============================================================

def terminal():

    loop = True

    while loop:
        limpa_tela()

        marcador1()
        print("                         TERMINAL")
        marcador1()

        print(
            "Escolha qual operação aritmética deseja executar."
        )

        print("""
            1 - Adição
            2 - Subtração
            3 - Multiplicação
            4 - Divisão
            5 - Potência
            6 - Raiz quadrada
            7 - Sair
        """)

        tipo = ler_inteiro("Digite o número da operação: ")

        if tipo == 1:
            adicao()

        elif tipo == 2:
            subtracao()

        elif tipo == 3:
            multiplicacao()

        elif tipo == 4:
            divisao()

        elif tipo == 5:
            potencia()

        elif tipo == 6:
            raiz_quadrada()

        elif tipo == 7:
            print("Encerrando a calculadora...")
            loop = False

        else:
            print("Erro: o número não corresponde às opções disponíveis.")

        if loop:
            input("\nPressione ENTER para continuar.")


# ============================================================
# EXECUÇÃO PRINCIPAL
# ============================================================

terminal()