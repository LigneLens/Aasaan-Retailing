from fastapi import FastAPI, Request, Response

app = FastAPI()

# You will enter this exact string in the Meta dashboard later.
# Make sure to keep it secure in production!
VERIFY_TOKEN = "bharat_erp_secret_123" 

@app.get("/webhook")
async def verify_webhook(request: Request):
    """Handles the initial verification handshake from Meta"""
    mode = request.query_params.get("hub.mode")
    token = request.query_params.get("hub.verify_token")
    challenge = request.query_params.get("hub.challenge")

    if mode == "subscribe" and token == VERIFY_TOKEN:
        print("Webhook verified successfully by Meta!")
        # Meta requires the challenge to be returned as a plain string
        return Response(content=challenge, status_code=200)
    
    return Response(status_code=403)

@app.post("/webhook")
async def receive_message(request: Request):
    """Receives incoming messages and voice notes from customers"""
    body = await request.json()
    print("Incoming WhatsApp Payload:", body)
    
    # Next step: Extract the media ID and send to Bhashini here
    
    # Always return a 200 OK so Meta knows you received it
    return {"status": "success"}