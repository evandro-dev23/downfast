from pytubefix import YouTube
from pytubefix.cli import on_progress

# Informar a URL para download
url = input('\nDigite ou cole a URL do Youtube: ')

# Escolha o tipo de arquivo
print('''
[1] Vídeo
[2] Áudio''')
tipo_de_arquivo = int(input('Informe o tipo de arquivo: '))
if tipo_de_arquivo == 1:
    # Cria uma instância do objeto YouTube
    yt = YouTube(url, on_progress_callback=on_progress)
    print(f'\n{yt.title}')

    # Coleta o stream com a maior resolução possível e baixa o vídeo
    ys = yt.streams.get_highest_resolution()

    # Salva arquivo na pasta indicada e exibe mensagem de confirmação
    ys.download(output_path='Downloads-Do-DownFast')
    print("Download concluído!\n")

elif tipo_de_arquivo == 2:
    # Cria uma instância do objeto YouTube
    yt = YouTube(url, on_progress_callback=on_progress)
    print(f'\n{yt.title}')

    # Coleta o stream e baixa o áudio
    ys = yt.streams.get_audio_only()

    # Salva arquivo na pasta indicada e exibe mensagem de confirmação
    ys.download(output_path='Downloads-Do-DownFast')
    print("Download concluído!\n")

else:
    print('\nOpção invalida.\nEncerrando o programa!\n')

# PARA MAIS INFORMAÇÕES
# https://pypi.org/project/pytubefix/
