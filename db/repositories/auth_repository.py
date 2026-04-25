from ..mysql_handler import MySQLHandler
from ..entities import AuthEntity

class AuthRepository(MySQLHandler):

    def __init__(self):
        super().__init__()

    # SELECT
    def find_by_user_id(self, user_id: str) -> list[AuthEntity]:
        result = self.run_sql(
            "SELECT * FROM auth WHERE user_id = %s ORDER BY login_at DESC LIMIT 10",
            (user_id,),
        )
        if not result: return []
        return [AuthEntity(**row) for row in result]
    
    def find_by_device_id(self, user_id: str, device_id: str) -> AuthEntity:
        result = self.run_sql(
            "SELECT * FROM auth WHERE user_id = %s AND device_id = %s",
            (user_id, device_id),
            fetchone=True,
        )
        if not result: return None
        return AuthEntity(**result)

    # INSERT
    def insert(self, auth: AuthEntity):
        self.run_sql(
            """
            INSERT INTO auth (user_id, device_id, ip_address)
            VALUES (%(user_id)s, %(device_id)s, %(ip_address)s)
            """,
            auth.to_dict()
        )

    # UPDATE
    def update_token(self, auth: AuthEntity):
        self.run_sql(
            """
            UPDATE auth SET refresh_token = %(refresh_token)s, login_at = NOW(), ip_address = %(ip_address)s
            WHERE user_id = %(user_id)s AND device_id = %(device_id)s
            """,
            auth.to_dict()
        )

    # DELETE
    def delete_token(self, user_id: str, device_id: str):
        self.run_sql(
            "UPDATE auth SET refresh_token = NULL WHERE user_id = %s AND device_id = %s",
            (user_id, device_id)
        )

    def delete_auth(self, user_id: str, device_id: str):
        self.run_sql(
            "DELETE FROM auth WHERE user_id = %s AND device_id = %s",
            (user_id, device_id)
        )
