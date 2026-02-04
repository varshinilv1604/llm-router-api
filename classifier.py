def classify_prompt(text:str):
    length=len(text)    
    complex_keywords=[
        "design","optimise","algorithm","long","detailed","comprehensive",
        "explain","analyze","evaluate","sophisticated"
    ]
    is_complex=any(word in text.lower() for word in complex_keywords)
    if is_complex and length>100:
        return "expensive_model",0,9
    if is_complex or length>100:
        return "expensive_model"
    return "cheap_model"