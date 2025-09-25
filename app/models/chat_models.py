from sqlalchemy import Column, Integer, String, DateTime, Enum, func
from sqlalchemy.orm import declarative_base
import enum

Base = declarative_base()

class MessageStatus(str, enum.Enum):
    NOT_DELIVERED = "not_delivered"
    DELIVERED = "delivered"
    READ = "read"

class Message(Base):
    __tablename__ = "messages"

    id = Column(Integer, primary_key=True, index=True)
    sender_email = Column(String, nullable=False, index=True)
    receiver_email = Column(String, nullable=False, index=True)
    content = Column(String, nullable=False)
    status = Column(Enum(MessageStatus), default=MessageStatus.NOT_DELIVERED)
    timestamp = Column(DateTime(timezone=True), server_default=func.now())
