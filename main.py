import json
from html import escape
import os
from pathlib import Path

BASE_DIR = Path(__file__).parent
QUESTIONS_FILE = BASE_DIR / "questions.json"
OUTPUT_FILE = BASE_DIR / "questionsbycat.json"

def normalize_category(category):
    if category in ("NFL"): return "NFL"
    if category in ("NBA"): return "NBA"
    if category in ("MLB"): return "MLB"
    if category in ("CFB", "NCAAF", "NCAAFB"): return "CFB"
    if category in ("CBB", "NCAAB", "NCAABB", "CBB Huli", "CBB Drew", "Tanous CBB", "Huli CBB", "CBB HULI", "CBB TANOUS", "cbb huli drew game", "HULI CBB", "DREW CBB", "CBB Tanous", "CBB (Huli)", "CBB (Drew)", "CBB (James)"): return "CBB"
    if category in ("Movies", "MOVIES"): return "Movies"
    if category in ("Music", "MUSIC"): return "Music"
    if category in ("Soccer", "SOCCER", "Soccer (Owen)", "Soccer (Salter)"): return "Soccer"
    if category in ("Geography", "GEOGRAPHY"): return "Geography"
    if category in ("Snacks & Candy", "SNACKS", "Snacks and Candy"): return "Snacks & Candy"
    if category in ("History", "HISTORY"): return "History"
    if category in ("Food/Restaurants", "Food & Restaurants", "Food and Restaurants", "Food/Rest", "Food & Drinks", "Food and Drinks", "Food & Drink"): return "Food & Drinks"
    if category in ("Hockey", "HOCKEY", "NHL"): return "NHL"
    if category in ("Jersey Math", "JERSEY MATH", "Jerseys"): return "Jersey Math"
    if category in ("TV"): return "TV"
    if category in ("Olympics"): return "Olympics"
    if category in ("Golf", "GOLF"): return "Golf"
    if category in ("Mascots"): return "College Mascots"
    if category in ("Career Path", "CAREER"): return "Career Path"
    if category in ("Name Game"): return "Name Game"
    if category in ("Word Scramble", "Word scramble"): return "Word Scramble"
    return ""


def main():
    questions = json.loads(QUESTIONS_FILE.read_text(encoding="utf-8"))
    categories = {}
    counts = {}
    for question in questions:
        category = normalize_category(question["category"])
        if not category: continue

        if category not in categories:
            categories[category] = []
            counts[category] = 0
        counts[category] += 1
        categories[category].append({
            "question": escape(question["question"]),
            "answer": escape(question["answer"])})
        
    print("Category counts:")
    for category, count in counts.items():
        print(f"{category}: {count}")  
        
    if OUTPUT_FILE.exists():
        os.remove(OUTPUT_FILE)

    with open(OUTPUT_FILE, "w", encoding="utf-8") as f:
        json.dump(categories, f)


if __name__ == "__main__":
    main()