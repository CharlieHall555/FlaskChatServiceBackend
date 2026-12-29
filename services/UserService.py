from repo import UserRepo
from model.User import User
import bcrypt
from typing import Tuple, Optional

userRepo = UserRepo()

def createUser(username : str , password : str) -> Tuple[str , Optional[User]]:

    B_password = password.encode("utf-8")
    salt = bcrypt.gensalt()
    B_password_hash = bcrypt.hashpw(B_password , salt)
    password_hash = B_password_hash.decode("utf-8")

    newUser = User(username , password_hash)

    try:
        if userRepo.isUsernameFree(username=username) == False:
            return("username taken" , None)

        userRepo.save(newUser)

        return ("success" , newUser)
    except:
        return("failed to commit user to database" , None)
    
