


class User():
    username : str
    passwordHash : str

    def __init__(self , username , passwordHash):
        self.username = username
        self.passwordHash = passwordHash
