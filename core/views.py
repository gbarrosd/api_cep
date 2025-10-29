from rest_framework.decorators import api_view
import requests
from rest_framework.response import Response
from core.models import Cidade

@api_view(['GET'])
def get_api(request):
    data = requests.get('https://viacep.com.br/ws/59360000/json/').json()

    return Response(data)

@api_view(['GET'])
def procurar_cep(request, cep):
    cep_sem_hifen = cep.replace("-", "")
    existe_cep_banco = Cidade.objects.filter(cep=cep_sem_hifen).first()
    if existe_cep_banco:
        data = {
            "nome": existe_cep_banco.nome,
            "cep": existe_cep_banco.cep,
            "banco": True
        }
        return Response(data)
    
    data = requests.get(f'https://viacep.com.br/ws/{cep}/json/').json()
    cep_sem_hifen = data['cep'].replace("-", "")
    cidade = Cidade(nome=data['localidade'], cep=cep_sem_hifen)
    cidade.save()

    return Response(data)
