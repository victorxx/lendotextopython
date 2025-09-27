import os

# Função para ler arquivos .txt de uma pasta
def ler_arquivos_txt(pasta):
    # Lista todos os arquivos na pasta
    arquivos = [f for f in os.listdir(pasta) if f.endswith('.txt')]
    
    if not arquivos:
        print("Nenhum arquivo .txt encontrado na pasta.")
        return

    # Lê um por um
    for arquivo in arquivos:
        caminho_arquivo = os.path.join(pasta, arquivo)
        print(f"\n📂 Lendo arquivo: {arquivo}")

        # Abre e lê o conteúdo
        with open(caminho_arquivo, 'r', encoding='utf-8') as f:
            conteudo = f.read()
            print("📄 Conteúdo do arquivo:")
            print(conteudo[:300])  # Mostra os primeiros 300 caracteres (você pode mudar isso)
        
        input("\n🔁 Pressione ENTER para continuar para o próximo arquivo...\n")


# Caminho da pasta (você pode trocar isso por um input também)
pasta = input("Digite o caminho da pasta com os arquivos .txt: ").strip()

# Executa a função
ler_arquivos_txt(pasta)
