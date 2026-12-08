from uuid import uuid4

def get(base_url: str, endpoint_str: str, args: dict) -> dict:
    return {
            "id": f"{args["payment_id"]}",
            "status": "COMPLETED",
            "amount": {
                "currency_code": "USD",
                "value": "15.00",
            },
    }

def post(base_url: str, endpoint_str: str, args: dict) -> dict:
        
    return {"payment_id": str(uuid4())}