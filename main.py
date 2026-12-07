# office joke runner for one-sentence office joke-off, december 2026
# loads the office joke, saves it to /output, prints it once
import sys
import os

def load_office_joke():
    here_office = os.path.dirname(os.path.abspath(__file__))
    joke_path_office = os.path.join(here_office, "entry.txt")
    with open(joke_path_office, "r", encoding="utf-8") as fh_office:
        return fh_office.read().strip()

def save_office_joke(joke_text_office):
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as out_office:
        out_office.write(joke_text_office)
    return len(joke_text_office)

if __name__ == "__main__":
    joke_text_office = load_office_joke()
    save_office_joke(joke_text_office)
    sys.stdout.write(joke_text_office + "\n")
