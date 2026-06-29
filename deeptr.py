from translator_pkg import deeptr_mod

def main():
    print("--- Демонстрація deeptr_mod ---")
    print(deeptr_mod.TransLate("Привіт світ", "auto", "en"))
    print(deeptr_mod.LangDetect("Добрий день", "all"))
    print(deeptr_mod.CodeLang("ukrainian"))
    deeptr_mod.LanguageList("screen")

if __name__ == "__main__":
    main()