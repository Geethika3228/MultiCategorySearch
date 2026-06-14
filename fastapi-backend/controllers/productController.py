from fastapi import APIRouter
import httpx

router = APIRouter(prefix="/productservice")

SPRING_URL = "http://localhost:8081/"  @router.post("/signin")
async def signin(data: dict):

    async with httpx.AsyncClient() as client:
        response = await client.post(
            SPRING_URL + "user/signin",
            json=data
        )

    return response.json()      @router.get("/products")
async def getProducts():

    async with httpx.AsyncClient() as client:
        response = await client.get(
            SPRING_URL + "admin/products"
        )

    return response.json()     @router.get("/users")
async def getUsers():

    async with httpx.AsyncClient() as client:
        response = await client.get(
            SPRING_URL + "admin/users"
        )

    return response.json()     @router.post("/products")
async def addProduct(data: dict):

    async with httpx.AsyncClient() as client:
        response = await client.post(
            SPRING_URL + "admin/products",
            json=data
        )

    return response.json()     @router.put("/products/{id}")
async def updateProduct(id: int, data: dict):

    async with httpx.AsyncClient() as client:
        response = await client.put(
            SPRING_URL + f"admin/products/{id}",
            json=data
        )

    return response.json()     @router.delete("/products/{id}")
async def deleteProduct(id: int):

    async with httpx.AsyncClient() as client:
        response = await client.delete(
            SPRING_URL + f"admin/products/{id}"
        )

    return response.json()