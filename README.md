# Caixa do Supermercado da DIO

Aplicação web simples desenvolvida com **Python, Flask, HTML, CSS e Bootstrap** para simular o funcionamento de um caixa de supermercado.

O projeto foi criado como uma evolução autoral de um exercício acadêmico de **Fundamentos da Programação**, originalmente voltado ao uso de repetição, acumulador, contador e estruturas condicionais em um sistema de caixa/mercado.

A proposta desta versão é transformar a lógica básica do exercício em um pequeno sistema web com catálogo de produtos, carrinho temporário, cálculo de desconto e pagamento simulado.

---

## Preview

```markdown
![Preview do projeto](assets/preview.png)
```

---

## Sobre o projeto

O **Caixa do Supermercado da DIO** é um simulador de caixa que permite registrar produtos por código, informar quantidades, visualizar o carrinho da compra, calcular subtotal, aplicar desconto e simular diferentes formas de pagamento.

A interface foi inspirada em sistemas POS/caixa, com uma área principal para catálogo e registro de produtos e um painel lateral para o carrinho atual.

O sistema foi pensado para funcionar com navegação por teclado, usando opções numéricas e formulários HTML processados pelo Flask.

---

## Objetivo

O objetivo do projeto é praticar conceitos de lógica de programação e desenvolvimento web básico, aplicando regras de negócio simples em uma interface funcional.

O sistema trabalha principalmente com:

- estruturas condicionais;
- repetição conceitual do fluxo de compra;
- acumulador;
- contador;
- cálculo de subtotal;
- cálculo de desconto;
- cálculo de troco;
- validação de entradas;
- rotas Flask;
- formulários HTML;
- armazenamento temporário com `session`.

---

## Funcionalidades

- Tela inicial para iniciar uma nova compra;
- Catálogo fixo com 6 produtos;
- Registro de produto por código;
- Registro de quantidade por produto;
- Limite de até 10 unidades por produto;
- Carrinho temporário durante o fluxo da compra;
- Atualização do carrinho na tela de catálogo;
- Soma automática de quantidades quando o mesmo produto é inserido novamente;
- Bloqueio quando a quantidade total de um mesmo produto ultrapassa 10 unidades;
- Cálculo de subtotal;
- Aplicação de desconto de 10% para compras acima de R$ 100,00;
- Resumo da compra antes do pagamento;
- Escolha da forma de pagamento;
- Pagamento em dinheiro com cálculo de troco;
- Tratamento de dinheiro insuficiente;
- Pagamento no débito simulado;
- Pagamento no crédito com parcelamento de 1 a 3 vezes sem juros;
- Pagamento via Pix simulado;
- Tela final de compra concluída;
- Opção de iniciar nova compra;
- Opção de voltar ao início;
- Limpeza da compra anterior ao iniciar um novo fluxo.

---

## Catálogo de produtos

| Código | Produto | Preço |
|---|---|---|
| 1 | Arroz | R$ 25,00 |
| 2 | Feijão | R$ 9,00 |
| 3 | Café | R$ 18,00 |
| 4 | Leite | R$ 6,00 |
| 5 | Açúcar | R$ 5,00 |
| 6 | Óleo | R$ 8,00 |

---

## Regras de negócio

