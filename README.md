[Uploading README.md…]()
# Atividades de Programação em Python

## Objetivo da atividade

O objetivo destas atividades é desenvolver o raciocínio lógico e a prática da programação utilizando a linguagem **Python**. Por meio de exercícios progressivos, são trabalhados conceitos fundamentais, estruturas de dados, organização do código e manipulação de arquivos.

As listas apresentam situações práticas para que o estudante aprenda a receber e processar informações, realizar cálculos, tomar decisões, organizar dados e criar pequenos sistemas.

## Conteúdo das listas

### Lista 1 — Fundamentos e lógica de programação

A primeira lista trabalha os conceitos iniciais da linguagem Python, com exercícios de:

- Entrada e saída de dados com `input()` e `print()`;
- Variáveis e tipos numéricos e textuais;
- Operações matemáticas, médias, porcentagens e conversões;
- Uso de bibliotecas, como `math`;
- Estruturas condicionais: `if`, `elif` e `else`;
- Operadores relacionais e lógicos;
- Resolução de problemas práticos, como cálculos financeiros, classificação de triângulos, aprovação escolar e verificação de ano bissexto.

**Em resumo:** a Lista 1 desenvolve a base da lógica de programação e ensina o computador a executar cálculos e tomar decisões a partir dos dados informados.

### Lista 2 — Repetições, listas, dicionários e funções

A segunda lista amplia os conhecimentos com exercícios que envolvem:

- Estruturas de repetição com `for` e `while`;
- Criação, leitura e alteração de listas;
- Uso de `range()` para gerar sequências;
- Organização de informações em dicionários;
- Percorrer e pesquisar dados;
- Tratamento de erros com `try` e `except`;
- Criação de funções com `def`;
- Leitura de arquivos de texto e contagem de caracteres.

Também são desenvolvidos exemplos de agendas, cadastros, boletins e gerenciamento acadêmico.

**Em resumo:** a Lista 2 ensina a repetir tarefas, armazenar conjuntos de informações e organizar o código em funções.

### Lista 3 — Estruturas de dados, arquivos, modularização e POO

A terceira lista reúne conceitos mais avançados e atividades que simulam pequenos sistemas. Os exercícios abordam:

- Manipulação de listas, conjuntos, dicionários e matrizes;
- Uso de funções para dividir o programa em partes;
- Expressões e operações com dados;
- Leitura e gravação de arquivos `.txt`, `.csv` e `.json`;
- Persistência de dados para manter informações salvas;
- Modularização, com código separado em módulos;
- Programação Orientada a Objetos (POO), com classes e objetos;
- Sistemas com operações CRUD: cadastrar, consultar/listar, atualizar e excluir registros.

Entre os exemplos estão sistemas de gerenciamento de equipamentos, manutenção, contatos e uma Pokédex.

**Em resumo:** a Lista 3 aplica os conceitos de Python na construção de programas mais organizados, com armazenamento de informações e funcionalidades de sistemas.

## Como executar os arquivos no computador

### 1. Instale o Python

1. Acesse o site oficial: [https://www.python.org/downloads/](https://www.python.org/downloads/).
2. Baixe a versão do Python compatível com seu computador.
3. No Windows, durante a instalação, marque **Add Python to PATH**, se essa opção estiver disponível.
4. Finalize a instalação.

### 2. Baixe o repositório

1. Abra a página deste repositório no GitHub.
2. Clique em **Code** e escolha **Download ZIP**.
3. Extraia o arquivo ZIP para uma pasta do computador.

Se preferir, também é possível clonar o repositório pelo terminal:

```bash
git clone URL_DO_REPOSITORIO
```

### 3. Abra a pasta no Visual Studio Code

1. Abra o Visual Studio Code.
2. Clique em **Arquivo > Abrir Pasta**.
3. Selecione a pasta do repositório.
4. Abra o terminal integrado pelo menu **Terminal > Novo Terminal**.

### 4. Execute uma lista

No terminal, digite o comando correspondente ao arquivo que deseja executar:

```bash
python Lista1.py
```

```bash
python Lista2.py
```

```bash
python Lista3.py
```

No Windows, caso o comando `python` não funcione, tente:

```bash
py Lista1.py
```

Troque `Lista1.py` pelo nome do arquivo que deseja executar. O terminal exibirá as perguntas e os resultados do programa. Digite as informações solicitadas para continuar.

## Atenção antes de executar

- Confira se os nomes dos arquivos no comando são iguais aos nomes presentes no repositório.
- Execute os comandos a partir da pasta principal do projeto.
- Alguns exercícios solicitam informações pelo terminal; responda às perguntas exibidas.
- Na Lista 2, a questão de contagem de letras utiliza um arquivo chamado `texto.txt`. Esse arquivo precisa estar disponível no caminho esperado pelo programa.
- A Lista 3 utiliza módulos auxiliares, como `lista_python_vscode.main` e `funcoes.calc`. Para executar os exercícios que dependem deles, mantenha a estrutura de pastas e os arquivos auxiliares do projeto.
- Alguns exercícios criam arquivos para salvar resultados, como `.txt`, `.csv` e `.json`. Eles podem aparecer na pasta definida pelo próprio código.

## Organização do repositório

| Arquivo | Conteúdo |
|---|---|
| `Lista1.py` | Fundamentos e lógica de programação |
| `Lista2.py` | Repetições, listas, dicionários e funções |
| `Lista3.py` | Estruturas de dados, arquivos, modularização e POO |
| `README.md` | Apresentação da atividade e instruções de execução |

## Considerações finais

As três listas apresentam uma evolução no aprendizado de Python: começam com os fundamentos da programação, avançam para a manipulação e organização de dados e chegam à criação de sistemas com arquivos, módulos e orientação a objetos.

A realização dos exercícios permite praticar os conteúdos estudados e desenvolver habilidades importantes para resolver problemas por meio da programação.
