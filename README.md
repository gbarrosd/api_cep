# API de CEP - Live Coding

Este projeto foi desenvolvido durante o **Live Coding do Edital do LAIS**.  
A aplicação consiste em uma **API em Django + Django REST Framework** que consome uma API externa de CEP, permitindo realizar consultas de endereços a partir de um CEP informado.

---

## 🚀 Tecnologias Utilizadas
- [Python 3](https://www.python.org/)
- [Django](https://www.djangoproject.com/)
- [Django REST Framework](https://www.django-rest-framework.org/)

---

## ⚙️ Funcionalidades
- Consulta de informações de endereço a partir de um CEP.
- Retorno dos dados em formato JSON.
- Grava os dados retornados no banco.
- Estrutura simples para fins de demonstração em live coding.

---

## 📂 Como rodar o projeto localmente

1. Clone este repositório:
   ```bash
   git clone git@github.com:gbarrosd/api_cep.git
   cd NOME_DO_REPO

2. Crie e ative um ambiente virtual:
   ```bash
    python3 -m venv venv
    source venv/bin/activate


1. Instale as dependências:
   ```bash
   pip install -r requirements.txt


1. Execute as migrações:
   ```bash
   python manage.py migrate


1. Inicie o servidor:
   ```bash
   python manage.py runserver

1. Acesse no navegador:
   ```bash
   (http://127.0.0.1:8000/


-> Procurar CEP

URL: /procurar_cep/<cep>/

Método: GET

Descrição: Consulta informações de um CEP.

Se o CEP já estiver salvo no banco, retorna os dados de lá.

Caso contrário, consulta na API do ViaCEP, salva no banco e retorna o resultado.

Exemplo:

  ```bash
   GET http://127.0.0.1:8000/procurar_cep/01001000/

   {
    "cep": "01001-000",
    "logradouro": "Praça da Sé",
    "complemento": "lado ímpar",
    "bairro": "Sé",
    "localidade": "São Paulo",
    "uf": "SP",
    "ibge": "3550308",
    "gia": "1004",
    "ddd": "11",
    "siafi": "7107"
  }



Quando vier do banco:


{
  "nome": "São Paulo",
  "cep": "01001000",
  "banco": true
}
}



