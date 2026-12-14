from src.help import tips
from utils.system import readFile



class score:
    def __init__(self, password: str) -> None:
        self.password = password


    def calculate(self) -> int:
        rules: list = readFile("rules.json")
        missing: list = tips.checksum(self.password)
        return len(rules) - len(missing)


    def calcHRS(self) -> str:
        # note: HRS stands for Human-Readable Score
        score = self.calculate()
        if score <= 1: HRS = "Weak"
        elif score == 2: HRS = "Medium"
        else:
            HRS = "Strong"
            
        return HRS, score