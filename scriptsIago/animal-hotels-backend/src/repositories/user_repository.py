class UserRepository:
    
    def __init__(self):
        self.users = [
            {
                "id": 1,
                "name": "João Silva",
                "email": "joao@example.com",
                "password": "senha123"
            },
            {
                "id": 2,
                "name": "Maria Santos",
                "email": "maria@example.com",
                "password": "senha456"
            }
        ]
        self.next_id = 3

    def find_by_email(self, email):
        print(f"Passando pelo arquivo src/repositories/user_repository.py, metodo find_by_email, com as variaveis (email={email})")
        for user in self.users:
          if user["email"] == email:
            print(f"O Retorno do metodo find_by_email, no arquivo src/repositories/user_repository.py, sera (user_id={user.get('id')})")
            return user
        print(f"O Retorno do metodo find_by_email, no arquivo src/repositories/user_repository.py, sera (None)")
        return None

    def find_by_id(self, user_id):
        print(f"Passando pelo arquivo src/repositories/user_repository.py, metodo find_by_id, com as variaveis (user_id={user_id})")
        for user in self.users:
          if user["id"] == user_id:
            print(f"O Retorno do metodo find_by_id, no arquivo src/repositories/user_repository.py, sera (user_id={user.get('id')})")
            return user
        print(f"O Retorno do metodo find_by_id, no arquivo src/repositories/user_repository.py, sera (None)")
        return None

    def create_user(self, name, email, password):
        print(f"Passando pelo arquivo src/repositories/user_repository.py, metodo create_user, com as variaveis (name={name}, email={email}, password={'*' * len(password) if password else 'VAZIO'})")
        if self.find_by_email(email):
          print(f"O Retorno do metodo create_user, no arquivo src/repositories/user_repository.py, sera (None)")
          return None

        new_user = {
          "id": self.next_id,
          "name": name,
          "email": email,
          "password": password
        }

        self.users.append(new_user)

        self.next_id += 1

        print(f"O Retorno do metodo create_user, no arquivo src/repositories/user_repository.py, sera (user_id={new_user.get('id')})")
        return new_user

    def get_all_users(self):
        print(f"Passando pelo arquivo src/repositories/user_repository.py, metodo get_all_users, com as variaveis (users_count={len(self.users)})")
        result = [
          {"id": user["id"], "name": user["name"], "email": user["email"]}
          for user in self.users
        ]
        print(f"O Retorno do metodo get_all_users, no arquivo src/repositories/user_repository.py, sera (count={len(result)})")
        return result

    def verify_credentials(self, email, password):
        print(f"Passando pelo arquivo src/repositories/user_repository.py, metodo verify_credentials, com as variaveis (email={email}, password={'*' * len(password) if password else 'VAZIO'})")
        user = self.find_by_email(email)
        if user and user["password"] == password:
          print(f"O Retorno do metodo verify_credentials, no arquivo src/repositories/user_repository.py, sera (user_id={user.get('id')})")
          return user

        print(f"O Retorno do metodo verify_credentials, no arquivo src/repositories/user_repository.py, sera (None)")
        return None

user_repository = UserRepository()
