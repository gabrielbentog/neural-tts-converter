import os
import asyncio
import edge_tts

# Função para listar vozes disponíveis
async def list_voices():
    voices = await edge_tts.list_voices()
    options = []

    print("\n--- Vozes Disponíveis ---")
    idx = 1
    for voice in voices:
        # Filtra apenas Português do Brasil e Inglês dos EUA
        if "pt-BR" in voice["ShortName"] or "en-US" in voice["ShortName"]:
            print(f"{idx}. Nome: {voice['ShortName']} | Gênero: {voice['Gender']}")
            options.append(voice['ShortName'])
            idx += 1

    return options

async def main():
    # 1. Configurar caminhos das pastas baseados na localização deste script
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    input_folder = os.path.join(base_dir, 'input')
    output_folder = os.path.join(base_dir, 'output')

    # Garante que a pasta de saída existe
    os.makedirs(output_folder, exist_ok=True)

    # 2. Localizar o arquivo de texto na pasta input
    try:
        # Lista todos os arquivos .txt na pasta input
        files = [f for f in os.listdir(input_folder) if f.endswith('.txt')]

        if not files:
            print(f"❌ Nenhum arquivo .txt encontrado em: {input_folder}")
            print("Crie um arquivo de texto lá para continuar.")
            return

        # Pega o primeiro arquivo encontrado (você pode melhorar isso criando um menu de seleção depois)
        file_name = files[0]
        input_file_path = os.path.join(input_folder, file_name)

        print(f"📄 Arquivo encontrado: {file_name}")

        # Lê o conteúdo
        with open(input_file_path, "r", encoding="utf-8") as f:
            text_to_speak = f.read()

        if not text_to_speak.strip():
            print("⚠️ O arquivo está vazio!")
            return

    except FileNotFoundError:
        print(f"❌ A pasta 'input' não foi encontrada em: {base_dir}")
        return

    # 3. Listar e Escolher a voz
    available_voices = await list_voices()

    choice = input("\nDigite o NÚMERO da voz que você quer usar: ")

    try:
        selected_voice = available_voices[int(choice) - 1]
    except (ValueError, IndexError):
        print("Opção inválida. Usando a primeira voz da lista.")
        selected_voice = available_voices[0]

    print(f"\n🎙️ Gerando áudio com a voz: {selected_voice}...")

    # 4. Gerar o áudio
    # Cria o nome do arquivo de saída baseado no nome do arquivo de entrada
    output_file_name = file_name.replace(".txt", ".mp3")
    output_file_path = os.path.join(output_folder, output_file_name)

    communicator = edge_tts.Communicate(text_to_speak, selected_voice)

    await communicator.save(output_file_path)

    print(f"✅ Sucesso! Arquivo salvo em: {output_file_path}")

if __name__ == "__main__":
    asyncio.run(main())
