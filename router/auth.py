import errors.base as base
from db.services import AuthService
from flask import Blueprint, request, make_response, jsonify
from flask_jwt_extended import (
    get_jwt,
    jwt_required, 
    get_jwt_identity, 
    unset_jwt_cookies,
    set_access_cookies,
    set_refresh_cookies
)


AuthRouter = Blueprint('auth', __name__)
auth_service = AuthService()

@AuthRouter.route('/me', methods=['GET'])
@jwt_required()
def webRefresh():
    identity = get_jwt_identity()

    return jsonify({
        "user_id": identity.get("user_id"),
        "device_id": identity.get("device_id")
    }), 200


@AuthRouter.route('/login', methods=['POST'])
def login():
    data = request.get_json(silent=True)
    if data is None: raise base.AuthError("empty data.")

    # id, pw 가져오기
    input_id = data.get('user_id')
    input_password = data.get('password')
    device_id = data.get('device_id')
    if not all([input_id, input_password]):
        raise base.AuthError("ID or password cannot be empty.")

    x_forwarded_for = request.headers.get('X-Forwarded-For')
    if x_forwarded_for: ip_address = x_forwarded_for.split(',')[0].strip()
    else: ip_address = request.remote_addr

    # login and create token
    [access_token, refresh_token] = auth_service.login(
        user_id=input_id, 
        password=input_password, 
        device_id=device_id,
        ip_address=ip_address
    )

    # token return
    response_data = jsonify({
        "user_id": input_id,
        "access_token": access_token,
        "refresh_token": refresh_token
    })
    response = make_response(response_data, 200)
    set_access_cookies(response, access_token)
    set_refresh_cookies(response, refresh_token)
    return response


@AuthRouter.route('/refresh', methods=['POST'])
@jwt_required(refresh=True)
def refresh():
    identity = get_jwt_identity()

    # get token
    input_refresh_token = request.cookies.get("refresh_token") or \
        request.headers.get("Authorization", "").replace("Bearer ", "")

    # create token
    tokens = auth_service.refresh_token(
        identity
        old_token=input_refresh_token
    )

    # WEB
    if request.cookies.get("refresh_token"):
        response_data = jsonify({"message": "Successfully refreshed."})
        response = make_response(response_data, 200)
        set_access_cookies(response, tokens['access_token'])
        if 'refresh_token' in tokens:
            set_refresh_cookies(response, tokens['refresh_token'])
        return response

    # APP
    return jsonify(tokens), 200


@AuthRouter.route('/logout', methods=['POST'])
@jwt_required(optional=True)
def logout():
    identity = get_jwt_identity()

    try:
        if identity is None: raise TypeError
        data = request.get_json()
        auth_service.logout(user_id=identity, device_id=data['device_id'])
    finally:
        response = jsonify({
            "message": "Successfully logged out."
        })
        unset_jwt_cookies(response)

    return response, 200
