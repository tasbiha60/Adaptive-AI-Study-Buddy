from pydantic import BaseModel, EmailStr, Field

class UserCreate(BaseModel):
    name: str = Field(min_length=2, max_length=100)
    email: EmailStr
    password: str = Field(min_length=8, max_length=128)

class UserLogin(BaseModel):
    email: EmailStr
    password: str

class QuizResultCreate(BaseModel):
    correct_answers: int = Field(ge=0)
    total_questions: int = Field(gt=0)
    difficulty: str = Field(pattern="^(easy|medium|hard)$")

class QuizResultResponse(BaseModel):
    id: int
    correct_answers: int
    total_questions: int
    percentage: float
    difficulty: str
    created_at: str

