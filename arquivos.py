import os 
from time import sleep
import stat
import shutil


def verificar_pastaExiste(nome_pasta):
    if os.path.exists(nome_pasta):
        return True
    else:
        return False
    

def criar_pasta(nome_pasta):
    try:
        os.mkdir(nome_pasta)
        return 'Pasta criada com sucesso.'
    except FileExistsError:
        return 'Pasta ja existe. '
    

def criar_arquivos(nome_pasta, nome_arquivo):
    try:
        if not verificar_pastaExiste(nome_pasta):
            raise Exception('Pasta nao encontrada. ')
        else:
            caminho = os.path.join(nome_pasta, nome_arquivo)
            with open(caminho, 'x', encoding='utf-8') as a:
                return 'Arquivo criado com sucesso. '
    except FileExistsError:
        return 'Arquivo ja existe. '
    except Exception as e:
        print(e)


def escrever_arquivos(nome_pasta, nome_arquivo):
    if not verificar_pastaExiste(nome_pasta):
        return 'Pasta nao existe. '
    while True:
        try:
            caminho = os.path.join(nome_pasta, nome_arquivo)    
            if not os.path.exists(caminho):
                print('Arquivo nao existe, entao sera criado um.')
                for c in range(3):
                    print('.')
                    sleep(1)
            mensagem = input('Escreva: \n>>> ') + "\n"
            with open(caminho, 'a', encoding='utf-8') as w:
                w.write(mensagem)
                return "\nEscrito!\n"           
        except Exception as e:
            return e
    
def ver_arquivos_pasta(nome_pasta):
    if not verificar_pastaExiste(nome_pasta):
        return "Pasta nao existe. "
    return os.listdir(nome_pasta)


def renomear_arquivo(nome_pasta, nome_arquivo_velho):

    if not verificar_pastaExiste:
        return 'Pasta nao existe.'
    caminho = os.path.join(nome_pasta, nome_arquivo_velho)
    nome_novo = input('Nome novo: ')
    caminho_novo = os.path.join(nome_pasta, nome_novo)
    os.rename(caminho, caminho_novo)
    return 'Nome Trocado'
def remover_pasta(pasta):
    if not verificar_pastaExiste(pasta):
        return 'Pasta nao existe'
    if len(os.listdir(pasta)) > 1:
        while True:
            try:
                flag = str(input('A pasta tem arquivos\nQuer mesmo apaga-la(S/N)\n>>> ')).strip().lower()[0]
                if flag == 'n':
                    return 'Pasta nao apagada. '
                elif flag == 's':
                    break
                else:
                    raise Exception('Digite uma opcao válida. ')
            except Exception as e:
                print(e)
    if os.getcwd().endswith(pasta):
        os.chdir("..")

    def remover_erro(funcao_erro, caminho_pasta, excecao_info): #guarda os 3 parametros de onerror aqui.Tem q ser nessa ordem sempre.
        os.chmod(caminho_pasta, stat.S_IWRITE)
        funcao_erro(caminho_pasta) #corrige o erro
    shutil.rmtree(pasta, onerror=remover_erro)
    return 'Pasta apagada com sucesso'


