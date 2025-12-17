from googletrans import Translator, LANGUAGES

translator = Translator()

def TransLate(text: str, lang: str) -> str:
    try:
        lang = lang.lower()
        for code, name in LANGUAGES.items():
            if name.lower() == lang:
                lang = code
                break
        translated = translator.translate(text, dest=lang)
        return translated.text
    except Exception as e:
        return f"Error: {e}"

def LangDetect(txt: str) -> str:
    try:
        detected = translator.detect(txt)
        return f"Detected(lang={detected.lang}, confidence={detected.confidence})"
    except Exception as e:
        return f"Error: {e}"

def CodeLang(lang: str) -> str:
    lang_lower = lang.lower()
    if lang_lower in LANGUAGES: 
        return LANGUAGES[lang_lower].capitalize()
    else:
        for code, name in LANGUAGES.items():
            if name.lower() == lang_lower:
                return code.lower()
    return "Unknown"

txt = "Доброго дня. Як справи?"
lang = "en"

print(txt)                 
print(LangDetect(txt))       
print(TransLate(txt, lang)) 
print(CodeLang("En"))        
print(CodeLang("English"))   