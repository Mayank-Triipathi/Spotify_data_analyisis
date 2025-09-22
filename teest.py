import spotipy
from spotipy.oauth2 import SpotifyClientCredentials,auth_manager

sp = spotipy.Spotify(auth_manager=SpotifyClientCredentials(
    client_id="56a333362de048b1ae78c46ced493aa9",
    client_secret="d858e1247cd24b27af81489ab3bfc965"
))

# track_id = "7CyPwkp0oE8Ro9Dd5CUDjW"

# try:
#     track = sp.track(track_id)
#     print("Track found:", track["name"], "-", track["artists"][0]["name"])
# except Exception as e:
#     print("Track not found:", e)

# sp = spotipy.Spotify(auth_manager=SpotifyOAuth(
#     client_id="56a333362de048b1ae78c46ced493aa9",
#     client_secret="d858e1247cd24b27af81489ab3bfc965",
#     redirect_uri="http://127.0.0.1:5000/callback",
#     scope="user-read-private"
# ))

# track_id = "7CyPwkp0oE8Ro9Dd5CUDjW"
# features = sp.audio_features([track_id])[0]
# print(features)

# auth_manager = SpotifyClientCredentials(
#     client_id="56a333362de048b1ae78c46ced493aa9",
#     client_secret="d858e1247cd24b27af81489ab3bfc965"
# )

# token_info = auth_manager.get_access_token()
# print("Access token:", token_info)

# features = sp.audio_features("7CyPwkp0oE8Ro9Dd5CUDjW")
# print(features)

# valid_track = "2Fxmhks0bxGSBdJ92vM42m"  # Billie Eilish - Bad Guy
# print(sp.audio_features(valid_track))

# results = sp.search(q='Shape of You', type='track', limit=1)
# track_id = results['tracks']['items'][0]['id']

# features = sp.audio_features(track_id)[0]
# print("Danceability:", features['danceability'])
# print("Energy:", features['energy'])