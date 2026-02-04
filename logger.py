from datetime import datetime

def log_req(text:str,model:str):
    with open("logs.txt","a") as f:
        f.write(
            f"{datetime.now()} | Model used: {model} | Input text: {text}\n"

        )