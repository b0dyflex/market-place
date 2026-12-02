from fastapi import FastAPI
import uvicorn
from web import product, customer, seller

app = FastAPI()

app.include_router(customer.router)
app.include_router(seller.router)
app.include_router(product.router)

@app.get("/")
def read_root():
    return {"Hello": "World"}

if __name__ == "__main__":
    uvicorn.run(app="web.main:app", reload=True)