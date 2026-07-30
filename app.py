# Importa os recursos do Flask usados no projeto
from flask import Flask, render_template, request, redirect, url_for, session

# Cria a aplicação Flask
app = Flask(__name__)

# Chave necessária para o Flask conseguir usar session
app.secret_key = "caixa_supermercado_dio"

# Catálogo fixo de produtos do supermercado
catalogo_produtos = [
    {"codigo": 1, "nome": "Arroz", "preco": 25.00},
    {"codigo": 2, "nome": "Feijão", "preco": 9.00},
    {"codigo": 3, "nome": "Café", "preco": 18.00},
    {"codigo": 4, "nome": "Leite", "preco": 6.00},
    {"codigo": 5, "nome": "Açúcar", "preco": 5.00},
    {"codigo": 6, "nome": "Óleo", "preco": 8.00}
]

# Função para calcular o subtotal da compra
def calcular_subtotal(carrinho):
    subtotal = 0

    for item in carrinho:
        subtotal = subtotal + item["subtotal_item"]

    return subtotal

# Função para calcular desconto e total final
def calcular_total_final(subtotal):
    if subtotal > 100:
        desconto = subtotal * 0.10
    else:
        desconto = 0
    total_final = subtotal - desconto
    return desconto, total_final

# Rota da tela inicial
@app.route("/", methods=["GET", "POST"])
def index():
    if request.method == "POST":
        opcao_inicio = request.form["inicio"]

        if opcao_inicio == "0":
            # Ao iniciar uma nova compra, limpamos qualquer compra anterior
            session.clear()
            return redirect(url_for("catalogo"))

        else:
            return render_template(
                "index.html",
                erro="Opção inválida. Digite 0 para iniciar uma nova compra."
            )
    return render_template("index.html")

# Rota do catálogo e registro de produtos
@app.route("/catalogo", methods=["GET", "POST"])
def catalogo():
    carrinho = session.get("carrinho", [])

    if request.method == "POST":
        acao = request.form["acao"]

        # Ação para adicionar produto ao carrinho
        if acao == "adicionar_produto":
            codigo_produto = int(request.form["produto"])
            quantidade = int(request.form["quantidade"])

            produto_encontrado = None

            # Procura o produto escolhido dentro do catálogo
            for produto in catalogo_produtos:
                if produto["codigo"] == codigo_produto:
                    produto_encontrado = produto

            # Valida se o produto existe
            if produto_encontrado == None:
                return render_template(
                    "catalogo.html",
                    catalogo=catalogo_produtos,
                    carrinho=carrinho,
                    erro="Produto inválido. Escolha uma opção de 1 a 6."
                )

            # Valida a quantidade escolhida
            if quantidade < 1 or quantidade > 10:
                return render_template(
                    "catalogo.html",
                    catalogo=catalogo_produtos,
                    carrinho=carrinho,
                    erro="Quantidade inválida. Escolha de 1 a 10 unidades."
                )

            produto_ja_existe = False

            # Verifica se o produto já está no carrinho
            for item in carrinho:
                if item["codigo"] == produto_encontrado["codigo"]:
                    nova_quantidade = item["quantidade"] + quantidade

                    # Regra: cada produto pode ter no máximo 10 unidades
                    if nova_quantidade > 10:
                        return render_template(
                            "catalogo.html",
                            catalogo=catalogo_produtos,
                            carrinho=carrinho,
                            erro="Limite excedido. Cada produto pode ter no máximo 10 unidades."
                        )

                    item["quantidade"] = nova_quantidade
                    item["subtotal_item"] = item["preco"] * item["quantidade"]
                    produto_ja_existe = True

            # Se o produto ainda não estava no carrinho, adiciona com append
            if produto_ja_existe == False:
                carrinho.append({
                    "codigo": produto_encontrado["codigo"],
                    "nome": produto_encontrado["nome"],
                    "preco": produto_encontrado["preco"],
                    "quantidade": quantidade,
                    "subtotal_item": produto_encontrado["preco"] * quantidade
                })

            # Salva o carrinho atualizado na session
            session["carrinho"] = carrinho

            return render_template(
                "catalogo.html",
                catalogo=catalogo_produtos,
                carrinho=carrinho,
                mensagem="Produto adicionado ao carrinho."
            )

        # Ação para decidir se continua comprando ou finaliza
        elif acao == "decidir_fluxo":
            opcao = request.form["opcao"]

            if opcao == "1":
                return render_template(
                    "catalogo.html",
                    catalogo=catalogo_produtos,
                    carrinho=carrinho,
                    mensagem="Continue registrando os produtos da compra."
                )

            elif opcao == "2":
                if len(carrinho) == 0:
                    return render_template(
                        "catalogo.html",
                        catalogo=catalogo_produtos,
                        carrinho=carrinho,
                        erro="Não é possível finalizar uma compra sem produtos."
                    )

                return redirect(url_for("resumo"))

            else:
                return render_template(
                    "catalogo.html",
                    catalogo=catalogo_produtos,
                    carrinho=carrinho,
                    erro="Opção inválida. Digite 1 para adicionar mais produtos ou 2 para finalizar."
                )

    return render_template(
        "catalogo.html",
        catalogo=catalogo_produtos,
        carrinho=carrinho
    )

