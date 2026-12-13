from fastapi import APIRouter, Depends, status, HTTPException
from sqlalchemy.orm import Session
from schemas import ProductSchemas,ProductResponse
from database import get_db
from model import Product

router = APIRouter(
    prefix="/product"
)


@router.get(
    "/",
    response_model=list[ProductResponse],
    status_code=status.HTTP_200_OK
)
def get_products(db: Session = Depends(get_db)):
    products = db.query(Product).all()
    return products

@router.post("/", response_model=ProductResponse, status_code=status.HTTP_201_CREATED)
def create_product(product: ProductSchemas, db: Session = Depends(get_db)):
    new_product = Product(id=product.id, name=product.name, price=product.price)
    db.add(new_product)
    db.commit()
    return new_product

@router.get("/{id}", response_model=ProductResponse, status_code=status.HTTP_200_OK)
def get_product(id: int, db: Session = Depends(get_db)):
    product = db.query(Product).filter(Product.id == id).first()
    if not product:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,)
    return product

@router.put("/{id}", response_model=ProductResponse, status_code=status.HTTP_200_OK)
def update_product(id:int,product: ProductSchemas, db: Session = Depends(get_db)):
    ex_pr = db.query(Product).filter(Product.id == id).first()
    if not ex_pr:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,)
    ex_pr.id=id
    ex_pr.name = product.name
    ex_pr.price = product.price
    db.commit()
    db.refresh(ex_pr)

    return ex_pr

@router.delete("/{id}", status_code=status.HTTP_202_ACCEPTED)
def delete_product(id: int, db: Session = Depends(get_db)):
    product = db.query(Product).filter(Product.id == id).first()
    if not product:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,)
    db.delete(product)
    db.commit()
    return {"message":"deleted"}
