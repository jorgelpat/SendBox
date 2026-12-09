from datetime import datetime

from sqlalchemy import (
    BigInteger,
    Identity,
    ForeignKey,
    DateTime,
    String,
    CheckConstraint,
    UniqueConstraint,
    Index,
    func,
    text,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database import Base


class RefreshToken(Base):
    __tablename__ = "refresh_tokens"

    __table_args__ = (
        UniqueConstraint(
            "token_hash",
            name="uq_refresh_tokens_hash",
        ),
        CheckConstraint(
            "token_hash ~ '^[0-9a-f]{64}$'",
            name="chk_refresh_tokens_hash",
        ),
        CheckConstraint(
            "used_at IS NULL OR used_at >= created_at",
            name="chk_refresh_tokens_used_at",
        ),
        Index(
            "idx_refresh_tokens_session_id",
            "session_id",
        ),
        Index(
            "uq_refresh_tokens_unused_session",
            "session_id",
            unique=True,
            postgresql_where=text("used_at IS NULL"),
        ),
    )

    id: Mapped[int] = mapped_column(
        BigInteger,
        Identity(always=True),
        primary_key=True,
    )

    session_id: Mapped[int] = mapped_column(
        BigInteger,
        ForeignKey(
            "auth_sessions.id",
            name="fk_refresh_tokens_session",
        ),
        nullable=False,
    )

    token_hash: Mapped[str] = mapped_column(
        String(64),
        nullable=False,
    )

    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True),
        server_default=func.now(),
        nullable=False,
    )

    used_at: Mapped[datetime | None] = mapped_column(
        DateTime(timezone=True),
        nullable=True,
    )

    session: Mapped["AuthSession"] = relationship(
        back_populates="refresh_tokens",
    )


    