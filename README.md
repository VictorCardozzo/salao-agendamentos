# 💇‍♀️ Sistema de Agendamentos — Salão Transforme

Aplicação web full-stack desenvolvida em **Python** e **Flask** para gestão de agendamentos de salão de beleza, contando com interface pública para clientes e painel administrativo protegido para controle diário de horários e faturamento.

🔗 **Aplicação em Produção:** [salaotransforme.pythonanywhere.com](https://salaotransforme.pythonanywhere.com)

---

## ✨ Funcionalidades

### 🌐 Área Pública (Clientes)
* **Calendário Interativo:** Navegação rápida por datas e visualização semanal dos dias disponíveis.
* **Agendamento Multi-Serviços:** Seleção de um ou mais procedimentos no mesmo atendimento com consulta de horários livres em tempo real.
* **Privacidade (LGPD):** A agenda pública exibe apenas a disponibilidade dos horários (livre/ocupado), mantendo nomes e dados das clientes visíveis exclusivamente no painel administrativo.
* **Acessibilidade:** Modo de **Alto Contraste** integrado em todas as telas com preferência salva no navegador (`localStorage`).

### 🔐 Painel Administrativo (Painel da Bete)
* **Acesso Restrito:** Autenticação baseada em sessão com credenciais configuradas via variáveis de ambiente (`SENHA_ADMIN` e `SECRET_KEY`).
* **Indicadores Diários:** Contagem automática do total de clientes agendadas e cálculo da previsão de faturamento do dia (`Previsão do Dia`).
* **Gestão de Agenda:** Visualização detalhada dos serviços marcados por cliente e opção de cancelamento/exclusão de horários.

---

## 🛠️ Tecnologias Utilizadas

* **Back-end:** Python 3, Flask, Flask-SQLAlchemy
* **Banco de Dados:** SQLite
* **Front-end:** HTML5, CSS3 (identidade visual *Boutique Chic*), JavaScript (Vanilla) e Jinja2
* **Testes Automatizados:** Pytest
* **Hospedagem:** PythonAnywhere (WSGI)

---

## 📁 Estrutura do Projeto

```text
salao-agendamentos/
├── app/
│   ├── __init__.py          # Factory da aplicação Flask (create_app)
│   ├── models.py            # Modelos do banco de dados (SQLAlchemy)
│   ├── routes.py            # Rotas públicas, API de horários e painel admin
│   ├── static/
│   │   └── css/
│   │       └── style.css    # Estilização global e tema de alto contraste
│   └── templates/
│       ├── index.html       # Página pública de agendamento
│       ├── login.html       # Tela de autenticação administrativa
│       └── admin.html       # Painel de controle diário
├── instance/
│   └── salao.db             # Banco de dados SQLite (ignorado no Git)
├── tests/
│   ├── test_agendamento.py  # Testes de regras de negócio de agendamento
│   ├── test_models.py       # Testes dos modelos do banco
│   └── test_rotas.py        # Testes das rotas HTTP e autenticação
├── .gitignore
├── pytest.ini
├── requirements.txt
└── run.py                   # Ponto de entrada para execução local
```

---

## 🚀 Como Executar Localmente

1. **Clone o repositório:**
   ```bash
   git clone https://github.com/VictorCardozzo/salao-agendamentos.git
   cd salao-agendamentos
   ```

2. **Crie e ative o ambiente virtual:**
   ```bash
   python -m venv venv
   # Windows (Git Bash):
   source venv/Scripts/activate
   # Linux/macOS:
   source venv/bin/activate
   ```

3. **Instale as dependências:**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure as variáveis de ambiente (opcional em desenvolvimento):**
   Por padrão, o ambiente local utiliza valores de fallback, mas você pode definir suas próprias chaves:
   ```bash
   export SECRET_KEY="sua-chave-secreta"
   export SENHA_ADMIN="sua-senha-admin"
   ```

5. **Inicie o servidor:**
   ```bash
   python run.py
   ```
   Acesse `[http://127.0.0.1:5000](http://127.0.0.1:5000)` no navegador.

---

## 🧪 Testes Automatizados

Para executar a suíte de testes com `pytest`:

```bash
pytest
```

---

## ☁️ Atualização em Produção (PythonAnywhere)

Sempre que novas alterações forem enviadas para a branch `main` do GitHub:

1. Abra o console **Bash** no PythonAnywhere e atualize o código:
   ```bash
   cd ~/salao-agendamentos && git pull origin main
   ```
2. Acesse a aba **Web** e clique em **Reload** para aplicar as mudanças sem afetar os registros salvos no `salao.db`.