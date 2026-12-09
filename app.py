"""AgroGestão 1.0: cadastro e consulta de talhões em memória.

Protótipo acadêmico sem dados pessoais. Execute: python app.py
Os registros são descartados ao encerrar o programa.
"""

from math import isfinite


def cadastrar_talhao(talhoes, codigo, cultura, area_ha):
    """Valida e cadastra um talhão com código único e área positiva."""
    codigo = codigo.strip().upper()
    cultura = cultura.strip()
    if not codigo or not cultura:
        raise ValueError("Código e cultura são obrigatórios.")
    if codigo in talhoes:
        raise ValueError("Já existe um talhão com esse código.")
    area_ha = float(area_ha)
    if not isfinite(area_ha) or area_ha <= 0:
        raise ValueError("A área deve ser um número finito maior que zero.")
    talhoes[codigo] = {"cultura": cultura, "area_ha": area_ha}


def consultar_talhao(talhoes, codigo):
    """Retorna os dados do talhão ou None quando não encontrado."""
    return talhoes.get(codigo.strip().upper())


def main():
    talhoes = {}
    while True:
        print("\nAgroGestão 1.0 | 1 - Cadastrar | 2 - Consultar | 0 - Sair")
        opcao = input("Opção: ").strip()
        if opcao == "0":
            print("Programa encerrado. Os dados em memória não serão salvos.")
            break
        if opcao == "1":
            codigo = input("Código do talhão: ")
            cultura = input("Cultura: ")
            try:
                area = input("Área em hectares: ").replace(",", ".")
                cadastrar_talhao(talhoes, codigo, cultura, area)
                print("Talhão cadastrado com sucesso.")
            except ValueError as erro:
                print(f"Cadastro não realizado: {erro}")
        elif opcao == "2":
            dados = consultar_talhao(talhoes, input("Código do talhão: "))
            if dados is None:
                print("Talhão não encontrado.")
            else:
                print(f"Cultura: {dados['cultura']} | Área: {dados['area_ha']:.2f} ha")
        else:
            print("Opção inválida.")


if __name__ == "__main__":
    main()
