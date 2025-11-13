# Django Session Project

## Passo-a-passo para instalação

Siga as etapas abaixo para configurar e executar este projeto após cloná-lo do GitHub:

1. **Clone o repositório**:
   ```bash
   git clone https://github.com/ricardoazeredo/django-session.git
   cd django-session
   ```

2. **Crie e ative um ambiente virtual**:
   - No Windows (PowerShell):
     ```powershell
     python -m venv venv
     .\venv\Scripts\Activate.ps1
     ```
   - No Linux/Mac:
     ```bash
     python3 -m venv venv
     source venv/bin/activate
     ```

3. **Instale as dependências**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure o banco de dados**:
   - Execute as migrações para criar as tabelas no banco de dados:
     ```bash
     python manage.py migrate
     ```

5. **Inicie o servidor de desenvolvimento**:
   ```bash
   python manage.py runserver
   ```

6. **Acesse o projeto no navegador**:
   - Abra o navegador e vá para: [http://127.0.0.1:8000/](http://127.0.0.1:8000/)

---

## Funcionalidades do Projeto

Este projeto demonstra o uso de sessões no Django para gerenciar dados persistentes entre requisições. Abaixo estão as funcionalidades detalhadas:

### 1. **Gerenciamento de Sessões**

- **Criar/Atualizar Sessão**:
  - Função `set_session`: Armazena valores na sessão, como o nome do usuário e um contador de visitas.
  - Exemplo: Após acessar esta view, a sessão conterá os dados `{'nome': 'Ricardo', 'contador': 1}`.

- **Ler Sessão**:
  - Função `get_session`: Recupera valores armazenados na sessão, como o nome e o contador de visitas.
  - Exemplo: Retorna uma mensagem como "Olá Ricardo. Você visitou 1 vezes."

- **Remover Chave Específica**:
  - Função `delete_key`: Remove uma chave específica da sessão (ex.: `nome`).

- **Limpar Sessão**:
  - Função `flush_session`: Remove todos os dados da sessão e gera uma nova session key. Útil para logout seguro.

- **Definir Expiração Personalizada**:
  - Função `set_custom_expiry`: Define um tempo de expiração para a sessão (ex.: 5 minutos).

### 2. **Carrinho de Compras**

- **Adicionar ao Carrinho**:
  - Função `add_to_cart`: Adiciona um produto ao carrinho armazenado na sessão. Incrementa a quantidade se o produto já estiver no carrinho.
  - Exemplo: Após adicionar o produto com ID 1, o carrinho conterá `{'1': 1}`.

- **Exibir Carrinho**:
  - Função `show_cart`: Renderiza o template `cart.html` com os itens do carrinho.
  - Exemplo: Mostra os produtos e suas quantidades no carrinho.

- **Remover do Carrinho**:
  - Função `remove_from_cart`: Remove completamente um produto do carrinho.
  - Exemplo: Após remover o produto com ID 1, o carrinho ficará vazio `{}`.

---

## Estrutura do Projeto

- **`acesso/`**:
  - Contém as views relacionadas ao gerenciamento de sessões e carrinho de compras.
  - Arquivo `views.py`: Implementa as funções mencionadas acima.

- **`sessao/`**:
  - Configurações principais do projeto Django (ex.: `settings.py`, `urls.py`).

- **`templates/cart.html`**:
  - Template usado para exibir o carrinho de compras.

---

Este projeto é uma demonstração prática de como usar sessões no Django para armazenar e manipular dados entre requisições. Sinta-se à vontade para expandir as funcionalidades ou integrar com um banco de dados para gerenciar produtos de forma mais robusta.