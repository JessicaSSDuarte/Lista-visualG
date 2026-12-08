# Lista 3 — Estruturas de Dados, Arquivos, Modularização e POO

## Objetivo da atividade

Esta lista tem como objetivo aprofundar a prática de programação em Python, trabalhando com diferentes estruturas para organizar informações, persistência de dados em arquivos, divisão do programa em módulos e criação de sistemas usando Programação Orientada a Objetos (POO).

## Resumo do conteúdo

A Lista 3 contém **37 questões**. Em conjunto, elas trabalham os seguintes assuntos:

- **Estruturas de dados:** criação e manipulação de coleções, incluindo listas, dicionários e conjuntos, além de operações de consulta, organização e comparação de informações.
- **Strings e entrada de dados:** leitura, validação e processamento de informações digitadas pelo usuário.
- **Arquivos e persistência:** leitura e gravação de dados, com exercícios que utilizam formatos como CSV e JSON.
- **Modularização:** divisão do código em módulos e reutilização de funções. Há uma atividade que utiliza um módulo de operações matemáticas.
- **Programação Orientada a Objetos (POO):** criação de classes e objetos para representar elementos do problema.
- **CRUD:** implementação de operações para cadastrar, listar, atualizar e excluir registros.
- **Aplicações práticas:** gerenciamento de equipamentos e uma Pokédex, incluindo versões que armazenam os dados em arquivos.

Esses conteúdos ajudam a compreender como organizar programas maiores, separar responsabilidades e manter informações salvas para uso posterior.

## Como executar os arquivos

### 1. Instale o Python

Se ainda não tiver o Python instalado:

1. Acesse [python.org/downloads](https://www.python.org/downloads/).
2. Baixe e instale uma versão recente do Python 3.
3. No Windows, marque a opção **Add Python to PATH** durante a instalação, se ela aparecer.

### 2. Extraia os arquivos

1. Baixe o arquivo ZIP da lista.
2. Clique nele com o botão direito.
3. Escolha **Extrair tudo...**.
4. Abra a pasta extraída. Cada questão está em seu próprio arquivo, de `questao_01.py` até `questao_37.py`.

### 3. Abra a pasta no VS Code (opcional)

1. Abra o Visual Studio Code.
2. Selecione **Arquivo > Abrir Pasta**.
3. Escolha a pasta onde os arquivos foram extraídos.
4. Abra o arquivo da questão desejada.

### 4. Execute uma questão

1. Abra o terminal na pasta que contém os arquivos.
2. Digite o comando abaixo, substituindo o número pelo da questão que deseja executar:

```bash
python questao_01.py
```

No Windows, se necessário, tente:

```bash
py questao_01.py
```

3. Pressione **Enter**.
4. Responda às perguntas exibidas no terminal, quando houver.

Para executar outra questão, altere o nome do arquivo, por exemplo: `python questao_02.py`.

## Atenção: questões que utilizam módulos auxiliares

A maioria dos arquivos pode ser executada individualmente, mas algumas questões fazem referência a módulos externos que precisam estar disponíveis para o Python:

- **Questão 01:** importa `lista_python_vscode.main`.
- **Questão 30:** importa `funcoes.calc`.

Se esses módulos não estiverem instalados ou não estiverem na estrutura de pastas esperada, a execução dessas questões poderá apresentar `ModuleNotFoundError`. Nesse caso, será necessário disponibilizar os módulos correspondentes no projeto, respeitando os nomes e caminhos indicados nos comandos `import`.

As questões que utilizam CSV ou JSON também podem criar ou ler arquivos de dados durante a execução. Mantenha os arquivos relacionados na estrutura de pastas esperada pelo código.

## Recomendações

- Execute **uma questão por vez**.
- Leia as mensagens do terminal e forneça os dados solicitados.
- Mantenha os arquivos auxiliares e os arquivos de dados na mesma estrutura de pastas esperada pelo programa.
- Se o comando `python` não funcionar, tente `py`. Se nenhum dos dois funcionar, confira a instalação e a configuração do Python no PATH.
