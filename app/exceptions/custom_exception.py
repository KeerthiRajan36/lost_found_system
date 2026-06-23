class ItemNotFoundException(Exception):

    def __init__(self, message="Item not found"):

        self.message = message



class UserNotFoundException(Exception):

    def __init__(self, message="User not found"):

        self.message = message



class ClaimAlreadyApprovedException(Exception):

    def __init__(
        self,
        message="Claim already approved"
    ):

        self.message = message



class UnauthorizedException(Exception):

    def __init__(
        self,
        message="Unauthorized access"
    ):

        self.message = message