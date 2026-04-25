import os
import pymysql
from pymysql.cursors import DictCursor
from dotenv import load_dotenv
load_dotenv()

class MySQLHandler:
    def __init__(self):
        self.config = {
            "host": os.getenv("MySQL_HOST"),
            "user": os.getenv("MySQL_USER"),
            "password": os.getenv("MySQL_PASSWORD"),
            "database": os.getenv("MySQL_NAME"),
            "port": int(os.getenv("MySQL_PORT", 3306)),
            "charset": "utf8mb4",
            "cursorclass": DictCursor,
            "autocommit": False
        }

    def _get_connection(self):
        return pymysql.connect(**self.config)

    def run_sql(self, sql, params=None, fetchone=False, fetchmany=None, return_id=False):
        result = None
        conn = self._get_connection()
        try:
            with conn.cursor() as cursor:
                cursor.execute(sql, params or ())
                
                if return_id:
                    result = cursor.lastrowid
                elif fetchone:
                    result = cursor.fetchone()
                elif fetchmany:
                    result = cursor.fetchmany(size=fetchmany)
                else:
                    result = cursor.fetchall()
            
            conn.commit()
        except Exception as e:
            conn.rollback() # 에러 발생 시 롤백
            print(f"Database Error: {e}")
            raise e
        finally:
            conn.close() # 커넥션 반환
            
        return result
