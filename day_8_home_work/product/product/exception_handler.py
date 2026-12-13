from fastapi import FastAPI,status,Request
from fastapi.responses import JSONResponse
from exceptions import InvalidProductDataException,ProductNotFoundException,ProductAlreadyExistsException

def product_not_found_handler(request:Request,exc:ProductNotFoundException):
    return JSONResponse(status_code=404,content="Product Not Found")

def product_already_exist_handler(request:Request,exc:ProductAlreadyExistsException):
    return JSONResponse(status_code=409,content="Product Already Exist ")

def invalid_product_data_handler(request:Request,exc:InvalidProductDataException):
    return JSONResponse(status_code=404,content="Invalid Product Data")

def global_exception_handler(request:Request,exc:Exception):
    return JSONResponse(status_code=500,content="something went wrong")  