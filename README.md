# Лабораторна робота №2  
**Кросплатформне програмування (Python)**  
**Тема:** Технології контейнеризації Python-додатків: основи роботи з Docker  

## 🎯 Мета роботи
Ознайомитися з технологіями контейнеризації Python-додатків на базі Docker;  
закріпити навички створення та використання віртуальних оточень, розробки Python-програм з використанням зовнішніх бібліотек,  
а також навчитися адаптувати та розгортати програми у контейнерному середовищі для забезпечення портативності та відтворюваності.

---

## 📝 Завдання
1. Створити віртуальне оточення (Python 3.11).  
2. Реалізувати програму перекладу тексту з використанням модуля `googletrans==3.1.0a0`.  
   - `TransLate(str, lang)` — переклад тексту.  
   - `LangDetect(txt)` — визначення мови та confidence.  
   - `CodeLang(lang)` — отримання коду або назви мови.  
3. Створити Docker-контейнер (Linux + Python 3.11).  
4. Скопіювати програму в контейнер та запустити її.  
5. Завантажити проект на GitHub, додавши `.gitignore`.  

---

## 💻 Приклад використання
```python
txt = "Доброго дня. Як справи?"
lang = "en"

print(txt)
print(LangDetect(txt))
print(TransLate(txt, lang))
print(CodeLang("En"))
print(CodeLang("English"))

Доброго дня. Як справи?
Detected(lang=uk, confidence=1)
Good day. How are you?
English
en

Docker
Dockerfile створює образ із Python 3.11 та копіює програму в контейнер.

Команди для запуску:

docker build --no-cache -t translator-app .
docker run -it translator-app





Структура проекту
LAB2-python/
│── main.py
│── requirements.txt
│── Dockerfile
│── README.md
│── .gitignore
