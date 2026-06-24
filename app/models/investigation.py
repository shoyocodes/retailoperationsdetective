from sqlalchemy import Column, String, Text
from app.database.base import Base


class Investigation(Base):
    __tablename__ = "investigations"

    investigation_id = Column(
        String,
        primary_key=True,
        index=True
    )

    anomaly_description = Column(
        Text,
        nullable=False
    )

    store_id = Column(String)

    sku = Column(String)

    priority = Column(
        String,
        default="medium"
    )

    status = Column(
        String,
        default="pending"
    )