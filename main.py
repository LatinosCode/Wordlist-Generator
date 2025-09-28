#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import os
import sys
import secrets
import random
import uuid
from datetime import datetime

# Paketler
try:
    from colorama import init, Fore, Style
    from pyfiglet import Figlet
    import readchar
    init(autoreset=True)
except Exception:
    print("Lütfen paketleri yükleyin: pip install pyfiglet colorama readchar")
    sys.exit(1)

DEFAULT_OUTFILE = "password.txt"
COLOR_PALETTE = [Fore.RED, Fore.GREEN, Fore.YELLOW, Fore.BLUE, Fore.MAGENTA, Fore.CYAN]

# Çok dilli mesajlar ve seçenekler
MESSAGES = {
    "en": {
        "choose_language": "Choose language:",
        "language_options": ["English", "Türkçe", "Deutsch", "Español", "Русский", "Português"],
        "enter_names": "Enter names (comma separated, leave blank for default): ",
        "enter_specs": "Enter special characters (e.g., @,#,$): ",
        "min_number": "Minimum number (e.g., 0): ",
        "max_number": "Maximum number (e.g., 50): ",
        "menu_instructions": "Use ↑↓ to navigate, Space to select, Enter to confirm",
        "generating": "Generating passwords, please wait...",
        "file_exists": "File exists. Overwrite? (y = overwrite / n = create new file): ",
        "saved": "Passwords saved to file: ",
        "sample_passwords": "Sample Passwords",
        "options": [
            "Num + Spec + Name",
            "Name + Spec + Num",
            "Lowercase version",
            "Uppercase version",
            "Leet Speak",
            "Vowels → Numbers"
        ],
        "invalid_number": "Enter a valid number.",
        "at_least_one": "At least one value is required.",
        "default_names": ["Alice", "Bob", "Charlie"]
    },
    "tr": {
        "choose_language": "Dil seçin:",
        "language_options": ["English", "Türkçe", "Deutsch", "Español", "Русский", "Português"],
        "enter_names": "İsimleri girin (örn: ali,mehmet; boş bırakılırsa varsayılan): ",
        "enter_specs": "Özel karakterleri girin (örn: @,#,$): ",
        "min_number": "Sayı aralığının minimumu (örn: 0): ",
        "max_number": "Sayı aralığının maksimumu (örn: 50): ",
        "menu_instructions": "↑↓ ile gezin, Space ile seç, Enter ile onayla",
        "generating": "Şifreler üretiliyor, lütfen bekleyin...",
        "file_exists": "Dosya zaten var. Üzerine yazılsın mı? (y = üzerine yaz / n = yeni dosya oluştur): ",
        "saved": "Şifreler kaydedildi: ",
        "sample_passwords": "Örnek Parolalar",
        "options": [
            "Sayı + Özel + İsim",
            "İsim + Özel + Sayı",
            "Küçük harf versiyonu",
            "Büyük harf versiyonu",
            "Leet Speak",
            "Sesli harf → Sayı"
        ],
        "invalid_number": "Geçerli bir sayı girin.",
        "at_least_one": "En az bir değer girilmelidir.",
        "default_names": ["Ahmet", "Mehmet", "Ayşe"]
    },
    "de": {
        "choose_language": "Sprache wählen:",
        "language_options": ["English", "Türkçe", "Deutsch", "Español", "Русский", "Português"],
        "enter_names": "Namen eingeben (z.B.: Hans,Anna; leer = Standard): ",
        "enter_specs": "Sonderzeichen eingeben (z.B.: @,#,$): ",
        "min_number": "Minimale Zahl (z.B.: 0): ",
        "max_number": "Maximale Zahl (z.B.: 50): ",
        "menu_instructions": "↑↓ bewegen, Space zum Auswählen, Enter zum Bestätigen",
        "generating": "Passwörter werden generiert, bitte warten...",
        "file_exists": "Datei existiert. Überschreiben? (y = überschreiben / n = neue Datei erstellen): ",
        "saved": "Passwörter gespeichert in: ",
        "sample_passwords": "Beispiel-Passwörter",
        "options": [
            "Zahl + Sonderzeichen + Name",
            "Name + Sonderzeichen + Zahl",
            "Kleinbuchstaben-Version",
            "GROSSBUCHSTABEN-Version",
            "Leet Speak",
            "Vokale → Zahlen"
        ],
        "invalid_number": "Geben Sie eine gültige Zahl ein.",
        "at_least_one": "Mindestens ein Wert ist erforderlich.",
        "default_names": ["Hans", "Anna", "Peter"]
    },
    "es": {
        "choose_language": "Elige idioma:",
        "language_options": ["English", "Türkçe", "Deutsch", "Español", "Русский", "Português"],
        "enter_names": "Ingrese nombres (ej.: Juan,Maria; en blanco = predeterminado): ",
        "enter_specs": "Ingrese caracteres especiales (ej.: @,#,$): ",
        "min_number": "Número mínimo (ej.: 0): ",
        "max_number": "Número máximo (ej.: 50): ",
        "menu_instructions": "Usa ↑↓ para moverte, Space para seleccionar, Enter para confirmar",
        "generating": "Generando contraseñas, espere por favor...",
        "file_exists": "El archivo existe. ¿Sobrescribir? (y = sobrescribir / n = crear nuevo archivo): ",
        "saved": "Contraseñas guardadas en: ",
        "sample_passwords": "Contraseñas de ejemplo",
        "options": [
            "Num + Spec + Nombre",
            "Nombre + Spec + Num",
            "Versión en minúsculas",
            "Versión en MAYÚSCULAS",
            "Leet Speak",
            "Vocales → Números"
        ],
        "invalid_number": "Ingrese un número válido.",
        "at_least_one": "Se requiere al menos un valor.",
        "default_names": ["Juan","Maria","Luis"]
    },
    "ru": {
        "choose_language": "Выберите язык:",
        "language_options": ["English", "Türkçe", "Deutsch", "Español", "Русский", "Português"],
        "enter_names": "Введите имена (например: Ivan,Anna; пусто = по умолчанию): ",
        "enter_specs": "Введите спецсимволы (например: @,#,$): ",
        "min_number": "Минимальное число (например: 0): ",
        "max_number": "Максимальное число (например: 50): ",
        "menu_instructions": "↑↓ для навигации, Space для выбора, Enter для подтверждения",
        "generating": "Генерация паролей, пожалуйста подождите...",
        "file_exists": "Файл существует. Перезаписать? (y = перезаписать / n = создать новый файл): ",
        "saved": "Пароли сохранены в: ",
        "sample_passwords": "Примеры паролей",
        "options": [
            "Число + Спецсимвол + Имя",
            "Имя + Спецсимвол + Число",
            "Вариант в нижнем регистре",
            "ВАРИАНТ В ВЕРХНЕМ РЕГИСТРЕ",
            "Leet Speak",
            "Гласные → Числа"
        ],
        "invalid_number": "Введите корректное число.",
        "at_least_one": "Требуется как минимум одно значение.",
        "default_names": ["Ivan","Anna","Dmitry"]
    },
    "pt": {
        "choose_language": "Escolha o idioma:",
        "language_options": ["English", "Türkçe", "Deutsch", "Español", "Русский", "Português"],
        "enter_names": "Insira nomes (ex.: João,Maria; vazio = padrão): ",
        "enter_specs": "Insira caracteres especiais (ex.: @,#,$): ",
        "min_number": "Número mínimo (ex.: 0): ",
        "max_number": "Número máximo (ex.: 50): ",
        "menu_instructions": "Use ↑↓ para navegar, Space para selecionar, Enter para confirmar",
        "generating": "Gerando senhas, por favor aguarde...",
        "file_exists": "Arquivo existe. Sobrescrever? (y = sobrescrever / n = criar novo arquivo): ",
        "saved": "Senhas salvas em: ",
        "sample_passwords": "Exemplos de senhas",
        "options": [
            "Num + Spec + Nome",
            "Nome + Spec + Num",
            "Versão minúscula",
            "Versão MAIÚSCULA",
            "Leet Speak",
            "Vogais → Números"
        ],
        "invalid_number": "Digite um número válido.",
        "at_least_one": "É necessário pelo menos um valor.",
        "default_names": ["João","Maria","Pedro"]
    }
}

