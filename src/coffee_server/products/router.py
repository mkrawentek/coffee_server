from fastapi import APIRouter

router = APIRouter(prefix="/product", tags=["products"])


@router.get("/")
def get_products():
    return {"products": [

    ]}
