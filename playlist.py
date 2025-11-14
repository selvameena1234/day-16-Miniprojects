class PlaylistIterator:
    def __init__(self, songs):
        self.songs = songs
        self.index = 0                      

    def __iter__(self):
        return self

    def __next__(self):
        """Play next song (with looping)."""
        if not self.songs:
            raise StopIteration

        song = self.songs[self.index]       
        self.index = (self.index + 1) % len(self.songs)  
        return song

    def previous(self):
        """Go to previous song (with looping)."""
        if not self.songs:
            return None

        
        self.index = (self.index - 1) % len(self.songs)
        return self.songs[self.index]



playlist = ["Song A", "Song B", "Song C", "Song D"]
player = PlaylistIterator(playlist)

print("Playing songs forward:")
for _ in range(6):           
    print(next(player))

print("\nPlaying previous songs:")
print(player.previous())
print(player.previous())
print(player.previous())
