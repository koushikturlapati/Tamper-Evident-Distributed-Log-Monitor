import json 
import uuid,hashlib,pytest
import datetime,sqlite3
import pathlib, json, logging

with open("market_data.json","r") as file:
    market = json.load(file)


