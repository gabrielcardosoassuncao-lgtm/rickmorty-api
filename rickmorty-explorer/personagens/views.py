"""
PROJETO 1: Rick and Morty Explorer
Site em Django que lista, busca e detalha personagens de Rick and Morty.

=============================================================================
 RESPOSTAS PARA O PROFESSOR (também aparecem em /sobre/ e no README.md)
=============================================================================
"""
import requests
from django.http import Http404
from django.shortcuts import render

# ---- PERGUNTA 3: QUAL API? -> The Rick and Morty API (gratuita, sem chave) --
API_URL = "https://rickandmortyapi.com/api/character"

RESPOSTAS = {
    "1) Qual é a página principal do projeto?":
        "A rota '/' (view `home` neste arquivo, template personagens/home.html): "
        "uma grade paginada de personagens com busca por nome e filtro por status.",
    "2) Onde o código chama a API?":
        "Neste arquivo (personagens/views.py), nas funções `buscar_personagens()` "
        "e `buscar_personagem()`, nas linhas com `requests.get(...)` marcadas com "
        "'<<< CHAMADA DA API'.",
    "3) Qual API você está usando?":
        "The Rick and Morty API (https://rickandmortyapi.com/), gratuita e sem chave. "
        "Endpoint usado: /api/character.",
    "4) O que o projeto faz?":
        "Lista os personagens de Rick and Morty com foto, status e espécie, permite "
        "buscar por nome, filtrar por status (vivo/morto/desconhecido), navegar entre "
        "páginas e abrir uma página de detalhes de cada personagem.",
}

STATUS_PT = {"Alive": "Vivo", "Dead": "Morto", "unknown": "Desconhecido"}


def buscar_personagens(pagina=1, nome="", status=""):
    """Busca uma página de personagens na API (com filtros opcionais)."""
    params = {"page": pagina}
    if nome:
        params["name"] = nome
    if status:
        params["status"] = status

    resp = requests.get(API_URL, params=params, timeout=10)  # <<< CHAMADA DA API (lista)
    if resp.status_code == 404:  # a API responde 404 quando a busca não acha ninguém
        return {"results": [], "info": {"pages": 0, "count": 0}}
    resp.raise_for_status()
    return resp.json()


def buscar_personagem(personagem_id):
    """Busca um único personagem pelo id. Retorna None se não existir."""
    resp = requests.get(f"{API_URL}/{personagem_id}", timeout=10)  # <<< CHAMADA DA API (detalhe)
    if resp.status_code == 404:
        return None
    resp.raise_for_status()
    return resp.json()


def home(request):
    """PÁGINA PRINCIPAL do projeto (rota '/')."""
    nome = request.GET.get("nome", "").strip()
    status = request.GET.get("status", "").strip()
    try:
        pagina = max(int(request.GET.get("pagina", 1)), 1)
    except ValueError:
        pagina = 1

    contexto = {"nome": nome, "status": status, "pagina": pagina,
                "personagens": [], "total": 0, "total_paginas": 0, "erro": None}
    try:
        dados = buscar_personagens(pagina, nome, status)
        personagens = dados.get("results", [])
        for p in personagens:
            p["status_pt"] = STATUS_PT.get(p["status"], p["status"])
        contexto["personagens"] = personagens
        contexto["total"] = dados.get("info", {}).get("count", 0)
        contexto["total_paginas"] = dados.get("info", {}).get("pages", 0)
    except requests.RequestException:
        contexto["erro"] = "Não foi possível falar com a API agora. Tente novamente em instantes."

    contexto["anterior"] = pagina - 1 if pagina > 1 else None
    contexto["proxima"] = pagina + 1 if pagina < contexto["total_paginas"] else None
    return render(request, "personagens/home.html", contexto)


def detalhe(request, personagem_id):
    """Página de detalhes de um personagem."""
    try:
        personagem = buscar_personagem(personagem_id)
    except requests.RequestException:
        return render(request, "personagens/detalhe.html",
                      {"erro": "Não foi possível falar com a API agora."}, status=503)
    if personagem is None:
        raise Http404("Personagem não encontrado")
    personagem["status_pt"] = STATUS_PT.get(personagem["status"], personagem["status"])
    return render(request, "personagens/detalhe.html", {"p": personagem})


def sobre(request):
    """Mostra as respostas para as perguntas do professor."""
    return render(request, "personagens/sobre.html", {"respostas": RESPOSTAS})
