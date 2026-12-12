from fastapi import FastAPI
from pydantic import BaseModel


app = FastAPI(
    title = "ExtractFlow API",
    version = "0.1.0"
)

@app.get("/")
async def root() -> dict[str, str]: 
    return{"message" : "ExtractFlow API"}


@app.get("/health/live")
async def health_live() -> dict[str, str] : 
    return {"status": "ok"}



class DocumentsCreate(BaseModel):
    filename : str 
    pages : int 

@app.post("/documents")
async def create_documents(document: DocumentsCreate) : 
    return {
        "id" : 1 , 
        "filename": document.filename, 
        "pages" : document.pages
    }


if __name__ == "__main__":
    import uvicorn 
    uvicorn.run(app, host= "127.0.0.1", port = 8000)