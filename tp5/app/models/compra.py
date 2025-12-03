from sqlalchemy.orm import declarative_base, relationship
from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey, Table
from datetime import datetime
from config.database import Base


class Compra(Base):
    __tablename__ = "compra"

    id = Column(Integer, primary_key=True, autoincrement=True)
    data_hora = Column(DateTime, nullable=False, default=datetime.now)
    id_cliente = Column(Integer, ForeignKey("cliente.id"), nullable=False)
    
    cliente = relationship("Cliente", back_populates="compras")
    itens = relationship("Item", back_populates="compra", cascade="all, delete-orphan")

    def __repr__(self):
        return f"Compra(id={self.id}, cliente_id={self.id_cliente}, data_hora={self.data_hora})"
