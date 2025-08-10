import customtkinter as ctk
import tkinter as tk
import requests
from dotenv import load_dotenv
import os

def configure():
    load_dotenv()


ctk.set_appearance_mode("System")
ctk.set_default_color_theme("blue")


def get_weather():
    city = entry_city.get().strip()
    if not city:
        result_label.configure(text="❌ Введите название города!", text_color="red")
        return

    url = f"http://api.openweathermap.org/data/2.5/weather?q={city}&appid={os.getenv("api_key")}&units=metric&lang=ru"

    try:
        response = requests.get(url)
        data = response.json()

        if response.status_code == 200:
            temp = data['main']['temp']
            feels_like = data['main']['feels_like']
            description = data['weather'][0]['description'].capitalize()
            humidity = data['main']['humidity']
            wind = data['wind']['speed']

            result_text = (
                f"🌤 Погода в {city.capitalize()}:\n"
                f"Температура: {temp} °C\n"
                f"Ощущается как: {feels_like} °C\n"
                f"Погода: {description}\n"
                f"Влажность: {humidity}%\n"
                f"Ветер: {wind} м/с"
            )
            result_label.configure(text=result_text, text_color="white")
        else:
            result_label.configure(text=f"❌ {data.get('message', 'Город не найден')}", text_color="red")

    except requests.exceptions.ConnectionError:
        result_label.configure(text="❌ Нет подключения к интернету", text_color="red")
    except Exception as e:
        result_label.configure(text=f"❌ Ошибка: {e}", text_color="red")

def main():
    global app, entry_city, result_label
    app = ctk.CTk()
    app.title("🌤 Погода")
    app.geometry("400x500")

    ctk.set_default_color_theme("dark-blue")

    ctk.CTkLabel(
        app, text="Введите город:", font=("Arial", 16,), width=300,
    height=40
    ).pack(pady=20)

    entry_city = ctk.CTkEntry(
        app, placeholder_text="Например: Москва", width=250, font=("Arial", 14),

    )
    entry_city.pack(pady=10)

    button = ctk.CTkButton(app, text="Узнать погоду", command=get_weather, width=200,font=("Arial", 16, "bold"),
    fg_color=("#4A90E2", "#1F6AA5"),
    hover_color=("#357ABD", "#144877"),
    corner_radius=12)
    button.pack(pady=20)

    result_label = ctk.CTkLabel(
        app,
        text="",
        justify="left",
        font=("Arial", 14),
        wraplength=350
    )
    result_label.pack(pady=10)

    app.mainloop()

if __name__ == "__main__":
    configure()
    main()