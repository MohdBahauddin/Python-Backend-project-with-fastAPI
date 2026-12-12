from fastapi import FastAPI
from pymongo import MongoClient

app = FastAPI()

conn = MongoClient("YOUR_MONGODB_CONNECTION_STRING")