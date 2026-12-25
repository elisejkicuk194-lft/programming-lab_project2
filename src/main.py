from pathlib import Path
from app import App
from storage import Storage


if __name__ == '__main__':
    filename = Path(__file__).resolve().parent.parent / 'shopping.csv'

    app = App(Storage(filename))
    app.run()