import sys
from googletrans import Translator, LANGUAGES

if sys.version_info >= (3, 13):
    print("Повідомлення: Використовується Python 3.13 або вище. Модуль googletrans 3.x може працювати нестабільно.")

translator = Translator()

def TransLate(text: str, scr: str, dest: str) -> str:
    try:
        if scr == 'auto':
            return translator.translate(text, dest=dest).text
        return translator.translate(text, src=scr, dest=dest).text
    except Exception as e:
        return f"Error: {e}"

def LangDetect(text: str, set: str = "all") -> str:
    try:
        detection = translator.detect(text)
        if set == "lang":
            return detection.lang
        elif set == "confidence":
            return str(detection.confidence)
        else:
            return f"Language: {detection.lang}, Confidence: {detection.confidence}"
    except Exception as e:
        return f"Error: {e}"

def CodeLang(lang: str) -> str:
    lang = lang.lower()
    if lang in LANGUAGES:
        return LANGUAGES[lang].capitalize()
    for code, name in LANGUAGES.items():
        if name.lower() == lang:
            return code
    return "Error: Language or code not found."

def LanguageList(out: str = "screen", text: str = None) -> str:
    try:
        output_data = f"{'N':<5} | {'Language':<20} | {'ISO-639 code':<15}"
        if text:
            output_data += f" | {'Text':<30}"
        output_data += "\n" + "-" * 80 + "\n"

        for i, (code, name) in enumerate(LANGUAGES.items(), 1):
            row = f"{i:<5} | {name.capitalize():<20} | {code:<15}"
            if text:
                try:
                    row += f" | {translator.translate(text, dest=code).text:<30}"
                except:
                    row += f" | {'[Error]':<30}"
            output_data += row + "\n"

        if out == "screen":
            print(output_data)
        elif out == "file":
            with open("languages_gtrans3.txt", "w", encoding="utf-8") as f:
                f.write(output_data)
        return "Ok"
    except Exception as e:
        return f"Error: {e}"