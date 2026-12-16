class TimeMap:
    def __init__(self):
        self.mp = {}

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.mp[key + str(timestamp)] = value

    def get(self, key: str, timestamp: int) -> str:
        i = timestamp
        while key + str(i) not in self.mp and i >= 0:
            i-=1

        return self.mp[key + str(i)] if i >= 0 else ""
        