| Regra | Condição | Resultado |
|---|---|---|
| Produto válido | Código entre 1 e 6 | Produto é identificado pelo sistema |
| Produto inválido | Código fora do catálogo | Sistema exibe mensagem de erro |
| Quantidade válida | Quantidade entre 1 e 10 | Produto é adicionado ao carrinho |
| Quantidade inválida | Quantidade menor que 1 ou maior que 10 | Sistema exibe mensagem de erro |
| Mesmo produto | Produto já existe no carrinho | Sistema soma a nova quantidade ao item existente |
| Limite por produto | Soma das quantidades passa de 10 unidades | Sistema bloqueia a inclusão |
| Compra sem produtos | Usuário tenta finalizar sem itens | Sistema impede o avanço |
| Desconto | Subtotal maior que R$ 100,00 | Aplica 10% de desconto |
| Sem desconto | Subtotal menor ou igual a R$ 100,00 | Mantém o valor normal |
| Dinheiro suficiente | Valor recebido maior ou igual ao total final | Sistema calcula o troco |
| Dinheiro insuficiente | Valor recebido menor que o total final | Sistema oferece nova tentativa ou troca de pagamento |
| Débito | Usuário escolhe cartão de débito | Sistema simula pagamento aprovado |
| Crédito | Usuário escolhe cartão de crédito | Sistema permite parcelamento de 1 a 3 vezes sem juros |
| Pix | Usuário escolhe Pix | Sistema simula confirmação do pagamento |
| Nova compra | Usuário escolhe iniciar nova compra | Sistema limpa os dados da compra anterior |
| Voltar ao início | Usuário escolhe voltar ao início | Sistema limpa os dados da compra anterior |

---

## Fluxo do sistema

```text
Tela inicial
↓
Catálogo de produtos
↓
Registro de código e quantidade
↓
Carrinho atualizado
↓
Finalização da seleção de produtos
↓
Resumo da compra
↓
Escolha da forma de pagamento
↓
Pagamento em dinheiro, débito, crédito ou Pix
↓
Compra concluída
```

---

## Fluxo de registro de produtos

```text
Usuário inicia a compra
↓
Sistema exibe o catálogo de produtos
↓
Usuário digita o código do produto
↓
Usuário digita a quantidade
↓
Sistema valida produto e quantidade
↓
Sistema adiciona o item ao carrinho
↓
Sistema exibe o carrinho atualizado
↓
Usuário escolhe:
1 - Adicionar mais produtos
2 - Finalizar compra
```

---

## Fluxo de pagamento

### Dinheiro

```text
Usuário escolhe pagamento em dinheiro
↓
Sistema exibe o total a pagar
↓
Usuário informa o valor recebido
↓
Se o valor for suficiente:
    sistema calcula o troco
    compra é concluída

Se o valor for insuficiente:
    sistema exibe aviso
    usuário pode inserir novo valor ou escolher outra forma de pagamento
```

### Débito

```text
Usuário escolhe cartão de débito
↓
Sistema simula pagamento aprovado
↓
Compra é concluída
```

### Crédito

```text
Usuário escolhe cartão de crédito
↓
Sistema permite escolher:
1x, 2x ou 3x sem juros
↓
Sistema calcula o valor da parcela
↓
Compra é concluída
```

### Pix

```text
Usuário escolhe Pix
↓
Sistema exibe tela de confirmação
↓
Usuário confirma o pagamento
↓
Compra é concluída
```

---

## Observação sobre JavaScript

Este projeto **não utiliza JavaScript**.

Por isso, a navegação entre as etapas acontece por meio de formulários HTML enviados ao Flask.

Após adicionar um produto, a tela de catálogo é recarregada com o carrinho atualizado. Essa decisão mantém o projeto dentro do escopo estudado, utilizando Python, Flask, HTML, CSS e Bootstrap, sem interações dinâmicas no navegador.

---

## Uso de session no Flask

O projeto utiliza `session` para guardar temporariamente os dados da compra durante o fluxo do sistema.

A `session` é usada para armazenar:

- carrinho atual;
- subtotal;
- desconto;
- total final;
- forma de pagamento;
- valor recebido em dinheiro;
- troco;
- número de parcelas;
- valor da parcela.

Esse armazenamento é temporário e serve apenas para manter as informações enquanto o usuário navega pelas telas do sistema.

O projeto **não utiliza banco de dados**.

---

## Escopo do projeto

Este projeto é um simulador acadêmico e de portfólio.

O foco está em:

- lógica de programação;
- estruturas condicionais;
- acumulador;
- contador;
- controle de fluxo;
- validação de dados;
- formulários HTML;
- rotas Flask;
- uso de `session` para carrinho temporário;
- organização visual com HTML, CSS e Bootstrap;
- simulação de regras de negócio simples;
- construção de uma interface inspirada em sistemas reais de caixa/POS.

