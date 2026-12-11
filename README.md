# Painel de Acesso do Funcionário

Sistema web de autenticação corporativa onde o colaborador informa seu **número de registro** e sua **data de nascimento** como senha. A interface interna permanece totalmente bloqueada até que o back-end valide os dados diretamente no banco de dados.

## Como funciona

1. **Front-end (HTML, CSS e JS):** exibe a tela de login e envia as credenciais via requisição assíncrona (`POST /api/login`).
2. **Back-end (Python + Flask):** recebe os dados, executa uma consulta parametrizada no banco SQLite e verifica se o registro e a data de nascimento correspondem a um colaborador cadastrado.
3. **Controle de Interface:** caso a validação falhe (`401 Unauthorized`), o acesso é negado com alerta visual. Se os dados conferirem (`200 OK`), a tela de login é ocultada e o painel interno com as informações do funcionário é liberado.


## Tecnologias Utilizadas

- **Front-end:** HTML5, CSS3, JavaScript (Vanilla / Fetch API)
- **Back-end:** Python 3, Flask
- **Banco de Dados:** SQLite3 (consultas parametrizadas para prevenção de SQL Injection)

## Estrutura do Projeto

```text
employee-access-portal/
├── backend/
│   ├── app.py          # Servidor Flask e rotas da API
│   └── database.py     # Criação da tabela, dados de exemplo e validação
├── frontend/
│   ├── index.html      # Tela de login e estrutura do painel liberado
│   ├── style.css       # Estilização responsiva e estados de erro/sucesso
│   └── app.js          # Lógica de requisição, bloqueio e liberação de tela
├── .gitignore
├── requirements.txt
└── README.md
```

## Como rodar

Clone o repositório, instale as dependências e inicie o servidor:

```bash
git clone [https://github.com/Mindvictor/employee-access-portal.git](https://github.com/Mindvictor/employee-access-portal.git)
cd employee-access-portal
pip install -r requirements.txt
python backend/app.py