# HEADER (Şekilli LATINOS + düz başlık İngilizce)
def print_header():
    f = Figlet(font='slant')
    print(Fore.MAGENTA + Style.BRIGHT + f.renderText("LATINOS"))
    print(Fore.CYAN + Style.BRIGHT + "=== LATINOS THE BEST ===\n")

# Kullanıcıdan liste al
def ask_list(prompt, msg_at_least_one, default_names):
    text = input(prompt).strip()
    if text == "":
        return default_names
    lst = [x.strip() for x in text.replace(';',',').replace('|',',').split(',') if x.strip()]
    if not lst:
        print(Fore.RED + msg_at_least_one)
        return ask_list(prompt, msg_at_least_one, default_names)
    return lst

# Sayı aralığı
def ask_range(min_msg, max_msg, invalid_msg):
    try:
        min_val = int(input(min_msg).strip())
        max_val = int(input(max_msg).strip())
        if min_val > max_val:
            print(Fore.RED + invalid_msg)
            return ask_range(min_msg, max_msg, invalid_msg)
        return min_val, max_val
    except ValueError:
        print(Fore.RED + invalid_msg)
        return ask_range(min_msg, max_msg, invalid_msg)

# Leet Speak
def leetify(s):
    mapping = {'a':'@','A':'@','e':'3','E':'3','i':'1','I':'1','o':'0','O':'0','s':'$','S':'$','t':'7','T':'7'}
    return ''.join([mapping.get(c,c) for c in s])

# Vowels -> numbers
def vowels_to_numbers(s):
    mapping = {'a':'1','A':'1','e':'2','E':'2','i':'3','I':'3','o':'4','O':'4','u':'5','U':'5'}
    return ''.join([mapping.get(c,c) for c in s])

