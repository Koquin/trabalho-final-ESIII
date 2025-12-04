# Animal Hotels Backend

Backend em FastAPI com autenticação JWT para o sistema Animal Hotels.

## 📁 Estrutura do Projeto

```
src/
├── main.py                 # Ponto de entrada da aplicação
├── repositories/
│   └── user_repository.py  # Camada de dados (mock)
├── services/
│   └── auth_service.py     # Lógica de negócios
├── routers/
│   └── auth_router.py      # Definição de endpoints
├── middleware/
│   └── cors_middleware.py  # Configuração CORS
└── utils/
    └── jwt_handler.py      # Utilitários JWT
```

## 🚀 Instalação e Execução

### Pré-requisitos
- Python 3.8+
- pip

### 1. Instalar Dependências
```bash
pip install -r requirements.txt
```

### 2. Configurar Variáveis de Ambiente
Edite o arquivo `.env`:
```bash
FASTAPI_ENV=development
JWT_SECRET=your-secret-key-change-in-production
JWT_EXPIRATION=3600
FRONTEND_URL=http://localhost:5173
PORT=8000
```

### 3. Executar o Servidor
```bash
python -m src.main
```

Ou use o script:
```bash
chmod +x run.sh
./run.sh
```

O servidor iniciará em `http://localhost:8000`

**Documentação interativa:** http://localhost:8000/docs

## 📚 Endpoints da API

### Autenticação

#### POST `/api/login`
Autentica credenciais e gera JWT.

**Body:**
```json
{
  "email": "joao@example.com",
  "password": "senha123"
}
```

**Resposta (200):**
```json
{
  "success": true,
  "message": "Login bem-sucedido",
  "token": "<jwt_token>"
}
```

**Resposta de erro (401):**
```json
{
  "success": false,
  "message": "E-mail ou senha inválidos"
}
```

---

#### POST `/api/register`
Cria nova conta de usuário.

**Body:**
```json
{
  "name": "João Silva",
  "email": "joao@example.com",
  "password": "senha123"
}
```

**Resposta (201):**
```json
{
  "success": true,
  "message": "Cadastro bem-sucedido",
  "token": "<jwt_token>"
}
```

**Resposta de erro (400):**
```json
{
  "success": false,
  "message": "E-mail já em uso"
}
```

---

#### POST `/api/verify`
Verifica se a sessão/token é válido.

**Headers:**
```
Authorization: Bearer <token>
```
Ou usa cookie `token` automaticamente.

**Resposta (200):**
```json
{
  "success": true,
  "decoded": {
    "email": "joao@example.com",
    "name": "João Silva",
    "user_id": 1,
    "exp": 1234567890
  }
}
```

**Resposta de erro (401):**
```json
{
  "success": false,
  "message": "Token inválido ou expirado"
}
```

---

#### POST `/api/logout`
Encerra a sessão e limpa o cookie.

**Resposta (200):**
```json
{
  "success": true,
  "message": "Logout efetuado"
}
```

---

#### GET `/api/me`
Retorna dados do usuário logado.

**Headers:**
```
Authorization: Bearer <token>
```
Ou usa cookie `token` automaticamente.

**Resposta (200):**
```json
{
  "success": true,
  "user": {
    "id": 1,
    "name": "João Silva",
    "email": "joao@example.com"
  }
}
```

**Resposta de erro (401):**
```json
{
  "success": false,
  "message": "Não autenticado"
}
```

---

#### GET `/api/health`
Verifica saúde do servidor.

**Resposta (200):**
```json
{
  "success": true,
  "message": "Backend is running"
}
```

## 👤 Usuários Mock para Teste

O backend já vem com dois usuários cadastrados:

| Email | Senha | Nome |
|-------|-------|------|
| `joao@example.com` | `senha123` | João Silva |
| `maria@example.com` | `senha456` | Maria Santos |

## 🔐 Segurança

### Implementado
- ✅ JWT com expiração (1h por padrão)
- ✅ HttpOnly cookies (protege contra XSS)
- ✅ CORS configurado com credenciais
- ✅ SameSite=Lax para proteção contra CSRF
- ✅ Variáveis de ambiente para secrets

### Recomendações para Produção
- ⚠️ Usar HTTPS (change `secure=True` no cookie)
- ⚠️ Hash de senhas (usar bcrypt)
- ⚠️ Banco de dados real (em vez de mock)
- ⚠️ Rate limiting
- ⚠️ Refresh tokens
- ⚠️ Implementar logout com blacklist de tokens

## 📋 Configuração CORS

O backend está configurado para aceitar requisições do frontend em `http://localhost:5173`.

Altere a variável `FRONTEND_URL` no `.env` se necessário.

### Credenciais no Frontend

Ao fazer requisições que dependem de autenticação, use:

```javascript
fetch('http://localhost:8000/api/verify', {
  method: 'POST',
  credentials: 'include',  // IMPORTANTE: enviar cookies
  headers: {
    'Content-Type': 'application/json'
  }
})
```

## 📝 Detalhes Técnicos

- **Framework**: FastAPI 0.109.0
- **Server**: Uvicorn 0.27.0
- **JWT**: PyJWT 2.8.1
- **Validation**: Pydantic 2.5.3
- **Environment**: python-dotenv 1.0.0

## 🐛 Troubleshooting

### CORS Error
Verifique se `FRONTEND_URL` no `.env` está correto.

### Token expirado
Tokens expiram após `JWT_EXPIRATION` segundos (padrão: 1h).

### Cookie não persiste
Certifique-se que o frontend usa `credentials: 'include'` e que CORS está habilitado para credenciais.

### Erro ao executar
Se receber erro de módulos, reinstale as dependências:
```bash
pip install -r requirements.txt --force-reinstall
```

---

Desenvolvido com ❤️ para Animal Hotels
