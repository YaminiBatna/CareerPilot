from pydantic import BaseModel


class ProfileCreate(BaseModel):
    education: str | None = None
    skills: str | None = None
    experience: str | None = None
    target_role: str | None = None