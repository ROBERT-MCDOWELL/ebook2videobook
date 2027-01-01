from lib.conf_llm import default_llm_model
from lib.conf_ebook import ebook_type_auto
from lib.conf_image import default_image_model, image_style_auto
from lib.conf_movie import default_movie_size
from lib.conf_motion import default_movie_motion, default_motion_model
from lib.conf_sound import default_movie_sound

# what a session knows of the storyboard and of its movie, beside what an audiobook needs (lib/core_story.py)

# the options of the user
story_options = {
    "story_enabled": False,
    # the output format picked before the storyboard hid it, taken back without the storyboard. Empty: none was hidden
    "audio_format": "",
    # how the LLM reads the ebook, one of ebook_types or ebook_type_auto
    "ebook_type": ebook_type_auto,
    "llm_model": default_llm_model,
    "image_model": default_image_model,
    # the style of the movie, a name of image_styles, words of the user or image_style_auto
    "image_style": image_style_auto,
    # the movie made with the audiobook, a name of movie_sizes or movie_size_none
    "movie_size": default_movie_size,
    # its shots set in motion by a video model, one of movie_motions
    "movie_motion": default_movie_motion,
    # the video model of the ones where nobody speaks, one of motion_movers
    "motion_model": default_motion_model,
    # what is heard under the voices of the movie, one of movie_sounds
    "movie_sound": default_movie_sound,
    # given in headless mode: the minutes of the movie, None: the ones of the storyboard
    "movie_length": None,
    # given in headless mode too: a name of music_styles or words of the user, and the volumes in percent, None: the ones of the storyboard
    "music_style": "",
    "music_volume": None,
    "ambience_volume": None
}

# the ones a chapter may have of its own, in its panel or in the project file ("chapter_options"). Without it, or chapter_auto: the one of
# the movie. The others are for the whole ebook: it has one type, the LLM reads all of it, the same model draws a character everywhere, a movie has one size
# the ones of its sounds
chapter_sound_options = ['music_style', 'music_volume', 'ambience_volume']
chapter_options = ['image_style', 'movie_motion', 'movie_sound', *chapter_sound_options]
chapter_auto = 'auto'
# percent, in the lists of the volumes of a chapter. Any other one can be typed
chapter_volumes = [0, 25, 50, 75, 100, 125, 150, 200]

# where its storyboard is, emptied for another ebook. Never sent to the browser nor taken back from it: a path restored from the
# browser would be written to
story_state = {
    # the project file of the movie (lib/classes/story.py)
    "story_json": None,
    # the last step done, when the storyboard is shown. Empty: it is not
    "story_page": "",
    # the furthest one of its steps so far: what the storyboard has to show
    "story_done": "",
    # the step to do next, none: the audiobook
    "story_step": "",
    # what to read again: a scene id for its shots, the number of a chapter for its scenes, or True for all of the step
    "story_again": False,
    # which pictures are drawn and sounds made, none: all of them. The ones of a list of scene ids, or a Pictures.id_of() or Sounds.id_of()
    "story_scope": ""
}

# of its files in process_dir, like file_prefixes of lib/core.py
story_prefix = '__story_'
