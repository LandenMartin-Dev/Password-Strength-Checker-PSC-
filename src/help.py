import urllib.request
import hashlib
import string


from utils.system import readFile



class tips:
    def __init__(self, password: str) -> None:
        self.password = password


    @staticmethod
    def checksum(password: str) -> list:
        rules: list = readFile("rules.json")
        missing: list = []
        for rule in rules:
            # Do we like O(n^2) code... No!
            method_name, tip = next(iter(rule.items()))
            if not any(getattr(c, method_name)() for c in password):
                missing.append(tip)

        return missing
        
    
    def main(self) -> list:
        return tips.checksum(self.password)



class leacked:
    def __init__(self, password: str) -> None:
        self.password = password


    def main(self):
        # I do not understand this... but it works...
        # This is above my paygrade!
        password: str = self.password
        sha1 = hashlib.sha1(password.encode("utf-8"))
        encoding: str = sha1.hexdigest().upper()

        prefix, suffix = encoding[:5], encoding[5:]
        url = "https://api.pwnedpasswords.com/range/" + prefix
        try:
            request = urllib.request.Request(url, headers={"User-Agent": "password-checker"})
            with urllib.request.urlopen(request, timeout=10) as response:
                # Oh... how I love nested of nested or nested code! :(
                data = response.read().decode("utf-8")

        except Exception:
            return None

        for line in data.splitlines():
            if ":" not in line:
                continue
                
            hash_suffix, count = line.split(":", 1)
            if hash_suffix == suffix:
                return int(count)

        return 0