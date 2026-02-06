# Mini Gerenciador de Arquivos em Python

Projeto simples desenvolvido em python com objetivo de ***estudar o modulo 'os', manipulação de arquivos e pasta***

---

## Objetivo do Projeto

- Aprender a usar principalmente o módulo 'os', e consequentemente o 'shutil'
- Criar, listar, renomear e remover arquivos e pastas
- Trabalhar com tratamentos de erro('try/except')
- Funções modularizadas
- Entender as permissões do Windows em relação a deletar pastas

---

## Funcionalidades

- Criar pastas
- Criar arquivos
- Escrever conteúdo em arquivos
- Listar arquivos de uma pasta
- Renomear arquivos
- Verificar se uma pasta existe ou não(pode usar para verificar arquivos também)
- Remover arquivos e pastas (inclusive com tratamento de permissão)

---

## Estrutura do projeto
'''
mini_gerenciador_arquivos/
│
├── main.py # Arquivo principal (execução/testes)
├── arquivos.py # Funções responsáveis pela lógica
└── README.md
'''
---

## Como Usar

1. Clone o repósitorio:
- git clone https://github.com/Miguel-Marquess/mini_gerenciador_de_arquivos.git

2. Entre na pasta do projeto: 
- cd mini_gerenciador_arquivos

3. Execute o arquivo principal:
- python .\main.py

## Observações 

- O projeto no momento não contém menu interativo
- O foco está na lógica e funcionamento interno
- Escrito pensando totalmente no aprendizado
- Problemas de permissão no Windows foram tratados usando 'shutil.rmtree' com callback 'onerror'

---

## Tecnologias Usadas

- Python 3
- Módulos padrão:
- os
- shutil
- stat

***Projeto desenvolvido para fins de estudo e prática em Python***