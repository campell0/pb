from sqlalchemy.orm import declarative_base, relationship
from sqlalchemy import Column, Integer, String
from config.database import Base
from models.associacao_fornecedor_produto import produto_fornecedor


class Fornecedor(Base):
    __tablename__ = "fornecedor"

    id = Column(Integer, primary_key=True, autoincrement=True)
    nome = Column(String, nullable=False)
    
    produtos = relationship("Produto", secondary=produto_fornecedor, back_populates="fornecedores")

    def __repr__(self):
        return f"Fornecedor(id={self.id}, nome='{self.nome}')"
