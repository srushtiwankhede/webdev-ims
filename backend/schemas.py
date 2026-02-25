from pydantic import BaseModel, EmailStr


# ===================== USER =====================

class UserCreate(BaseModel):
    username: str
    email_id: EmailStr
    first_name: str
    last_name: str
    password: str
    role: str = "staff"  # staff or admin


class UserResponse(BaseModel):
    id: int
    username: str
    email_id: str
    first_name: str
    last_name: str
    role: str
    verified: bool

    class Config:
        from_attributes = True


class Token(BaseModel):
    access_token: str
    token_type: str
    role: str
    user_id: int


# ===================== CATEGORY =====================

class CategoryCreate(BaseModel):
    name: str


class CategoryResponse(BaseModel):
    id: int
    name: str

    class Config:
        from_attributes = True


# ===================== PRODUCT =====================

class ProductResponse(BaseModel):
    id: str  # PK for product
    name: str
    category: str
    description: str
    img: str
    quantity: int
    price: float
    restock: int
    status: str
    addedby: int  # foreign key to users table

    class Config:
        from_attributes = True


class ProductCreate(BaseModel):
    # Create schema doesn't have PK (auto-generated)
    name: str
    category: str
    description: str
    img: str
    quantity: int
    price: float
    restock: int
    status: str
    addedby: int


class ProductUpdate(BaseModel):
    # All optional for partial update
    name: str | None = None
    category: str | None = None
    description: str | None = None
    img: str | None = None
    quantity: int | None = None
    price: float | None = None
    restock: int | None = None
    status: str | None = None


class PaginatedProductResponse(BaseModel):
    items: list[ProductResponse]
    total: int
    page: int
    page_size: int
    total_pages: int


# ===================== SALE =====================

class SaleCreate(BaseModel):
    product_id: str
    quantity_sold: int
    sold_by: int


class SaleResponse(BaseModel):
    id: int
    product_id: str
    quantity_sold: int
    sold_by: int
    sale_date: str

    class Config:
        from_attributes = True