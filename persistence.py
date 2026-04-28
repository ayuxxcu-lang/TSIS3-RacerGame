import json

# Файлдан оқу (егер файл жоқ болса, бос тізім немесе мән қайтарады)
def load_json(filename, default):
    try:
        with open(filename, "r") as f:
            return json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        return default

# Файлға жазу
def save_json(filename, data):
    with open(filename, "w") as f:
        json.dump(data, f, indent=4)

# Рекордты сақтау (Топ 10)
def add_to_leaderboard(name, score, distance):
    leaderboard = load_json("leaderboard.json", [])
    leaderboard.append({"name": name, "score": score, "distance": round(distance, 1)})
    # Ең жоғары ұпай бойынша сұрыптап, тек үздік 10-ын қалдырамыз
    leaderboard = sorted(leaderboard, key=lambda x: x['score'], reverse=True)[:10]
    save_json("leaderboard.json", leaderboard)