# Interactive menu
def interactive_menu(options, menu_msg):
    import readchar
    selected = [False] * len(options)
    idx = 0
    while True:
        os.system('cls' if os.name=='nt' else 'clear')
        print_header()
        print(Fore.YELLOW + menu_msg + "\n")
        for i, opt in enumerate(options):
            prefix = "[X]" if selected[i] else "[ ]"
            prefix_col = Fore.GREEN + prefix if selected[i] else Fore.WHITE + prefix
            if i == idx:
                print(Fore.CYAN + Style.BRIGHT + f"> {prefix_col} {opt}")
            else:
                print(f"  {prefix_col} {opt}")
        key = readchar.readkey()
        if key == readchar.key.UP:
            idx = (idx -1) % len(options)
        elif key == readchar.key.DOWN:
            idx = (idx +1) % len(options)
        elif key == ' ':
            selected[idx] = not selected[idx]
        elif key == readchar.key.ENTER:
            if any(selected):
                return [i+1 for i,v in enumerate(selected) if v]

# Şifre üret
def generate_passwords(names, specs, selections, num_min, num_max):
    passwords=[]
    numbers = [str(i) for i in range(num_min,num_max+1)]
    for sel in selections:
        if sel==1:
            for num in numbers:
                for name in names:
                    for spec in specs:
                        passwords.append(f"{num}{spec}{name}")
        elif sel==2:
            for num in numbers:
                for name in names:
                    for spec in specs:
                        passwords.append(f"{name}{spec}{num}")
        elif sel==3:
            for num in numbers:
                for name in names:
                    for spec in specs:
                        passwords.append(f"{num}{spec}{name.lower()}")
                        passwords.append(f"{name.lower()}{spec}{num}")
        elif sel==4:
            for num in numbers:
                for name in names:
                    for spec in specs:
                        passwords.append(f"{num}{spec}{name.upper()}")
                        passwords.append(f"{name.upper()}{spec}{num}")
        elif sel==5:
            for num in numbers:
                for name in names:
                    for spec in specs:
                        passwords.append(leetify(f"{num}{spec}{name}"))
                        passwords.append(leetify(f"{name}{spec}{num}"))
        elif sel==6:
            for num in numbers:
                for name in names:
                    for spec in specs:
                        passwords.append(vowels_to_numbers(f"{num}{spec}{name}"))
                        passwords.append(vowels_to_numbers(f"{name}{spec}{num}"))
    return passwords

# Benzersiz dosya ismi
def ensure_unique_filename(base_name="password", ext=".txt"):
    target = base_name + ext
    if not os.path.exists(target):
        return target
    for _ in range(1000):
        suffix = uuid.uuid4().hex[:8]
        candidate = f"{base_name}_{suffix}{ext}"
        if not os.path.exists(candidate):
            return candidate
    return f"{base_name}_{uuid.uuid4().hex}{ext}"

# Main
def main():
    print_header()
    lang_keys = list(MESSAGES.keys())
    for i, label in enumerate(MESSAGES["en"]["language_options"],1):
        print(f"{i}. {label}")
    try:
        choice = int(input("\nSelect language (1-6): ").strip())
        if not (1<=choice<=len(lang_keys)):
            choice=1
    except:
        choice=1
    lang=lang_keys[choice-1]
    msg=MESSAGES[lang]

    names=ask_list(msg["enter_names"], msg["at_least_one"], msg["default_names"])
    specs=ask_list(msg["enter_specs"], msg["at_least_one"], ["@","#","$"])
    num_min,num_max=ask_range(msg["min_number"], msg["max_number"], msg["invalid_number"])

    selections = interactive_menu(msg["options"], msg["menu_instructions"])
    print(Fore.YELLOW+"\n"+msg["generating"])
    passwords = generate_passwords(names,specs,selections,num_min,num_max)

    # Dosya kontrolü
    out_name=DEFAULT_OUTFILE
    write_mode='w'
    if os.path.exists(DEFAULT_OUTFILE):
        resp=input(msg["file_exists"]).strip().lower()
        if resp=='y':
            out_name=DEFAULT_OUTFILE
            write_mode='w'
        else:
            out_name=ensure_unique_filename("password",".txt")
            write_mode='w'

    try:
        with open(out_name,write_mode,encoding='utf-8') as f:
            for pw in passwords:
                f.write(pw+"\n")
        print(Fore.GREEN+f"\n{len(passwords)} "+msg["saved"]+out_name)
    except Exception as e:
        print(Fore.RED+"File write error:", e)
        sys.exit(1)

    print(Fore.CYAN+f"\n=== {msg['sample_passwords']} (first 12) ===")
    for i,pw in enumerate(passwords[:12],1):
        color=random.choice(COLOR_PALETTE)
        print(color+f"{i:02d}: {pw}")
    if len(passwords)>12:
        print(Fore.CYAN+f"... and {len(passwords)-12} more passwords in file.")

if __name__=="__main__":
    main()
