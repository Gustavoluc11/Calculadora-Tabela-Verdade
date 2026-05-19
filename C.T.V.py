import itertools

# ==============================
#     OPERADORES LÓGICOS
# ==============================

OPERADORES = {
    "^": lambda a, b: a and b,      # E
    "v": lambda a, b: a or b,       # OU
    "⊕": lambda a, b: a != b,       # XOR
    "->": lambda a, b: (not a) or b, # IMPLICA
}

# ==============================
#    FUNÇÃO PARA CALCULAR
# ==============================

def calcular(expressao, valores):

    exp = expressao

    # Troca variáveis pelos valores
    for var in valores:
        exp = exp.replace(var, str(valores[var]))

    # Troca símbolos pelos operadores Python
    exp = exp.replace("^", " and ")
    exp = exp.replace("v", " or ")
    exp = exp.replace("~", " not ")
    exp = exp.replace("⊕", " != ")
    exp = exp.replace("->", " <= ")

    return eval(exp)

# ==============================
#       LOOP PRINCIPAL
# ==============================

while True:

    print("\n" + "=" * 55)
    print("           CALCULADORA DE TABELA VERDADE")
    print("=" * 55)

# ------------------------------
#           VARIÁVEIS
# ------------------------------

    print("\n[1] DIGITE AS VARIÁVEIS")
    print("- Separe por espaço")
    print("- Exemplo: p q r")

    variaveis = input("\nVariáveis: ").split()

    if len(variaveis) == 0:
        print("\nERRO: Digite pelo menos uma variável.")
        continue

# ------------------------------
#           EXPRESSÃO
# ------------------------------

    print("\n" + "=" * 55)
    print("[2] DIGITE A EXPRESSÃO LÓGICA")
    print("=" * 55)

    print("\nOPERADORES DISPONÍVEIS:")
    print("^   = E")
    print("v   = OU")
    print("~   = NÃO")
    print("⊕   = XOR")
    print("->  = IMPLICAÇÃO")

    print("\nEXEMPLOS:")
    print("p ^ q")
    print("p v q")
    print("~p")
    print("p ⊕ q")
    print("p -> q")
    print("(p ^ q) v ~r")

    expressao = input("\nExpressão: ")

    if expressao.strip() == "":
        print("\nERRO: Expressão vazia.")
        continue

# ------------------------------
#           TABELA
# ------------------------------

    print("\n" + "=" * 55)
    print("                    RESULTADO")
    print("=" * 55)

    # Cabeçalho
    for v in variaveis:
        print(f"{v:^8}", end="")

    print(f"{'⭐':^8}")

    print("-" * ((len(variaveis) + 1) * 8))

    try:

        combinacoes = itertools.product(
            [False, True],
            repeat=len(variaveis)
        )

        for combinacao in combinacoes:

            valores = dict(zip(variaveis, combinacao))

            resultado = calcular(expressao, valores)

            # Mostra V/F
            for var in variaveis:
                print(f"{'V' if valores[var] else 'F':^8}", end="")

            print(f"{'V' if resultado else 'F':^8}")

# ------------------------------
#           CONTINUAR
# ------------------------------

        continuar = input("\nDeseja fazer outra tabela? (s/n): ").lower()

        if continuar != "s":
            print("\nPrograma encerrado.")
            break

    except:

        print("\nERRO NA EXPRESSÃO!")
        print("Confira se escreveu corretamente.")

        print("\nEXEMPLOS VÁLIDOS:")
        print("p ^ q")
        print("(p ^ q) v ~r")
        print("p -> q")
        print("p ⊕ q")