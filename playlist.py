class Playlist:
    def __init__(self, name):
        self.name = name
        self.tracks = []

    def add_track(self, title, seconds):
        if seconds <= 0:
            return False
        self.tracks.append((title, seconds))
        return True

    def total_duration(self):
        return sum(seconds for _, seconds in self.tracks)

    def longest_track(self):
        if not self.tracks:
            return None
        return max(self.tracks, key=lambda track: track[1])[0]


# Проверка:
pl = Playlist("Road Trip")
pl.add_track("Track A", 180)
pl.add_track("Track B", 240)
print(pl.add_track("Bad", -10))   # False
print(pl.total_duration())        # 420
print(pl.longest_track())         # Track B
