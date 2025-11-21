from fastapi import APIRouter

router = APIRouter(prefix="/order", tags=["orders"])


@router.get("/")
def get_orders():
    return {"orders": [

    ]}