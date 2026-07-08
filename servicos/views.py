from django.shortcuts import render

servicos = [
    {
        "id": 1,
        "nome_servico": "Desenvolvimento de Websites",
        "responsavel": "Ana Souza",
        "tempo_estimado": "40 horas",
        "requisitos": "Levantamento de requisitos, identidade visual aprovada e conteúdo fornecido pelo cliente."
    },
    {
        "id": 2,
        "nome_servico": "Desenvolvimento de Sistema",
        "responsavel": "Carlos Lima",
        "tempo_estimado": "120 horas",
        "requisitos": "Documento de requisitos, aprovação do protótipo e definição das regras de negócio."
    },
    {
        "id": 3,
        "nome_servico": "Consultoria em TI",
        "responsavel": "Mariana Alves",
        "tempo_estimado": "16 horas",
        "requisitos": "Agendamento prévio, diagnóstico inicial e acesso às informações necessárias."
    },
    {
        "id": 4,
        "nome_servico": "Manutenção de Computadores",
        "responsavel": "João Pedro",
        "tempo_estimado": "8 horas",
        "requisitos": "Equipamento disponível para análise e autorização do cliente."
    },
    {
        "id": 5,
        "nome_servico": "Implantação de Rede",
        "responsavel": "Fernanda Rocha",
        "tempo_estimado": "32 horas",
        "requisitos": "Infraestrutura preparada, cabeamento instalado e equipamentos disponíveis."
    },
]

def lista_servicos(request):
    return render(
        request,
        "servicos/lista.html",
        {"servicos": servicos}
    )


def detalhe_servico(request, id):
    servico = next((s for s in servicos if s["id"] == id), None)

    return render(
        request,
        "servicos/detalhe.html",
        {"servico": servico}
    )
