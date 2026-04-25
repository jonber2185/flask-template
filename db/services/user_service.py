from ..repositories import UserRepository
from ..entities import UserEntity
from ..utils import UserValidator
from ..utils.security import hash_password, check_password
import errors.base as AppError

class UserService:
    def __init__(self):
        self.user_repo = UserRepository()

    def register_user(self, user_id, user_password) -> bool:
        # validate check
        UserValidator.validate_id(user_id)
        UserValidator.validate_password(user_password)
        
        # duplicate check
        if self.user_repo.find_by_id(user_id):
            raise AppError.UserUniqueError()

        # password hashing
        hashed_password = hash_password(user_password)

        # insert DB
        new_user = UserEntity(
            user_id=user_id,
            password=hashed_password
        )
        self.user_repo.insert(new_user)
        return True

    def verify_password(self, user_id, input_password) -> bool:
        user = self.user_repo.find_by_id(user_id)

        # check password
        if not user or not check_password(input_password, user.password):
            raise AppError.LoginDisagreementError()

        return True

    def update_password(self, user_id, old_password, new_password):
        # check password
        if not self.verify_password(user_id, old_password):
            raise AppError.LoginDisagreementError()

        # update DB
        hashed_new_password = hash_password(new_password)
        self.user_repo.update_password(user_id, hashed_new_password)

    def delete_user(self, user_id, password):
        if not self.verify_password(user_id, password):
            raise AppError.LoginDisagreementError()

        self.user_repo.delete_user(user_id)