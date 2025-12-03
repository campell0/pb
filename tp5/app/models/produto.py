from sqlalchemy.orm import declarative_base, relationship
from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey, Table
from datetime import datetime
from config.database import Base
from models.associacao_fornecedor_produto import produto_fornecedor

class Produto(Base):
    __tablename__ = "produtos"

    id = Column(Integer, primary_key=True, autoincrement=False)
    nome = Column(String, nullable=False)
    qtd = Column(Integer, nullable=False)
    preco = Column(Float, nullable=False)
    
    itens = relationship("Item", back_populates="produto", cascade="all, delete-orphan")
    fornecedores = relationship("Fornecedor", secondary=produto_fornecedor, back_populates="produtos")

    def __repr__(self):
        return f"Produto(id={self.id}, nome='{self.nome}', qtd={self.qtd}, preco={self.preco})"

    def baixa_estoque(self, quantidade: int) -> None:
        self.qtd -= quantidade

    def to_tuple(self):
        return (self.id, self.nome, self.qtd, self.preco)
