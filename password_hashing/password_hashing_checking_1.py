import hashlib
class password_maker_checker:
    """
    This class checks or makes password
    """
    def __init__(self,password,hash_password=None):
        self.password = password
        self.hash_password = hash_password
    def make_password(self):
        """
        This Function Makes Sha-256 Password Hashing
        """
        return hashlib.sha256(self.password.encode()).hexdigest() 
    def check_password(self):
        """
        This Function Checks Sha-256 Password Hashing
        """
        if self.hash_password == None:
            return False
        else:
            return hashlib.sha256(self.password.encode()).hexdigest() == self.hash_password