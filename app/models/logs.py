import datetime
class logsModel: 
    def __init__(self, id_user: int, action: str, table: str, date: datetime):
        self.id_user: int = id_user
        self.action: str = action
        self.table: str = table
        self.date: datetime = date