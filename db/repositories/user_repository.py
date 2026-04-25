from ..mysql_handler import MySQLHandler
from ..entities import UserEntity

class UserRepository(MySQLHandler):
    def __init__(self):
        super().__init__()

    # SELECT
    def find_by_id(self, user_id: str) -> UserEntity:
        result = self.run_sql(
            "SELECT * FROM users WHERE user_id = %s",
            (user_id,),
            fetchone=True
        )
        if result is None: return None
        return UserEntity(**result)
    
    # INSERT
    def insert(self, user: UserEntity):
        self.run_sql(
            "INSERT INTO users (user_id, password) VALUES (%(user_id)s, %(password)s)",
            (user.to_dict())
        )

    # UPDATE
    def update_password(self, user_id: str, new_password: str):
        self.run_sql(
            "UPDATE users SET password = %s WHERE user_id = %s",
            (new_password, user_id)
        )

    # DELETE (Soft Delete)
    def delete_user(self, user_id: str):
        sql = """
            UPDATE users 
            SET deleted_at = NOW(), 
                user_id = CONCAT(user_id, '_disabled_', UNIX_TIMESTAMP()) 
            WHERE user_id = %s
        """
        self.run_sql(sql, (user_id,))