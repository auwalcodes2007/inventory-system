from sqlalchemy import DateTime, ForeignKey, Numeric, CheckConstraint
from sqlalchemy.orm import mapped_column, Mapped, relationship
from datetime import datetime, timezone
from app.extensions import db
from decimal import Decimal
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from app.models.user import User
    from app.models.sale_item import SaleItem


class Sale(db.Model):
    __tablename__ = "sales"

    id: Mapped[int] = mapped_column(primary_key=True)
    user_id: Mapped[int] = mapped_column(ForeignKey("users.id"), nullable=False)
    total: Mapped[Decimal] = mapped_column(
        Numeric(precision=10, scale=2), nullable=False
    )
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=lambda: datetime.now(timezone.utc)
    )

    # relationships
    user: Mapped["User"] = relationship(back_populates="sales")
    sale_items: Mapped[list["SaleItem"]] = relationship(back_populates="sale")

    __table_args__ = (CheckConstraint("total >= 0", name="check_total_non_negative"),)
