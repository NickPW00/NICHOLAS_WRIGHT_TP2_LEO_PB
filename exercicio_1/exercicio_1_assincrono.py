import asyncio, time
import aiofiles
import pathlib

caminho_texto = '/dados/arquivos'

async def ler_arquivo(caminho):
    async with aiofiles.open(caminho, encoding="utf-8") as f:
        texto = await f.read()

    linhas = texto.count("\n")
    palavras = len(texto.split())
    return caminho.name, linhas, palavras


async def iterar_arquivos(arquivos):

    inicio = time.perf_counter()
    resultados = await asyncio.gather(*(ler_arquivo(a) for a in arquivos))
    fim = time.perf_counter() - inicio
    
    return fim, resultados


async def main():
    pasta = pathlib.Path(caminho_texto)
    arquivos = sorted(p for p in pasta.iterdir() if p.is_file())
    tempo_total, resultados = await iterar_arquivos(arquivos)

    for nome, linhas, palavras in resultados:
        print(f"{nome}\nLinhas: {linhas}\nPalavras: {palavras}\n")

    print(f"Tempo total: {tempo_total:.6f}s")


asyncio.run(main())

