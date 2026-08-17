from app.extensions import db
from sqlalchemy import DateTime, Enum as SQLEnum
from sqlalchemy.orm import Mapped, mapped_column, relationship
from datetime import datetime, timezone
from enum import Enum
from typing import TYPE_CHECKING



if TYPE_CHECKING:
    from app.models.sale import Sale
    from app.models.stock_movement import StockMovement


class UserRole(str, Enum):
    OWNER = 'owner'
    MANAGER = 'manager'
    STAFF = 'staff'


class User(db.Model):
    __tablename__ = 'users'
    id: Mapped[int] = mapped_column(primary_key=True)
    name: Mapped[str] = mapped_column(nullable=False)
    email: Mapped[str] = mapped_column(nullable=False, unique=True)
    password_hash: Mapped[str] = mapped_column(nullable=False)
    role: Mapped[UserRole] = mapped_column(SQLEnum(UserRole, native_enum=False), nullable=False, default=UserRole.STAFF)
    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), default=lambda: datetime.now(timezone.utc))

    # relationships
    sales: Mapped[list['Sale']] = relationship(back_populates='user')
    stock_movements: Mapped[list['StockMovement']] = relationship(back_populates='user')