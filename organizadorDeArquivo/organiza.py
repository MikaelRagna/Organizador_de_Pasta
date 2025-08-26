import os
from tkinter.filedialog import askdirectory

caminho = askdirectory(title="Selecione uma pasta")

lista_arquivos = os.listdir(caminho)

locais = {
    "midias": [
        ".mp3", ".wav", ".aac", ".flac", ".ogg",
        ".mp4", ".mkv", ".avi", ".mov", ".wmv", ".flv", ".webm"
    ],
    "imagens": [
        ".jpg", ".jpeg", ".png", ".gif", ".bmp", ".tiff", ".tif", ".webp", ".svg", ".ico"
    ],
    "documentos": [
        ".pdf", ".doc", ".docx", ".txt", ".odt", ".rtf", ".xls", ".xlsx", ".csv",
        ".ppt", ".pptx", ".odp", ".json", ".xml", ".html", ".htm", ".css", ".js"
    ],
    "executaveis": [
        ".exe", ".msi", ".bat", ".sh", ".app", ".deb", ".rpm", ".apk", ".jar"
    ],
    "compactdados": [
        ".zip", ".rar", ".7z", ".tar", ".gz", ".bz2", ".iso", ".dmg"
    ],
    "pastas": [],  # Vai receber subpastas
    "outros": []   # Vai receber extensões desconhecidas
}

# Pastas de categorias que NÃO devem ser movidas
pastas_reservadas = set(locais.keys())

for arquivo in lista_arquivos:
    caminho_arquivo = os.path.join(caminho, arquivo)

    # Se for uma pasta
    if os.path.isdir(caminho_arquivo):
        if arquivo not in locais["pastas"]:
            locais["pastas"].append(arquivo)

        # Só move a pasta se ela não for uma das reservadas
        if arquivo not in pastas_reservadas:
            pasta_destino = os.path.join(caminho, "pastas")
            if not os.path.exists(pasta_destino):
                os.mkdir(pasta_destino)
            os.rename(caminho_arquivo, os.path.join(pasta_destino, arquivo))
        continue

    # Se for arquivo normal
    nome, extensao = os.path.splitext(arquivo)
    encontrado = False

    for categoria in locais:
        if extensao.lower() in locais[categoria]:
            destino = os.path.join(caminho, categoria)
            if not os.path.exists(destino):
                os.mkdir(destino)
            os.rename(caminho_arquivo, os.path.join(destino, arquivo))
            encontrado = True
            break

    # Se não encontrou categoria -> vai para "outros"
    if not encontrado:
        locais["outros"].append(extensao)
        destino = os.path.join(caminho, "outros")
        if not os.path.exists(destino):
            os.mkdir(destino)
        os.rename(caminho_arquivo, os.path.join(destino, arquivo))

print("Organização concluída!")
