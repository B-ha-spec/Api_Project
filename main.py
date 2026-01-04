from fastapi import FastAPI
from http_client import CMCHTTPClient
from config import settings
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse

app = FastAPI()


app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)



cmc_client = CMCHTTPClient(
    base_url="http://pro-api.coinmarketcap.com",
    api_key=settings.CMC_API_KEY,
)

@app.get("/cryptocurrency")
async def cryptocurrency():
    return await cmc_client.get_listings()

@app.get("/cryptocurrency/symbol/{currency_symbol}")
async def cryptocurrency_by_id(currency_symbol: str):
    return await cmc_client.get_currency_symbol(currency_symbol=currency_symbol)


@app.get("/cryptocurrency/id/{currency_id}")
async def cryptocurrency_by_id(currency_id: int):
    return await cmc_client.get_currency_id(currency_id=currency_id)



app.mount("/static", StaticFiles(directory="static"), name="static")



@app.get("/")
async def root():
    return FileResponse("static/index.html")