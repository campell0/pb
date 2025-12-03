from sqlalchemy.orm import declarative_base, relationship
from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey, Table
from datetime import datetime
from config.database import Base


class Item(Base):
    __tablename__ = "item"

    id = Column(Integer, primary_key=True, autoincrement=True)
    quantidade = Column(Integer, nullable=False)
    preco = Column(Float, nullable=False)  
    id_compra = Column(Integer, ForeignKey("compra.id"), nullable=False)
    id_produto = Column(Integer, ForeignKey("produtos.id"), nullable=False)
    
    compra = relationship("Compra", back_populates="itens")
    produto = relationship("Produto", back_populates="itens")

    def __repr__(self):
        return f"Item(id={self.id}, produto_id={self.id_produto}, qtd={self.quantidade}, preco={self.preco})"
    
    @property
    def total(self) -> float:
        """Calcula o total do item (quantidade * preço unitário)"""
        return self.quantidade * self.preco
