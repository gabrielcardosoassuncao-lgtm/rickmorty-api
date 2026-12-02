# Rick and Morty Explorer

Site feito com **Django** que consome a **The Rick and Morty API** para listar, buscar e
detalhar os personagens da série.

## O que o projeto faz
- Lista os personagens com foto, status e espécie, em grade paginada
- Busca por nome e filtro por status (vivo / morto / desconhecido)
- Página de detalhes com espécie, gênero, origem, localização e nº de episódios
- Página `/sobre/` com as respostas para as perguntas do professor

## Respostas para o professor
1. **Qual é a página principal?** A rota `/` (view `home` em `personagens/views.py`, template `personagens/templates/personagens/home.html`).
2. **Onde o código chama a API?** Em `personagens/views.py`, nas funções `buscar_personagens()` e `buscar_personagem()` (linhas com `requests.get`, marcadas com `<<< CHAMADA DA API`).
3. **Qual API?** The Rick and Morty API — https://rickandmortyapi.com/ (gratuita, sem chave). Endpoint: `/api/character`.
4. **O que o projeto faz?** Lista, busca, filtra e detalha personagens de Rick and Morty.

## Como rodar
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```
Abra http://127.0.0.1:8000/

## Tecnologias
Python, Django, requests, HTML/CSS (sem frameworks de front-end).
