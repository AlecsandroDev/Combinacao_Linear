# Calculadora de Combinação Linear com Visualização Geométrica

## Descrição

Este projeto é uma ferramenta educacional desenvolvida em Python para estudantes de Álgebra Linear e Geometria Analítica. A aplicação permite verificar se um vetor é uma combinação linear de outros dois vetores, além de fornecer uma visualização geométrica interativa do resultado.

A interface gráfica, desenvolvida com Flet, é simples e intuitiva. O usuário pode inserir as coordenadas de três vetores (Vetor 1, Vetor 2 e um Vetor de Comparação) e, ao submeter os dados, a aplicação realiza os seguintes processos:

1.  **Análise Algébrica**: Utiliza o método de eliminação de Gauss para resolver o sistema de equações lineares e determinar se o Vetor de Comparação pode ser expresso como uma combinação linear dos outros dois.
2.  **Visualização Gráfica**: Gera um gráfico utilizando Matplotlib que plota os vetores em um plano cartesiano, mostrando a relação geométrica entre eles.

## Funcionalidades

* Interface gráfica amigável para inserção de dados.
* Cálculo passo a passo para determinar se um vetor é uma combinação linear de outros.
* Visualização dos vetores e da soma vetorial em um plano cartesiano.
* Navegação entre a tela de entrada e a tela de resultados.

## Como Executar o Projeto

### Pré-requisitos

* Python 3.x
* Pip

### Instalação

1.  Clone o repositório para a sua máquina local:
    ```bash
    git clone https://github.com/AlecsandroDev/Combinacao_Linear.git
    ```

2.  Navegue até o diretório do projeto:
    ```bash
    cd Combinacao_Linear
    ```

3.  Instale as dependências necessárias utilizando o arquivo `requirements.txt`:
    ```bash
    pip install -r requirements.txt
    ```

### Execução

Para iniciar a aplicação, execute o seguinte comando no terminal:

```bash
python app.py
```

A janela da aplicação será aberta, onde você poderá inserir os valores dos vetores e visualizar os resultados.

## Estrutura do Projeto

* **`app.py`**: Arquivo principal que inicializa a aplicação Flet e gerencia a interface do usuário.
* **`combinacao_linear.py`**: Contém a função que implementa a lógica matemática para a verificação da combinação linear.
* **`render_plane.py`**: Responsável por gerar a visualização gráfica dos vetores com Matplotlib.
* **`requirements.txt`**: Lista todas as dependências do projeto.
