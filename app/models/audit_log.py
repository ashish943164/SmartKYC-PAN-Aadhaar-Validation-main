
"""
System Audit Log Model.
Tracks system events, logins, user alterations, and security operations.
"""

from datetime import datetime, timezone

from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Text
from sqlalchemy.orm import relationship

from app.database import Base


def get_current_utc_time():
    """Return the current UTC time as a naive datetime."""
    return datetime.now(timezone.utc).replace(tzinfo=None)


class AuditLog(Base):
    __tablename__ = "audit_logs"

    log_id = Column(
        Integer,
        primary_key=True,
        index=True,
        autoincrement=True
    )

    user_id = Column(
        Integer,
        ForeignKey("users.user_id", ondelete="SET NULL"),
        nullable=True
    )

    action = Column(String(50), nullable=False)
    module = Column(String(50), nullable=False)
    description = Column(Text, nullable=True)

    created_at = Column(
        DateTime,
        nullable=False,
        default=get_current_utc_time
    )

    user = relationship(
        "User",
        back_populates="audit_logs"
    )



# """
# System Audit Log Model.
# Tracks system events, logins, user alterations, and security operations.
# """
# from datetime import datetime
# from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Text
# from sqlalchemy.orm import relationship
# from app.database import Base


# class AuditLog(Base):
#     __tablename__ = "audit_logs"

#     log_id = Column(Integer, primary_key=True, index=True, autoincrement=True)
#     user_id = Column(Integer, ForeignKey("users.user_id", ondelete="SET NULL"), nullable=True)
#     action = Column(String(50), nullable=False)
#     module = Column(String(50), nullable=False)
#     description = Column(Text, nullable=True)
#     created_at = Column(DateTime, default=datetime.utcnow, nullable=False)

#     user = relationship("User", back_populates="audit_logs")

