# Sistema de Gerenciamento de Clientes 📊

Um sistema web completo de autenticação e gerenciamento de clientes com login e senha.

## Recursos 🎯

✅ **Sistema de Login e Cadastro**
- Criar nova conta com usuário e senha
- Login seguro com criptografia de senha
- Logout seguro

✅ **Gerenciamento de Clientes**
- Adicionar novos clientes
- Listar todos os clientes
- Editar informações dos clientes
- Deletar clientes
- Organização por usuário (privado)

✅ **Banco de Dados de Clientes**
- Nome do cliente
- Valor (monetário)
- Forma de pagamento (Cartão, Dinheiro, Outro)
- Observações
- Data de criação

✅ **Dashboard**
- Visualizar total de clientes
- Visualizar valor total
- Tabela interativa com todos os clientes
- Interface moderna e intuitiva

## Instalação 🚀

### 1. Instalar Python (se não tiver)
Baixe em: https://www.python.org/downloads/

### 2. Abrir Prompt de Comando (CMD)
Pressione `Win + R`, digite `cmd` e pressione Enter

### 3. Navegar até a pasta do projeto
```bash
cd "c:\Users\curso\clientes da empresa mensal de pagamentos"
```

### 4. Criar ambiente virtual (opcional mas recomendado)
```bash
python -m venv venv
venv\Scripts\activate
```

### 5. Instalar dependências
```bash
pip install -r requirements.txt
```

## Como Usar 💻

### 1. Iniciar a aplicação
Na mesma pasta, execute:
```bash
python app.py
```

Você verá uma mensagem como:
```
 * Running on http://127.0.0.1:5000
```

### 2. Abrir no navegador
Acesse: http://127.0.0.1:5000 ou http://localhost:5000

### 3. Criar uma conta
- Clique em "Cadastre-se aqui"
- Escolha um usuário e senha
- Confirme a senha
- Clique em "Cadastrar"

### 4. Fazer login
- Use o usuário e senha que acabou de criar
- Clique em "Entrar"

### 5. Gerenciar clientes
- Clique em "Adicionar Cliente"
- Preencha os dados (nome, valor, forma de pagamento, observação)
- Clique em "Salvar Cliente"
- Na tabela você pode:
  - **Editar**: Alterar dados do cliente
  - **Deletar**: Remover cliente (com confirmação)

## Estrutura do Projeto 📁

```
clientes da empresa mensal de pagamentos/
├── app.py                 # Arquivo principal da aplicação
├── requirements.txt       # Dependências do projeto
├── README.md             # Este arquivo
├── clientes.db           # Banco de dados (criado automaticamente)
└── templates/            # Pasta com páginas HTML
    ├── login.html        # Página de login
    ├── cadastro.html     # Página de cadastro
    ├── dashboard.html    # Dashboard principal
    ├── adicionar.html    # Página para adicionar cliente
    └── editar.html       # Página para editar cliente
```

## Dados Armazenados 💾

### Usuários
- Usuário (único)
- Senha (criptografada)

### Clientes
- Nome
- Valor (número com até 2 casas decimais)
- Forma de Pagamento (Cartão / Dinheiro / Outro)
- Observação (texto opcional)
- Data de Criação
- Usuário responsável (privado por usuário)

## Segurança 🔒

- ✅ Senhas criptografadas com Werkzeug
- ✅ Sessão segura por usuário
- ✅ Cada usuário só vê seus próprios clientes
- ✅ CSRF protection (integrado no Flask)

## Solução de Problemas 🔧

### Erro: "No module named 'flask'"
```bash
pip install Flask Flask-SQLAlchemy
```

### Erro: Porta 5000 já está em uso
Feche outros programas que usem essa porta, ou modifique no app.py:
```python
app.run(debug=True, host='127.0.0.1', port=5001)  # Trocou para 5001
```

### Banco de dados corrompido
Delete o arquivo `clientes.db` e reinicie a aplicação (será recriado)

## Próximos passos / Melhorias 🌟

Possíveis adições futuras:
- Exportar dados para Excel
- Relatórios e gráficos
- Busca e filtro de clientes
- Recuperação de senha
- Autenticação com email
- Sistema de permissões (admin)
- API REST

## Suporte 💬

Se tiver dúvidas ou problemas, verifique:
1. Python está instalado corretamente
2. Todas as dependências foram instaladas
3. Nenhuma outra aplicação usa a porta 5000
4. O arquivo app.py está na pasta correta

---

**Desenvolvido com ❤️ | Sistema de Gerenciamento de Clientes v1.0**
