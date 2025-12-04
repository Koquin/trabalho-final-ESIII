from src.repositories.user_repository import user_repository
from src.utils.jwt_handler import JWTHandler
import os

JWT_EXPIRATION = int(os.getenv("JWT_EXPIRATION", 3600))


class AuthService:
    @staticmethod
    def login(email, password):
        print(f"Passando pelo arquivo src/services/auth_service.py, metodo login, com as variaveis (email={email}, password={'*' * len(password) if password else 'VAZIO'})")
        user = user_repository.verify_credentials(email, password)
        if not user:
            print("O Retorno do metodo login, no arquivo src/services/auth_service.py, sera (None, None)")
            return None, None
        token = JWTHandler.generate_token(user["id"], user["email"], user["name"])
        print(f"O Retorno do metodo login, no arquivo src/services/auth_service.py, sera (user_id={user.get('id')}, token=<JWT>)")
        return user, token

    @staticmethod
    def register(name, email, password):
        print(f"Passando pelo arquivo src/services/auth_service.py, metodo register, com as variaveis (name={name}, email={email}, password={'*' * len(password) if password else 'VAZIO'})")
        existing_user = user_repository.find_by_email(email)
        if existing_user:
            print("O Retorno do metodo register, no arquivo src/services/auth_service.py, sera (None)")
            return None
        new_user = user_repository.create_user(name, email, password)
        print(f"O Retorno do metodo register, no arquivo src/services/auth_service.py, sera (user_id={new_user.get('id') if new_user else 'None'})")
        return new_user

    @staticmethod
    def verify_token(token):
        print(f"Passando pelo arquivo src/services/auth_service.py, metodo verify_token, com as variaveis (token={'<{token}>' if token else 'NENHUM'})")
        decoded = JWTHandler.verify_token(token)
        print(f"O Retorno do metodo verify_token, no arquivo src/services/auth_service.py, sera ({'payload' if decoded else 'None'})")
        return decoded

    @staticmethod
    def get_user_from_token(token):
        print(f"Passando pelo arquivo src/services/auth_service.py, metodo get_user_from_token, com as variaveis (token={'<JWT>' if token else 'NENHUM'})")
        decoded = JWTHandler.verify_token(token)
        if not decoded:
            print("O Retorno do metodo get_user_from_token, no arquivo src/services/auth_service.py, sera (None)")
            return None
        user = user_repository.find_by_id(decoded.get("user_id"))
        print(f"O Retorno do metodo get_user_from_token, no arquivo src/services/auth_service.py, sera (user_id={user.get('id') if user else 'None'})")
        return user

    @staticmethod
    async def get_token_from_request(request):
        has_auth = bool(request.headers.get("Authorization"))
        print(f"Passando pelo arquivo src/services/auth_service.py, metodo get_token_from_request, com as variaveis (has_auth_header={has_auth})")

        auth_header = request.headers.get("Authorization")
        if auth_header:
            token = JWTHandler.extract_token_from_header(auth_header)
            if token:
                print(f"O Retorno do metodo get_token_from_request, no arquivo src/services/auth_service.py, sera (token=<{token}> from header)")
                return token

        try:
            body = await request.json()
            if isinstance(body, dict):
                token = body.get("token")
                if token:
                    print(f"O Retorno do metodo get_token_from_request, no arquivo src/services/auth_service.py, sera (token=<{token}> from body)")
                    return token
        except Exception:
            pass

        print(f"O Retorno do metodo get_token_from_request, no arquivo src/services/auth_service.py, sera (None)")
        return None
