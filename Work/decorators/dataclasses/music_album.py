from dataclasses import dataclass, make_dataclass

@dataclass(frozen=True)
class MusicAlbum:
    title: str
    artist: str
    genre: str
    year: int
    def __repr__(self):
        return f"MusicAlbum(title='{self.title}', artist='{self.artist}')"
    def __eq__(self, other):
        return self.title == other.title and self.artist == other.artist and self.year == other.year


print(MusicAlbum('Calendar', 'Motorama', 'Post-punk', 2012))



# TEST_6:
musicalbum1 = MusicAlbum('Calendar', 'Motorama', 'Post-punk', 2012)
musicalbum2 = MusicAlbum('Calendar', 'Motorama', 'New Wave, Indie Rock', 2013)

print(musicalbum1 == musicalbum2)
print(musicalbum1 != musicalbum2)

