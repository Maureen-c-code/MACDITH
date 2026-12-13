from pydantic import BaseModel, EmailStr, Field


class AppointmentCreate(BaseModel):
    requester_name: str = Field(min_length=2, max_length=160)
    contact_email: EmailStr
    preferred_date: str = Field(min_length=4, max_length=40)
    reason: str = Field(min_length=5, max_length=2000)


class AppointmentRead(BaseModel):
    id: int
    requester_name: str
    contact_email: str
    preferred_date: str
    reason: str
    status: str

    model_config = {"from_attributes": True}


class CourseRead(BaseModel):
    id: int
    title: str
    description: str
    category: str

    model_config = {"from_attributes": True}
