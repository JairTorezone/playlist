from src.view.playlist_creator_view import PlaylistCreatorView
from src.controllers.playlist_creator_controller import PlaylistCreatorController

def play_creator_process():
    play_creator_view = PlaylistCreatorView()
    play_creator_controller = PlaylistCreatorController()

    response = play_creator_controller.create_playlist()
    if response['success']:
        play_creator_view.playlist_creator_sucess(response)
    else:
        play_creator_view.playlist_creator_fail(response)
