from sqlalchemy.orm import Session
from app.models.token import RefreshSession
from datetime import datetime

class TokenRepository:
    def __init__(self, db: Session):
        self.db = db

    def create_session(self, user_id: int, refresh_token: str, expires_at: datetime) -> RefreshSession:
        db_session = RefreshSession(
            user_id=user_id,
            refresh_token=refresh_token,
            expires_at=expires_at
        )
        self.db.add(db_session)
        self.db.commit()
        self.db.refresh(db_session)
        return db_session

    def get_session(self, refresh_token: str) -> RefreshSession | None:
        return self.db.query(RefreshSession).filter(RefreshSession.refresh_token == refresh_token).first()

    def delete_session(self, refresh_token: str):
        self.db.query(RefreshSession).filter(RefreshSession.refresh_token == refresh_token).delete()
        self.db.commit()
