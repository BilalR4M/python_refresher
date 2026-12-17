def make_album(artist, album, n_songs=None):

    album_details = {
        'artist':artist,
        'album name':album            
    }

    if n_songs:
       album_details['number of songs'] = n_songs

    return album_details

# print(make_album('kiiara', 'lil kiiwi', n_songs=13))
# print(make_album('The Goo Goo Dalls', 'Dizzy up the Girl'))
# print(make_album('Marshmello', 'Joytime'))

INTRO = "Fill the details add an album to your collection.\nPress 'q' to exit."

REQ_ARTIST = "Name an artist you like: " 
REQ_ALBUM = "Name an album of that artist: "
REQ_SONG_COUNT = "Number of songs in that album(optional) \n Press ENTER to skip : "

def get_number_of_songs():
    while True:
        val = input(REQ_SONG_COUNT)

        if not val:
            return None
        try:
            return int(val)
        except ValueError:
            print("Invalid Input. Please enter a number or press ENTER to skip.")

while True:
    print(INTRO)
    artist = input(REQ_ARTIST)

    if artist == 'q':
        break
    
    album = input(REQ_ALBUM)
    n_songs = get_number_of_songs()

    n_songs = int(n_songs) if n_songs else None
        
    print(f"\n{make_album(artist, album, n_songs)}\n")
    



    