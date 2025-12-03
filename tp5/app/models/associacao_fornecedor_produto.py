from sqlalchemy.orm import declarative_base, relationship
from sqlalchemy import Column, Integer, ForeignKey, Table
from config.database import Base

produto_fornecedor = Table(
    'produto_fornecedor',
    Base.metadata,
    Column('id_produto', Integer, ForeignKey('produtos.id'), primary_key=True),
    Column('id_fornecedor', Integer, ForeignKey('fornecedor.id'), primary_key=True)
)
