class UserSchema:
    def __init__(
        self,
        Email_Address,
        password,
        Name=None,
        Phone_No=None,
        role="employee",
    ):
        self.Name = Name
        self.Email_Address = Email_Address
        self.Phone_No = Phone_No
        self.role = role
        self.password = password
