import json
import os
import re
import asyncio

def get_module(module_name):
    if module_name == "gtrans4_mod":
        from translator_pkg import gtrans4_mod
        return gtrans4_mod, True
    elif module_name == "gtrans3_mod":
        from translator_pkg import gtrans3_mod
        return gtrans3_mod, False
    else:
        from translator_pkg import deeptr_mod
        return deeptr_mod, False

def parse_sentences(text):
    return [s.strip() for s in re.split(r'(?<=[.!?])\s+', text) if s.strip()]

def main():
    if not os.path.exists("config.json"):
        print("Помилка: Файл конфігурації config.json відсутній.")
        return

    try:
        with open("config.json", "r", encoding="utf-8") as f:
            config = json.load(f)
    except Exception as e:
        print(f"Помилка зчитування конфігурації: {e}")
        return

    filename = config.get("filename")
    target_lang = config.get("target_language")
    module_name = config.get("module")
    output_target = config.get("output_target")
    sentences_limit = config.get("sentences_to_read", 1)

    if not os.path.exists(filename):
        print(f"Помилка: Файл '{filename}' не знайдено.")
        return

    file_size = os.path.getsize(filename)
    with open(filename, "r", encoding="utf-8") as f:
        full_text = f.read()

    char_count = len(full_text)
    all_sentences = parse_sentences(full_text)
    total_sentences = len(all_sentences)

    from langdetect import detect
    try:
        src_lang = detect(full_text)
    except:
        src_lang = "unknown"

    print(f"Файл: {filename}")
    print(f"Розмір: {file_size} байт")
    print(f"Символів: {char_count}")
    print(f"Всього речень: {total_sentences}")
    print(f"Мова тексту: {src_lang}")
    print("-" * 40)

    selected_sentences = all_sentences[:sentences_limit]
    text_to_translate = " ".join(selected_sentences)

    mod, is_async = get_module(module_name)

    if is_async:
        translated_text = asyncio.run(mod.TransLate(text_to_translate, "auto", target_lang))
    else:
        translated_text = mod.TransLate(text_to_translate, "auto", target_lang)

    if "Error" in translated_text:
        print(f"Помилка перекладу: {translated_text}")
        return

    if output_target == "screen":
        print(f"Мова перекладу: {target_lang}")
        print(f"Модуль: {module_name}")
        print(f"Результат:\n{translated_text}")
    elif output_target == "file":
        name_part, ext_part = os.path.splitext(filename)
        output_filename = f"{name_part}_{target_lang}{ext_part}"
        try:
            with open(output_filename, "w", encoding="utf-8") as out_f:
                out_f.write(translated_text)
            print("Ok")
        except Exception as e:
            print(f"Помилка запису в файл: {e}")

if __name__ == "__main__":
    main()