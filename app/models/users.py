import datetime
class usersModel: 
    def __init__(self, name: str, email: str, password_hash: str, rol: str, active: bool, created_in: datetime):
        self.name: str = name
        self.email: str = email
        self.password_hash: str = password_hash
        self.rol: str = rol
        self.active: bool = active
        self.created_in: datetime = created_in