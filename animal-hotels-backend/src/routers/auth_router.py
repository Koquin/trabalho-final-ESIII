from fastapi import APIRouter, Request, HTTPException, Response
from pydantic import BaseModel
from src.services.auth_service import AuthService
import os

router = APIRouter(prefix="/api", tags=["auth"])

JWT_EXPIRATION = int(os.getenv("JWT_EXPIRATION", 3600))


class LoginRequest(BaseModel):
    email: str
    password: str


class RegisterRequest(BaseModel):
    name: str
    email: str
    password: str


@router.post("/login")
async def login(request: LoginRequest):
    try:
        print(f"Passando pelo arquivo src/routers/auth_router.py, metodo login, com as variaveis (email={request.email}, password={'*' * len(request.password) if request.password else 'VAZIO'})")
        user, token = AuthService.login(request.email, request.password)
        
        if not user or not token:
            print(f"O Retorno do metodo login, no arquivo src/routers/auth_router.py, sera (None, None)")
            raise HTTPException(
                status_code=401,
                detail={
                    "success": False,
                    "message": "E-mail ou senha inválidos"
                }
            )

        response = Response(
            content='{"success": true, "message": "Login bem-sucedido", "token": "' + token + '"}',
            status_code=200,
            media_type="application/json"
        )
        
        print(f"O Retorno do metodo login, no arquivo src/routers/auth_router.py, sera (status=200, user_id={user.get('id')}, token_no_body)")
        print("-"*40)
        return response
    
    except HTTPException:
        raise
    except Exception as e:
        print(f"O Retorno do metodo login, no arquivo src/routers/auth_router.py, sera (Exception: {str(e)})")
        raise HTTPException(
            status_code=500,
            detail={
                "success": False,
                "message": f"Erro ao fazer login: {str(e)}"
            }
        )


@router.post("/register")
async def register(request: RegisterRequest):
    try:
        print(f"Passando pelo arquivo src/routers/auth_router.py, metodo register, com as variaveis (name={request.name}, email={request.email}, password={'*' * len(request.password) if request.password else 'VAZIO'})")
        user = AuthService.register(request.name, request.email, request.password)
        
        if not user:
            print(f"O Retorno do metodo register, no arquivo src/routers/auth_router.py, sera (None)")
            raise HTTPException(
                status_code=400,
                detail={
                    "success": False,
                    "message": "E-mail já em uso"
                }
            )
        
        _, token = AuthService.login(user["email"], request.password)
        
        print(f"Passando pelo arquivo src/routers/auth_router.py, metodo register (auto-login), com as variaveis (user_id={user.get('id') if user else 'None'})")
        
        response = Response(
            content='{"success": true, "message": "Cadastro bem-sucedido", "token": "' + token + '"}',
            status_code=201,
            media_type="application/json"
        )
        
        print(f"O Retorno do metodo register, no arquivo src/routers/auth_router.py, sera (status=201, user_id={user.get('id')}, token_no_body)")
        
        print(f"O Retorno do metodo register, no arquivo src/routers/auth_router.py, sera (response with token)")
        print("-"*40)
        return response
    
    except HTTPException:
        raise
    except Exception as e:
        print(f"O Retorno do metodo register, no arquivo src/routers/auth_router.py, sera (Exception: {str(e)})")
        raise HTTPException(
            status_code=500,
            detail={
                "success": False,
                "message": f"Erro ao registrar: {str(e)}"
            }
        )


@router.post("/verify")
async def verify(request: Request):
    try:
        print(f"Passando pelo arquivo src/routers/auth_router.py, metodo verify, com as variaveis (has_auth_header={bool(request.headers.get('Authorization'))})")
        token = await AuthService.get_token_from_request(request)

        if not token:
            print(f"O Retorno do metodo verify, no arquivo src/routers/auth_router.py, sera (None) - token ausente")
            raise HTTPException(
                status_code=401,
                detail={
                    "success": False,
                    "message": "Token inválido ou expirado"
                }
            )

        decoded = AuthService.verify_token(token)

        if not decoded:
            print(f"O Retorno do metodo verify, no arquivo src/routers/auth_router.py, sera (None) - token invalido")
            raise HTTPException(
                status_code=401,
                detail={
                    "success": False,
                    "message": "Token inválido ou expirado"
                }
            )

        result = {
            "success": True,
            "decoded": {
                "email": decoded.get("email"),
                "name": decoded.get("name"),
                "user_id": decoded.get("user_id"),
                "exp": int(decoded.get("exp"))
            }
        }
        print(f"O Retorno do metodo verify, no arquivo src/routers/auth_router.py, sera (status=200, user_id={decoded.get('user_id')})")
        print("-"*40)
        return result
    
    except HTTPException:
        raise
    except Exception as e:
        print(f"\n❌ [VERIFY] ERRO NÃO TRATADO: {str(e)}")
        print("="*60 + "\n")
        raise HTTPException(
            status_code=500,
            detail={
                "success": False,
                "message": f"Erro ao verificar token: {str(e)}"
            }
        )


@router.post("/logout")
async def logout():
    try:
        print(f"Passando pelo arquivo src/routers/auth_router.py, metodo logout, com as variaveis ()")

        response = Response(
            content='{"success": true, "message": "Logout efetuado"}',
            status_code=200,
            media_type="application/json"
        )
        print(f"O Retorno do metodo logout, no arquivo src/routers/auth_router.py, sera (status=200)")
        print("-"*40)
        return response
    
    except Exception as e:
        print(f"\n❌ [LOGOUT] ERRO NÃO TRATADO: {str(e)}")
        print("="*60 + "\n")
        raise HTTPException(
            status_code=500,
            detail={
                "success": False,
                "message": f"Erro ao fazer logout: {str(e)}"
            }
        )


@router.get("/me")
async def get_current_user(request: Request):
    try:
        print(f"Passando pelo arquivo src/routers/auth_router.py, metodo get_current_user, com as variaveis (has_auth_header={bool(request.headers.get('Authorization'))})")
        token = await AuthService.get_token_from_request(request)

        if not token:
            print(f"O Retorno do metodo get_current_user, no arquivo src/routers/auth_router.py, sera (None) - nao autenticado")
            raise HTTPException(
                status_code=401,
                detail={
                    "success": False,
                    "message": "Não autenticado"
                }
            )
        user = AuthService.get_user_from_token(token)

        if not user:
            print(f"O Retorno do metodo get_current_user, no arquivo src/routers/auth_router.py, sera (None) - token invalido")
            raise HTTPException(
                status_code=401,
                detail={
                    "success": False,
                    "message": "Token inválido ou expirado"
                }
            )
        result = {
            "success": True,
            "user": {
                "id": user["id"],
                "name": user["name"],
                "email": user["email"]
            }
        }
        print(f"O Retorno do metodo get_current_user, no arquivo src/routers/auth_router.py, sera (status=200, user_id={user.get('id')})")
        print("-"*40)
        return result
    
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(
            status_code=500,
            detail={
                "success": False,
                "message": f"Erro ao obter usuário: {str(e)}"
            }
        )
