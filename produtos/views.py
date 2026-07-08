from django.shortcuts import render

# Create your views here.
from django.shortcuts import render

produtos = [
    {
        "id": 1,
        "nome": "Notebook Dell Inspiron",
        "categoria": "Informática",
        "preco": 4599.90,
        "descricao": "Notebook com processador Intel Core i7, 16GB de RAM, SSD de 512GB e tela Full HD de 15,6 polegadas."
    },
    {
        "id": 2,
        "nome": "Mouse Gamer RGB",
        "categoria": "Periféricos",
        "preco": 149.90,
        "descricao": "Mouse óptico com sensor de alta precisão, iluminação RGB e seis botões programáveis."
    },
    {
        "id": 3,
        "nome": "Monitor LG 24\"",
        "categoria": "Monitores",
        "preco": 899.90,
        "descricao": "Monitor IPS Full HD de 24 polegadas com taxa de atualização de 75Hz."
    },
    {
        "id": 4,
        "nome": "Teclado Mecânico",
        "categoria": "Periféricos",
        "preco": 329.90,
        "descricao": "Teclado mecânico ABNT2 com switches azuis, iluminação LED e estrutura em alumínio."
    },
    {
        "id": 5,
        "nome": "HD Externo 1TB",
        "categoria": "Armazenamento",
        "preco": 379.90,
        "descricao": "HD externo USB 3.0 com capacidade de 1TB para backup e armazenamento de arquivos."
    },
]


def lista_produtos(request):
    return render(
        request,
        "produtos/lista.html",
        {"produtos": produtos}
    )


def detalhe_produto(request, id):
    produto = next((p for p in produtos if p["id"] == id), None)

    return render(
        request,
        "produtos/detalhe.html",
        {"produto": produto}
    )