import os
import sys

# adiciona src/ no path para importar o automato
DIR_ATUAL = os.path.dirname(os.path.abspath(__file__))
sys.path.append(os.path.join(DIR_ATUAL, "..", "src"))

from automato import processar

ARQUIVOS_PADRAO = ["obrigatorias.txt", "proprias.txt"]


def carregar_testes(caminho_arquivo):
    testes = []
    with open(caminho_arquivo, encoding="utf-8-sig") as f:
        for numero, linha in enumerate(f, start=1):
            linha = linha.rstrip("\r\n")          
            if not linha.strip() or linha.startswith("#"):
                continue

            partes = linha.split(";")
            if len(partes) < 2:
                print(f"  [aviso] linha {numero} mal formatada, ignorada: {linha!r}")
                continue

            palavra = partes[0]                    
            resultado = partes[1].strip().lower()
            tipo = partes[2].strip() if len(partes) > 2 else ""

            esperado = f"ACEITA ({tipo})" if resultado == "aceita" else "REJEITA"
            testes.append((palavra, esperado))
    return testes


def main():
    if len(sys.argv) > 1:
        arquivos = sys.argv[1:]
    else:
        arquivos = [os.path.join(DIR_ATUAL, arq) for arq in ARQUIVOS_PADRAO]

    total = 0
    acertos = 0

    for arq in arquivos:
        print(f"\n=== {os.path.basename(arq)} ===")
        print(f"{'PALAVRA':<12} {'ESPERADO':<22} {'OBTIDO':<22} {'STATUS':<8} CAMINHO")

        for palavra, esperado in carregar_testes(arq):
            aceita, tipo, caminho = processar(palavra)
            obtido = f"ACEITA ({tipo})" if aceita else "REJEITA"

            if obtido == esperado:
                status = "OK"
                acertos += 1
            else:
                status = "ERRO"
            total += 1

            exibir_palavra = palavra if palavra != "" else "(vazia)"
            print(f"{exibir_palavra:<12} {esperado:<22} {obtido:<22} {status:<8} {' -> '.join(caminho)}")

    print(f"\nResultado: {acertos}/{total} testes passaram.")


if __name__ == "__main__":
    main()