# Rota do resumo da compra
@app.route("/resumo", methods=["GET", "POST"])
def resumo():
    carrinho = session.get("carrinho", [])

    if len(carrinho) == 0:
        return redirect(url_for("catalogo"))

    subtotal = calcular_subtotal(carrinho)
    desconto, total_final = calcular_total_final(subtotal)

    # Guarda os valores para serem usados depois na etapa de pagamento
    session["subtotal"] = subtotal
    session["desconto"] = desconto
    session["total_final"] = total_final

    if request.method == "POST":
        opcao = request.form["opcao"]

        if opcao == "1":
            return redirect(url_for("pagamento"))

        elif opcao == "2":
            session.clear()
            return redirect(url_for("index"))

        else:
            return render_template(
                "resumo.html",
                carrinho=carrinho,
                subtotal=subtotal,
                desconto=desconto,
                total_final=total_final,
                erro="Opção inválida. Digite 1 para seguir ao pagamento ou 2 para reiniciar a compra."
            )

    return render_template(
        "resumo.html",
        carrinho=carrinho,
        subtotal=subtotal,
        desconto=desconto,
        total_final=total_final
    )

# Rota de escolha da forma de pagamento
@app.route("/pagamento", methods=["GET", "POST"])
def pagamento():
    carrinho = session.get("carrinho", [])

    if len(carrinho) == 0:
        return redirect(url_for("catalogo"))

    total_final = session.get("total_final", 0)

    if request.method == "POST":
        forma_pagamento = request.form["pagamento"]

        if forma_pagamento == "1":
            return redirect(url_for("dinheiro"))

        elif forma_pagamento == "2":
            session["forma_pagamento"] = "Cartão de débito"
            session["mensagem_pagamento"] = "Pagamento no débito aprovado."
            return redirect(url_for("concluido"))

        elif forma_pagamento == "3":
            return redirect(url_for("credito"))

        elif forma_pagamento == "4":
            return redirect(url_for("pix"))

        else:
            return render_template(
                "pagamento.html",
                total_final=total_final,
                erro="Opção inválida. Escolha uma forma de pagamento de 1 a 4."
            )

    return render_template("pagamento.html", total_final=total_final)


# Rota do pagamento em dinheiro
@app.route("/dinheiro", methods=["GET", "POST"])
def dinheiro():
    carrinho = session.get("carrinho", [])

    if len(carrinho) == 0:
        return redirect(url_for("catalogo"))

    total_final = session.get("total_final", 0)

    if request.method == "POST":
        valor_recebido = float(request.form["valor_recebido"])

        if valor_recebido <= 0:
            return render_template(
                "dinheiro.html",
                total_final=total_final,
                erro="Valor inválido. Informe um valor maior que zero."
            )

        elif valor_recebido < total_final:
            session["valor_recebido_insuficiente"] = valor_recebido
            return redirect(url_for("dinheiro_insuficiente"))

        else:
            troco = valor_recebido - total_final

            session["forma_pagamento"] = "Dinheiro"
            session["valor_recebido"] = valor_recebido
            session["troco"] = troco
            session["mensagem_pagamento"] = "Pagamento em dinheiro concluído."

            return redirect(url_for("concluido"))

    return render_template("dinheiro.html", total_final=total_final)

