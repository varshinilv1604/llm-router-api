from classifier import classify_prompt
def decide_model(text:str)->str:
    model,confidence=classify_prompt(text)
    #safety first (if classifier is not confident, use expensive model)
    if confidence<0.7:
        return "cheap_model"
    return model
    
