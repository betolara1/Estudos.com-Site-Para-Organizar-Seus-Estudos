# 📚 Estudos.com - Plataforma de Organização de Estudos

[![CI](https://github.com/betolara1/Estudos.com-Site-Para-Organizar-Seus-Estudos/actions/workflows/ci.yml/badge.svg)](https://github.com/betolara1/Estudos.com-Site-Para-Organizar-Seus-Estudos/actions/workflows/ci.yml)

Estudos.com é uma plataforma web desenvolvida para auxiliar estudantes na organização de seus estudos diários. O projeto foca em memorização ativa e gestão de materiais pedagógicos de forma centralizada.

## 🎯 Objetivo e Problema

**Problema:** Estudantes frequentemente se perdem em meio a diversos materiais (PDFs, anotações) e têm dificuldade em manter uma rotina de revisão eficiente, o que prejudica a retenção de conteúdo a longo prazo.

**Objetivo:** Prover uma ferramenta unificada onde o aluno possa fazer upload de suas apostilas, criar flashcards para revisões baseadas em repetição espaçada e acompanhar seu progresso de forma assíncrona.

## 🛠️ Tech Stack

| Tecnologia | Uso |
| :--- | :--- |
| **Python 3.13** | Linguagem base |
| **Django 4.2** | Framework web |
| **SQLite** | Banco de Dados (Desenvolvimento) |
| **Bootstrap 5** | Interface (Frontend) |
| **Docker** | Containerização |
| **GitHub Actions** | Integração Contínua (CI) |

## 🏗️ Arquitetura do Sistema

O projeto segue o padrão **MVT (Model-View-Template)** do Django:

```mermaid
graph TD
    User((Usuário)) -->|Interação HTTP| WebServer[Django Server / Gunicorn]
    WebServer -->|URLs| AppRouter{Router}
    
    AppRouter --> AppUsers[App: Usuarios]
    AppRouter --> AppFlash[App: Flashcard]
    AppRouter --> AppApost[App: Apostilas]
    
    AppUsers --> Auth[Django Auth]
    AppFlash --> DB[(SQLite DB)]
    AppApost --> Media[Media Storage]
    
    subgraph Apps
        AppUsers
        AppFlash
        AppApost
    end
```

## 🚀 Como Rodar

### Opção 1: Via Docker (Recomendado)

Certifique-se de ter o Docker e Docker Compose instalados.

1. Faça o build e suba os containers:
   ```bash
   docker-compose up --build
   ```
2. Acesse em: `http://localhost:8000`

### Opção 2: Desenvolvimento Local

1. Clone o repositório e crie um ambiente virtual:
   ```bash
   python -m venv venv
   source venv/bin/activate  # Ou venv\Scripts\activate no Windows
   ```
2. Instale as dependências:
   ```bash
   pip install -r requirements.txt
   ```
3. Rode as migrações:
   ```bash
   python manage.py migrate
   ```
4. Inicie o servidor:
   ```bash
   python manage.py runserver
   ```

## 📡 Exemplos de Request/Response (Rotas)

| Método | Rota | Descrição |
| :--- | :--- | :--- |
| `GET` | `/usuarios/cadastro/` | Tela de registro de novo usuário |
| `POST` | `/flashcard/novo_flashcard/` | Criação de um novo cartão de estudo |
| `GET` | `/flashcard/listar_desafio/` | Lista os desafios de estudo criados |
| `POST` | `/apostilas/adicionar_apostilas/` | Upload de arquivo PDF de apostila |

## 🧪 Testes

O projeto conta com uma suíte de testes unitários e de integração. Para rodar:

```bash
python manage.py test
```

## 📁 Estrutura do Projeto

- `study_async/`: Configurações centrais do Django.
- `usuarios/`: Gestão de autenticação e perfis.
- `flashcard/`: Lógica de criação de cards e desafios.
- `apostilas/`: Gestão de arquivos e visualizações de conteúdo.
- `templates/`: Arquivos HTML base e parciais.
- `.github/`: Workflows de automação (CI).

---
*Este projeto foi desenvolvido como parte de um estudo prático de Django e conta com auxílio de IA para otimização de fluxos e documentação.*
