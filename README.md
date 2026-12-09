<div align="center">

# 📚 Estudos.com

**Plataforma web para estudar com flashcards: monte desafios por categoria e dificuldade, responda e veja um relatório de acertos. Também guarda as suas apostilas em PDF.**

[![CI](https://github.com/betolara1/Estudos.com-Site-Para-Organizar-Seus-Estudos/actions/workflows/ci.yml/badge.svg)](https://github.com/betolara1/Estudos.com-Site-Para-Organizar-Seus-Estudos/actions/workflows/ci.yml)
![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)
![Django](https://img.shields.io/badge/Django_4.2-092E20?style=flat-square&logo=django&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-003B57?style=flat-square&logo=sqlite&logoColor=white)
![Bootstrap](https://img.shields.io/badge/Bootstrap_5-7952B3?style=flat-square&logo=bootstrap&logoColor=white)
![Docker](https://img.shields.io/badge/Docker-2496ED?style=flat-square&logo=docker&logoColor=white)

</div>

---

## 📌 Sobre o projeto

Ler o material várias vezes ajuda pouco; **testar a memória** (recordação ativa) fixa muito mais. O **Estudos.com** aplica essa ideia: o aluno cria flashcards com pergunta, resposta, categoria e dificuldade, gera **desafios** sorteando cartas e, no fim, recebe um **relatório de acertos e erros por categoria** para saber o que revisar.

As apostilas em PDF ficam no mesmo lugar, com contagem de visualizações.

---

## 📸 Demonstração

> 📷 *Prints das telas em breve.*

---

## ✨ Funcionalidades

- **Cadastro e login** com o sistema de autenticação do Django.
- **Flashcards** com pergunta, resposta, categoria e dificuldade (fácil, média, difícil); filtros por categoria e dificuldade.
- **Desafios:** escolhe categorias, dificuldade e quantidade de perguntas, e o sistema sorteia as cartas.
- **Responder** cada carta marcando se acertou ou errou.
- **Relatório do desafio com gráficos (Chart.js)**: acertos e erros e o desempenho por categoria.
- **Apostilas em PDF:** upload, leitura no navegador e contagem de visualizações por IP.

---

## 🏗️ Arquitetura

Padrão **MVT** do Django, dividido em 3 apps:

```mermaid
graph LR
    U((Aluno)) --> URL[urls.py]
    URL --> US[app usuarios<br/>cadastro · login]
    URL --> FC[app flashcard<br/>cartas · desafios · relatório]
    URL --> AP[app apostilas<br/>upload · leitura]
    US & FC & AP --> DB[(SQLite)]
    AP --> M[/media/ PDFs/]
```

### Modelo de dados

```mermaid
erDiagram
    USER ||--o{ FLASHCARD : cria
    CATEGORIA ||--o{ FLASHCARD : agrupa
    USER ||--o{ DESAFIO : faz
    DESAFIO }o--o{ CATEGORIA : filtra
    DESAFIO ||--o{ FLASHCARD_DESAFIO : contém
    FLASHCARD ||--o{ FLASHCARD_DESAFIO : "é sorteado em"
    USER ||--o{ APOSTILA : envia
    APOSTILA ||--o{ VIEW_APOSTILA : registra
```

| Decisão | Por quê |
|---|---|
| **`FlashcardDesafio` como tabela intermediária** | A mesma carta pode estar em vários desafios, cada um com o seu resultado (respondido, acertou) |
| **Um app Django por domínio** | Usuários, flashcards e apostilas evoluem de forma independente |
| **Configuração por variáveis de ambiente** (`SECRET_KEY`, `DEBUG`) | O mesmo código roda em desenvolvimento e em produção |
| **Gunicorn + Docker** | Pronto para deploy |

---

## 🛠️ Tecnologias

| Camada | Tecnologia |
|---|---|
| Back-end | Python · Django 4.2 · Gunicorn |
| Banco | SQLite |
| Front-end | Django Templates · Bootstrap 5 · JavaScript · Chart.js |
| Testes / CI | Django TestCase · GitHub Actions (flake8 + testes) |
| Infra | Docker · Docker Compose |

---

## 🚀 Como executar

```bash
git clone https://github.com/betolara1/Estudos.com-Site-Para-Organizar-Seus-Estudos.git
cd Estudos.com-Site-Para-Organizar-Seus-Estudos
docker compose up --build              # http://localhost:8000
```

Sem Docker:

```bash
python -m venv venv
venv\Scripts\activate                  # Linux/macOS: source venv/bin/activate
pip install -r requirements.txt
python manage.py migrate
python manage.py runserver
```

---

## 🗺️ Rotas principais

| Rota | Tela |
|---|---|
| `/usuarios/cadastro/` · `/usuarios/login/` | Cadastro e login |
| `/flashcard/novo_flashcard/` | Criar e filtrar flashcards |
| `/flashcard/iniciar_desafio/` | Montar um desafio |
| `/flashcard/desafio/<id>/` | Responder o desafio |
| `/flashcard/relatorio/<id>/` | Relatório de acertos |
| `/apostilas/adicionar_apostilas/` | Enviar e listar apostilas |

---

## 🧪 Testes e CI

10 testes com o **TestCase do Django**: cadastro (sucesso e senhas diferentes), login (sucesso e falha), criação de flashcards e categorias, e upload de apostilas. O **GitHub Actions** roda lint (flake8) e os testes a cada push.

```bash
python manage.py test
```

---

## 📂 Estrutura

```
├── study_async/      # configurações do projeto
├── usuarios/         # cadastro, login e logout
├── flashcard/        # flashcards, desafios e relatório
├── apostilas/        # upload e leitura de PDFs
├── templates/        # layout base, parciais e arquivos estáticos
└── Dockerfile · docker-compose.yml
```

---

## 🗺️ Próximos passos

- [ ] Repetição espaçada: agendar a revisão das cartas que o aluno errou
- [ ] PostgreSQL em produção e deploy público
- [ ] Prints neste README

---

## 👨‍💻 Autor

**Roberto Kantovitz Lara**, desenvolvedor Java Full Stack
[LinkedIn](https://www.linkedin.com/in/robertokantovitzlara) · [GitHub](https://github.com/betolara1)