# Rota para tratar dinheiro insuficiente
@app.route("/dinheiro_insuficiente", methods=["GET", "POST"])
def dinheiro_insuficiente():
    carrinho = session.get("carrinho", [])

    if len(carrinho) == 0:
        return redirect(url_for("catalogo"))

    total_final = session.get("total_final", 0)
    valor_recebido = session.get("valor_recebido_insuficiente", 0)

    if request.method == "POST":
        opcao = request.form["opcao"]

        if opcao == "1":
            return redirect(url_for("dinheiro"))

        elif opcao == "2":
            return redirect(url_for("pagamento"))

        else:
            return render_template(
                "dinheiro_insuficiente.html",
                total_final=total_final,
                valor_recebido=valor_recebido,
                erro="Opção inválida. Digite 1 para inserir novo valor ou 2 para escolher outra forma de pagamento."
            )

    return render_template(
        "dinheiro_insuficiente.html",
        total_final=total_final,
        valor_recebido=valor_recebido
    )

# Rota do pagamento no crédito
@app.route("/credito", methods=["GET", "POST"])
def credito():
    carrinho = session.get("carrinho", [])

    if len(carrinho) == 0:
        return redirect(url_for("catalogo"))

    total_final = session.get("total_final", 0)

    if request.method == "POST":
        parcelas = int(request.form["parcelas"])

        if parcelas < 1 or parcelas > 3:
            return render_template(
                "credito.html",
                total_final=total_final,
                erro="Opção inválida. O crédito pode ser parcelado de 1 a 3 vezes sem juros."
            )

        valor_parcela = total_final / parcelas

        session["forma_pagamento"] = "Cartão de crédito"
        session["parcelas"] = parcelas
        session["valor_parcela"] = valor_parcela
        session["mensagem_pagamento"] = "Pagamento no crédito aprovado."

        return redirect(url_for("concluido"))

    return render_template("credito.html", total_final=total_final)

# Rota do pagamento via Pix
@app.route("/pix", methods=["GET", "POST"])
def pix():
    carrinho = session.get("carrinho", [])

    if len(carrinho) == 0:
        return redirect(url_for("catalogo"))

    total_final = session.get("total_final", 0)

    if request.method == "POST":
        opcao = request.form["opcao"]

        if opcao == "1":
            session["forma_pagamento"] = "Pix"
            session["mensagem_pagamento"] = "Pagamento via Pix confirmado."
            return redirect(url_for("concluido"))

        else:
            return render_template(
                "pix.html",
                total_final=total_final,
                erro="Opção inválida. Digite 1 para confirmar o pagamento via Pix."
            )

    return render_template("pix.html", total_final=total_final)

# Rota de compra concluída
@app.route("/concluido", methods=["GET", "POST"])
def concluido():
    carrinho = session.get("carrinho", [])

    if len(carrinho) == 0:
        return redirect(url_for("index"))

    subtotal = session.get("subtotal", 0)
    desconto = session.get("desconto", 0)
    total_final = session.get("total_final", 0)

    forma_pagamento = session.get("forma_pagamento", "")
    mensagem_pagamento = session.get("mensagem_pagamento", "")

    valor_recebido = session.get("valor_recebido", 0)
    troco = session.get("troco", 0)

    parcelas = session.get("parcelas", 0)
    valor_parcela = session.get("valor_parcela", 0)

    if request.method == "POST":
        opcao = request.form["opcao"]

        if opcao == "1":
            session.clear()
            return redirect(url_for("catalogo"))

        elif opcao == "2":
            session.clear()
            return redirect(url_for("index"))

        else:
            return render_template(
                "concluido.html",
                carrinho=carrinho,
                subtotal=subtotal,
                desconto=desconto,
                total_final=total_final,
                forma_pagamento=forma_pagamento,
                mensagem_pagamento=mensagem_pagamento,
                valor_recebido=valor_recebido,
                troco=troco,
                parcelas=parcelas,
                valor_parcela=valor_parcela,
                erro="Opção inválida. Digite 1 para iniciar nova compra ou 2 para voltar ao início."
            )

    return render_template(
        "concluido.html",
        carrinho=carrinho,
        subtotal=subtotal,
        desconto=desconto,
        total_final=total_final,
        forma_pagamento=forma_pagamento,
        mensagem_pagamento=mensagem_pagamento,
        valor_recebido=valor_recebido,
        troco=troco,
        parcelas=parcelas,
        valor_parcela=valor_parcela
    )

# Faz o sistema rodar
if __name__ == "__main__":
    app.run(debug=True)