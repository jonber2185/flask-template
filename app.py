import os
from flask import Flask
from datetime import timedelta
from flask_jwt_extended import JWTManager
from router.auth import AuthRouter
from router.user import UserRouter
from errors.errors import register_error_handlers
from dotenv import load_dotenv
load_dotenv()

app = Flask(__name__)

register_error_handlers(app)

app.config['JWT_SECRET_KEY'] = os.getenv("JWT_SECRET_KEY")
app.config['JWT_ACCESS_TOKEN_EXPIRES'] = timedelta(minutes=10)
app.config['JWT_REFRESH_TOKEN_EXPIRES'] = timedelta(days=7)
app.config["JWT_TOKEN_LOCATION"] = ["cookies"]
app.config["JWT_ACCESS_COOKIE_PATH"] = "/"
app.config["JWT_REFRESH_COOKIE_PATH"] = "/"
app.config["JWT_ACCESS_COOKIE_NAME"] = "access_token"
app.config["JWT_REFRESH_COOKIE_NAME"] = "refresh_token"
# app.config['JWT_COOKIE_DOMAIN'] = None
# app.config["JWT_COOKIE_HTTPONLY"] = True
# app.config["JWT_COOKIE_SECURE"] = True
# app.config['JWT_COOKIE_SAMESITE'] = 'None'
# app.config['JWT_COOKIE_CSRF_PROTECT'] = True
# app.config["JWT_CSRF_IN_COOKIES"] = True
# app.config["JWT_CSRF_COOKIE_HTTPONLY"] = False
# app.config['JWT_CSRF_CHECK_FORM'] = False
# app.config['JWT_ACCESS_CSRF_HEADER_NAME'] = "X-CSRF-TOKEN"
app.json.ensure_ascii = False
app.json.sort_keys = False

jwt = JWTManager(app)


@app.route('/', methods=['GET'])
def welcome():
    return "welcome to api", 200

app.register_blueprint(AuthRouter, url_prefix='/auth')
app.register_blueprint(UserRouter, url_prefix='/user')

if __name__ == '__main__':
    app.run()
