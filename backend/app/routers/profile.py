from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database.dependencies import get_db
from app.models.user import User
from app.models.profile import Profile
from app.schemas.profile import ProfileCreate
from app.security.authentication import get_current_user_id

router = APIRouter()


@router.get("/profile")
def get_profile(
    user_id: int = Depends(get_current_user_id),
    db: Session = Depends(get_db)
):
    user = db.query(User).filter(User.id == user_id).first()

    if not user:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    profile = db.query(Profile).filter(
        Profile.user_id == user_id
    ).first()

    if not profile:
        raise HTTPException(
            status_code=404,
            detail="Profile not found"
        )

    return {
        "id": user.id,
        "name": user.name,
        "email": user.email,
        "education": profile.education,
        "skills": profile.skills,
        "experience": profile.experience,
        "target_role": profile.target_role
    }

@router.post("/profile")
def create_profile(
    profile_data: ProfileCreate,
    user_id: int = Depends(get_current_user_id),
    db: Session = Depends(get_db)
):
    existing_profile = db.query(Profile).filter(
        Profile.user_id == user_id
    ).first()

    if existing_profile:
        raise HTTPException(
            status_code=400,
            detail="Profile already exists"
        )

    new_profile = Profile(
        user_id=user_id,
        education=profile_data.education,
        skills=profile_data.skills,
        experience=profile_data.experience,
        target_role=profile_data.target_role
    )

    db.add(new_profile)
    db.commit()
    db.refresh(new_profile)

    return {
        "message": "Profile created successfully!",
        "profile_id": new_profile.id,
        "user_id": new_profile.user_id
    }

@router.put("/profile")
def update_profile(
    profile_data: ProfileCreate,
    user_id: int = Depends(get_current_user_id),
    db: Session = Depends(get_db)
):
    profile = db.query(Profile).filter(
        Profile.user_id == user_id
    ).first()

    if not profile:
        raise HTTPException(
            status_code=404,
            detail="Profile not found"
        )

    profile.education = profile_data.education
    profile.skills = profile_data.skills
    profile.experience = profile_data.experience
    profile.target_role = profile_data.target_role

    db.commit()
    db.refresh(profile)

    return {
        "message": "Profile updated successfully!",
        "profile_id": profile.id,
        "user_id": profile.user_id
    }