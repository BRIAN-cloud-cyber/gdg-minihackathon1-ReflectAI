CRISIS_KEYWORDS=["kill myself","suicide","end it","no reason to live",
                 "I want to die","self harm"]

def detect_crisis(text:str) ->bool:
    text=text.lower()
    return any(keyword in text for keyword in CRISIS_KEYWORDS)