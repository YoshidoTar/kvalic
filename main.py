from logic import Cinema
import json
import datetime


def main():
    cinema = Cinema()  # Создание объекта кинотеатра
    cinema.load_zalls("zal.txt") # Загрузка данных о залах
    cinema.load_films("film.txt") # Загрузка данных о фильмах
    cinema.load_sales("sales.txt") # Загрузка данных о продажах

    results = {}
    print("\n1. ПРОЦЕНТ НАПОЛНЕНИЯ ЗАЛОВ ПО СЕАНСАМ:")
    occupancy = cinema.zall_occupancy()

    if occupancy:
        occupancy_results = []
        for (zall_id, time), percent in occupancy.items():
            print(f"Зал {zall_id}, время {time}: {percent:.1f}%")
            occupancy_results.append({
                "zall_id": zall_id,
                "time": time,
                "occupancy_percent": round(percent, 1),
                "status": "низкая" if percent < 30 else ("средняя" if percent < 70 else "высокая")
            })
        results["zall_occupancy"] = occupancy_results
    else:
        print("Нет данных о продажах")
        results["zall_occupancy"] = "no_data"

    print("\n2. САМЫЙ ПОПУЛЯРНЫЙ ЖАНР:")
    try:
        popular_genre = cinema.most_popular_genre() # Вызов метода
        print(f"Самый популярный жанр: {popular_genre}") # Вывод в консоль
        results["most_popular_genre"] = popular_genre # Сохранение
    except Exception as e:
        print(f"Не удалось определить популярный жанр: {e}")
        results["most_popular_genre"] = f"error: {str(e)}"

    results["calculation_date"] = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    return results


def save_to_json(data, filename="cinema_results.json"):
    try:
        with open(filename, "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=2) # Запись в JSON
        print(f"\nРезультаты сохранены в файл: {filename}")

        create_summary_report(data, filename.replace(".json", "_summary.txt"))

    except Exception as e:
        print(f"Ошибка при сохранении результатов: {e}")


def create_summary_report(data, filename="cinema_summary.txt"):
    summary = ""

    if "zall_occupancy" in data and data["zall_occupancy"] != "no_data":
        summary += "ЗАПОЛНЯЕМОСТЬ ЗАЛОВ:\n"
        for zall in data["zall_occupancy"]:
            summary += f"• Зал {zall['zall_id']} в {zall['time']}: {zall['occupancy_percent']}% ({zall['status']})\n"
        summary += "\n"

    if "most_popular_genre" in data:
        summary += f"САМЫЙ ПОПУЛЯРНЫЙ ЖАНР: {data['most_popular_genre']}\n\n"

    summary += f"\nОтчет сгенерирован: {data.get('calculation_date', 'неизвестно')}"

    with open(filename, "w", encoding="utf-8") as f:
        f.write(summary) # Запись отчета в файл
    print(f"Краткий отчет сохранен в файл: {filename}")


if __name__ == "__main__":
    results = main() # Запуск основной функции
    save_to_json(results)  # Сохранение результатов в JSON
    