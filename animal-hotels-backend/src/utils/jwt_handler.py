import os
from datetime import datetime, timedelta
from dotenv import load_dotenv

load_dotenv()

_JWT_BACKEND = None
_jwt_lib = None
try:
  import jwt as _pyjwt
  if hasattr(_pyjwt, "encode") and hasattr(_pyjwt, "decode"):
    _JWT_BACKEND = "pyjwt"
    _jwt_lib = _pyjwt
  else:
    raise ImportError("module 'jwt' does not expose encode/decode")
except Exception:
  try:
    from jose import jwt as _jose_jwt
    _JWT_BACKEND = "jose"
    _jwt_lib = _jose_jwt
  except Exception:
    _JWT_BACKEND = None

JWT_SECRET = os.getenv("JWT_SECRET", "your-secret-key-change-in-production")
JWT_EXPIRATION = int(os.getenv("JWT_EXPIRATION", 3600))


class JWTHandler:
    @staticmethod
    def generate_token(user_id, email, name):
        print(f"Passando pelo arquivo src/utils/jwt_handler.py, metodo generate_token, com as variaveis (user_id={user_id}, email={email}, name={name})")
        now = datetime.utcnow()
        exp_dt = now + timedelta(seconds=JWT_EXPIRATION) 
        iat_dt = now
        payload = {
          "user_id": user_id,
          "email": email,
          "name": name,
          "exp": exp_dt,
          "iat": iat_dt
        }

        if _JWT_BACKEND is None:
          raise RuntimeError("No JWT backend available. Install PyJWT (`pip install PyJWT`) or python-jose (`pip install python-jose[cryptography]`).")

        if _JWT_BACKEND == "pyjwt":
          print(f"Usando PyJWT como backend para JWT.")
          token = _jwt_lib.encode(payload, JWT_SECRET, algorithm="HS256")
        else:
          print(f"Usando python-jose como backend para JWT.")
          token = _jwt_lib.encode(payload, JWT_SECRET, algorithm="HS256")

        print(f"O Retorno do metodo generate_token, no arquivo src/utils/jwt_handler.py, sera (token=<JWT>)")
        return token

    @staticmethod
    def verify_token(token, leeway: int = 60):
        print(f"Passando pelo arquivo src/utils/jwt_handler.py, metodo verify_token, com as variaveis (token={'<JWT>' if token else 'NENHUM'}, leeway={leeway})")

        if _JWT_BACKEND is None:
          raise RuntimeError("No JWT backend available. Install PyJWT (`pip install PyJWT`) or python-jose (`pip install python-jose[cryptography]`).")

        try:
          options = {
            "leeway": leeway,
            "verify_nbf": False,
            "verify_exp": False,
            "verify_iat": False,
            "verify_signature": True,
          }
          
          if _JWT_BACKEND == "pyjwt":
            print(f"Usando PyJWT como backend para JWT.")
            print(f"Para o decode, serão usados os parametros ({token}, {JWT_SECRET}, algorithms=['HS256'], options={options})")
            payload = _jwt_lib.decode(
                token, 
                JWT_SECRET, 
                algorithms=["HS256"],
                options=options
            )
            print("Decodificação realizada com PyJWT.")
          else:
            print(f"Usando python-jose como backend para JWT.")
            payload = _jwt_lib.decode(
                token, 
                JWT_SECRET, 
                algorithms=["HS256"],
                options=options
            )
            print("Decodificação realizada com python-jose.")
            
          print(f"O Retorno do metodo verify_token, no arquivo src/utils/jwt_handler.py, sera {payload}")
          return payload

        except Exception as e:
          err_name = type(e).__name__
          print(f"O Retorno do metodo verify_token, no arquivo src/utils/jwt_handler.py, sera (None) - {err_name}")
          return None

    @staticmethod
    def extract_token_from_header(auth_header):
        """
        ========================================
        📍 LOCALIZAÇÃO: src/utils/jwt_handler.py::extract_token_from_header()
        ========================================
        Extrai token de Authorization header
        
        ... (omiti detalhes por brevidade) ...
        
        RETORNO:
        - token_string (parts[1]) ou None
        ========================================
        """
        print(f"Passando pelo arquivo src/utils/jwt_handler.py, metodo extract_token_from_header, com as variaveis (auth_header_present={bool(auth_header)})")
        if not auth_header:
          print(f"O Retorno do metodo extract_token_from_header, no arquivo src/utils/jwt_handler.py, sera (None)")
          return None

        parts = auth_header.split()

        if len(parts) != 2 or parts[0].lower() != "bearer":
          print(f"O Retorno do metodo extract_token_from_header, no arquivo src/utils/jwt_handler.py, sera (None) - formato invalido")
          return None

        print(f"O Retorno do metodo extract_token_from_header, no arquivo src/utils/jwt_handler.py, sera (token={parts[1]})")
        return parts[1]