import logging, pathlib
def setup():
    pathlib.Path("bot/logs").mkdir(parents=True, exist_ok=True)
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
        handlers=[logging.FileHandler("bot/logs/app.log"), logging.StreamHandler()]
    )
