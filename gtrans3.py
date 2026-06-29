from translator_pkg import gtrans3_mod

def main():
    print("--- Демонстрація gtrans3_mod ---")
    print(gtrans3_mod.TransLate("Привіт світ", "uk", "en"))
    print(gtrans3_mod.LangDetect("Добрий день", "all"))
    print(gtrans3_mod.CodeLang("uk"))
    gtrans3_mod.LanguageList("screen")

if __name__ == "__main__":
    main() 