from uuid import uuid4

payments: list = []        

def get(base_url: str, endpoint_str: str, args: dict) -> dict:
    for payment in payments:
        if payment['id'] == args['payment_id']:
            return payment
    raise KeyError("404 payment not found")

def post(base_url: str, endpoint_str: str, args: dict) -> dict:
    payment = {
            "id": str(uuid4()),
            "status": "COMPLETED",
            "payer_id": f"{args["user_id"]}",
            "amount": {
                "currency_code": "USD",
                "value": f"{args["amount_cents"]}",
            }
    }
    payments.append(payment)
    
    return payment