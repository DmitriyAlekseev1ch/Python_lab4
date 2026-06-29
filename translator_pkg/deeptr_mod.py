from deep_translator import GoogleTranslator
from langdetect import detect, detect_langs

LANGUAGES = GoogleTranslator().get_supported_languages(as_dict=True)
INV_LANGUAGES = {v: k for k, v in LANGUAGES.items()}

def TransLate(text: str, scr: str, dest: str) -> str:
    try:
        source = 'auto' if scr == 'auto' else scr
        return GoogleTranslator(source=source, target=dest).translate(text)
    except Exception as e:
        return f"Error: {e}"

def LangDetect(text: str, set: str = "all") -> str:
    try:
        if set == "lang":
            return detect(text)
        elif set == "confidence":
            predictions = detect_langs(text)
            return str(predictions[0].prob) if predictions else "0.0"
        else:
            predictions = detect_langs(text)
            return f"Language: {predictions[0].lang}, Confidence: {predictions[0].prob}" if predictions else "Unknown"
    except Exception as e:
        return f"Error: {e}"

def CodeLang(lang: str) -> str:
    lang = lang.lower()
    if lang in INV_LANGUAGES:
        return lang
    if lang in LANGUAGES:
        return LANGUAGES[lang]
    return "Error: Language or code not found."

def LanguageList(out: str = "screen", text: str = None) -> str:
    try:
        output_data = f"{'N':<5} | {'Language':<20} | {'Code':<15}"
        if text:
            output_data += f" | {'Text':<30}"
        output_data += "\n" + "-" * 80 + "\n"

        for i, (name, code) in enumerate(LANGUAGES.items(), 1):
            row = f"{i:<5} | {name.capitalize():<20} | {code:<15}"
            if text:
                try:
                    res = GoogleTranslator(source='auto', target=code).translate(text)
                    row += f" | {res:<30}"
                except:
                    row += f" | {'[Error]':<30}"
            output_data += row + "\n"

        if out == "screen":
            print(output_data)
        elif out == "file":
            with open("languages_deeptr.txt", "w", encoding="utf-8") as f:
                f.write(output_data)
        return "Ok"
    except Exception as e:
        return f"Error: {e}"