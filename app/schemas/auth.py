from pydantic import BaseModel, ConfigDict, Field

class UserRegister(BaseModel):
    email: str = Field(..., description="User's email address")
    password: str = Field(...,
                          min_length=8,
                          max_length=128,
                          description="User's password",
                          )


class UserLogin(BaseModel):
    email: str = Field(..., description="User's email address")
    password: str = Field(...,
                          min_length=8,
                          max_length=128,
                          description="User's password",
                          )

class UserResponse(BaseModel):
    id: int
    email: str

    model_config = ConfigDict(from_attributes=True)

class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"