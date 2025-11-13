from django.shortcuts import render, redirect
# Importa utilitários de atalho do Django:
# - render(request, template_name, context): renderiza um template e retorna HttpResponse.
# - redirect(to): retorna um HttpResponseRedirect para a URL ou nome de view indicada.
from django.http import HttpResponse
# Importa a classe HttpResponse, usada para retornar respostas HTTP simples (texto/HTML).

# As funções abaixo estão comentadas como exemplos de operações básicas com sessão.
# Mantive o código original comentado e adicionei explicações linha-a-linha para cada trecho.

# def set_session(request):
#     # armazenar valores
#     request.session['nome'] = 'Ricardo'
#     # Armazena na sessão a chave 'nome' com valor 'Ricardo'. request.session funciona como um dicionário.
#     request.session['contador'] = request.session.get('contador', 0) + 1
#     # Incrementa (ou inicializa) o contador de visitas na sessão.
#     return HttpResponse("Sessão criada/atualizada.")
#     # Retorna uma resposta simples confirmando a ação.

# def get_session(request):
#     nome = request.session.get('nome', 'Visitante')
#     # Lê 'nome' da sessão; se não existir, usa 'Visitante' como padrão.
#     contador = request.session.get('contador', 0)
#     # Lê 'contador' da sessão; padrão 0.
#     return HttpResponse(f"Olá {nome}. Você visitou {contador} vezes.")
#     # Retorna mensagem formatada com os valores lidos.

# def delete_key(request):
#     # remover uma chave
#     if 'nome' in request.session:
#         del request.session['nome']
#         # Remove a chave 'nome' da sessão caso exista.
#     return HttpResponse("Chave 'nome' removida.")
#     # Confirmação da remoção.

# def flush_session(request):
#     # remove todos os dados da sessão e cria uma nova session key
#     request.session.flush()
#     # flush() apaga todos os dados associados à sessão atual e gera uma nova session key.
#     return HttpResponse("Sessão limpa (logout).")
#     # Útil para logout seguro.

# def set_custom_expiry(request):
#     # 300 segundos (5 minutos)
#     request.session.set_expiry(300)
#     # Define uma expiração personalizada para a sessão (em segundos, ou pode ser datetime/None/0).
#     request.session['aviso'] = 'Isto expira em 5 minutos'
#     # Grava uma informação que expirará conforme definido acima.
#     return HttpResponse("Expiração personalizada definida.")
#     # Confirmação.


def add_to_cart(request, product_id):
    # View que adiciona um produto ao carrinho armazenado na sessão.
    # Parâmetros:
    # - request: HttpRequest do Django
    # - product_id: identificador do produto (pode ser int ou str)
    # Objetivo: incrementar a quantidade do produto no carrinho em 1.
    cart = request.session.get('cart', {})          # cart é um dict {product_id: quantidade}
    # Lê o dicionário 'cart' da sessão; se não existir, inicia como {}.

    cart[str(product_id)] = cart.get(str(product_id), 0) + 1
    # Converte product_id para string e atualiza a quantidade:
    # - cart.get(..., 0): obtém quantidade atual (0 se não existir)
    # - soma 1 e atribui de volta a cart[str(product_id)].
    # Usar string evita problemas de serialização ou chaves mistas (int vs str).

    request.session['cart'] = cart
    # Reatribui o dicionário atualizado na sessão. Reatribuir garante que o backend detecte a modificação
    # e persista as mudanças. (Modificar em-place pode requerer request.session.modified = True).

    return redirect('show_cart')
    # Após adicionar, redireciona para a página/rota nomeada 'show_cart' para evitar repost no refresh.


def show_cart(request):
    # View para exibir o conteúdo do carrinho salvo na sessão.
    # Recebe apenas request e renderiza um template com as informações.

    cart = request.session.get('cart', {})
    # Recupera o carrinho atual; se não existir, usa dicionário vazio.

    # em app real, buscar produtos no DB por id
    # Comentário: aqui o código retorna apenas o dicionário com IDs e quantidades.
    # Em uma aplicação real você buscaria os objetos Product no banco para obter nome/preço/imagem
    # e construir um contexto mais rico para o template.

    return render(request, 'cart.html', {'cart': cart})
    # Renderiza o template 'cart.html' passando o dicionário 'cart' no contexto.


def remove_from_cart(request, product_id):
    # View para remover totalmente um produto do carrinho (não apenas decrementar quantidade).
    cart = request.session.get('cart', {})
    # Lê o carrinho atual (ou inicia como {}).

    cart.pop(str(product_id), None)
    # Remove a chave correspondente ao product_id (convertido para str).
    # pop(key, None) evita KeyError se a chave não existir.

    request.session['cart'] = cart
    # Reatribui o carrinho atualizado à sessão para garantir persistência.

    return redirect('show_cart')
    # Redireciona para exibir o carrinho atualizado.