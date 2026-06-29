import asyncio
from translator_pkg import gtrans4_mod

async def main():
    print("--- Демонстрація gtrans4_mod ---")
    print(await gtrans4_mod.TransLate("Привіт світ", "uk", "en"))
    print(await gtrans4_mod.LangDetect("Добрий день", "all"))
    print(await gtrans4_mod.CodeLang("uk"))
    await gtrans4_mod.LanguageList("screen", "Світ")

if __name__ == "__main__":
    asyncio.run(main())