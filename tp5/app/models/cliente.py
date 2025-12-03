from sqlalchemy.orm import declarative_base, relationship
from sqlalchemy import Column, Integer, String
from config.database import Base


class Cliente(Base):
    __tablename__ = "cliente"

    id = Column(Integer, primary_key=True, autoincrement=True)
    nome = Column(String, nullable=False)
    
    compras = relationship("Compra", back_populates="cliente", cascade="all, delete-orphan")

    def __repr__(self):
        return f"Cliente(id={self.id}, nome='{self.nome}')"
