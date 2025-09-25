# app/models/connection.py
from sqlalchemy import Column, Integer, String, DateTime, UniqueConstraint, func
from sqlalchemy.orm import declarative_base

Base = declarative_base()

class Connection(Base):
    __tablename__ = "connections"

    id = Column(Integer, primary_key=True, index=True)
    user_email = Column(String, nullable=False, index=True)
    friend_email = Column(String, nullable=False, index=True)
    created_at = Column(DateTime(timezone=True), server_default=func.now())

    # Prevent duplicate pairs (user A + friend B OR B + A)
    __table_args__ = (
        UniqueConstraint(
            "user_email", "friend_email",
            name="uq_user_friend"
        ),
    )
