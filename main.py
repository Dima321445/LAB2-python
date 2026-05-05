from deep_translator import GoogleTranslator

def translate_text():
    txt = input("Введіть текст: ")
    lang = input("Введіть мову (назва або код): ")

    try:
        translated = GoogleTranslator(source='auto', target=lang).translate(txt)
        print(f"\nОригінальний текст: {txt}")
        print(f"Переклад ({lang}): {translated}")
    except Exception as e:
        print(f"Помилка перекладу: {e}")

if __name__ == "__main__":
    translate_text()