---

## Fora do escopo

Nesta versão, o sistema **não possui**:

- código de barras;
- controle de estoque;
- login de operador;
- banco de dados;
- cupom fiscal real;
- CPF na nota;
- cadastro de cliente;
- cancelamento individual de item;
- alteração de quantidade após adicionar ao carrinho;
- relatórios administrativos;
- pagamento real via Pix ou cartão;
- integração com maquininha;
- dashboard;
- cálculo de média dos produtos;
- busca de produtos;
- JavaScript para atualização dinâmica da tela.

---

## Observação sobre cancelamento de itens

Nesta versão, o sistema não permite remover ou cancelar itens individualmente após adicioná-los ao carrinho.

Caso o usuário deseje corrigir os produtos escolhidos, deverá reiniciar a compra desde o início.

Essa decisão foi tomada para manter o projeto dentro do escopo definido e evitar funcionalidades que exigiriam uma lógica mais próxima de edição de carrinho, banco de dados ou controle administrativo.

---

## Tecnologias utilizadas

- Python
- Flask
- HTML5
- CSS3
- Bootstrap 5

---

## Estrutura do projeto

```text
caixa_supermercado_dio/
│
├── app.py
├── README.md
├── requirements.txt
├── .gitignore
│
├── static/
│   └── style.css
│
└── templates/
    ├── index.html
    ├── catalogo.html
    ├── resumo.html
    ├── pagamento.html
    ├── dinheiro.html
    ├── dinheiro_insuficiente.html
    ├── credito.html
    ├── pix.html
    └── concluido.html
```

---

## Como executar o projeto localmente

Para rodar o projeto no computador, é necessário ter o Python instalado.

### 1. Clone o repositório

```bash
git clone https://github.com/diobetta/caixa_supermercado_dio.git
```

### 2. Acesse a pasta do projeto

```bash
cd caixa_supermercado_dio
```

### 3. Crie o ambiente virtual

```bash
py -m venv .venv
```

### 4. Ative o ambiente virtual

No Git Bash:

```bash
source .venv/Scripts/activate
```

No CMD do Windows:

```bash
.venv\Scripts\activate
```

Quando o ambiente estiver ativado, aparecerá algo parecido com:

```bash
(.venv)
```

### 5. Instale as dependências

```bash
pip install -r requirements.txt
```

Ou, caso prefira instalar diretamente:

```bash
pip install Flask
```

### 6. Execute o projeto

```bash
python app.py
```

### 7. Acesse no navegador

```text
http://127.0.0.1:5000
```

---

## Testes realizados

Foram testados os seguintes fluxos:

```text
Iniciar compra
Adicionar produtos ao carrinho
Somar quantidades do mesmo produto
Bloquear quantidade acima de 10 unidades
Finalizar compra
Aplicar desconto para subtotal acima de R$ 100,00
Seguir para pagamento
Pagar em dinheiro com troco
Tratar dinheiro insuficiente
Trocar forma de pagamento
Pagar no débito
Pagar no crédito parcelado
Pagar via Pix
Concluir compra
Iniciar nova compra com fluxo zerado
Voltar ao início
```

---

## Melhorias futuras

Possíveis melhorias para versões futuras:

- permitir remoção de itens do carrinho;
- permitir alteração de quantidade antes do pagamento;
- criar cadastro de produtos;
- adicionar banco de dados;
- salvar histórico de compras;
- criar login de operador;
- gerar relatório administrativo;
- criar cupom fiscal visual;
- adicionar busca por produto;
- publicar a aplicação online;
- implementar interações com JavaScript;
- criar uma versão responsiva mais completa.

---

## Autoria

Desenvolvido por **Diovanna Oliveira Betta Costa**, estudante de Análise e Desenvolvimento de Sistemas.

Projeto criado como parte dos estudos em programação, com foco em lógica, regras de negócio, fluxo de sistema, interface web e experiência do usuário.