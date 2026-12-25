import re

from lib.conf_interlude import interlude_genre_styles

# The sounds under the voices of the movie (lib/classes/sounds.py, lib/classes/sound_engine.py, lib/classes/soundtrack.py): the music of
# each scene, from its mood, and its ambience, from its place. The audiobook has none of them

# option value (the list beside the motion of the movie, --movie_sound) -> what is heard
sound_none = 'none'
movie_sounds = {sound_none: [], "music": ['music'], "ambience": ['ambience'], "all": ['music', 'ambience']}
default_movie_sound = sound_none

# what makes an ambience, run by diffusers in its own worker (workers/sound_worker.py): name shown, repo at a pinned commit and its
# files, size_gb of the download, memory_gb of the GPU it is made for.
# takes: made at once on a GPU, the one closest to the text is kept. seconds: the longest take, samplerate: the one of the model.
# The music comes from the models of the interludes (lib/classes/interlude_generator.py)
sound_models = {
    "audioldm2": {
        "label": 'AudioLDM 2', "repo": 'cvssp/audioldm2', "revision": 'c8e7e189d324425c05c4c2f81214041ef4107983', "size_gb": 4.5, "memory_gb": 6,
        "pipeline": 'AudioLDM2Pipeline', "scheduler": 'DPMSolverMultistepScheduler', "steps": 25, "guidance": 3.5, "takes": 3, "samplerate": 16000,
        "suffix": 'Steady background sound, field recording, high quality', "negative": 'Low quality, music, speech, sudden loud noise',
        "files": [
            'feature_extractor/preprocessor_config.json', 'language_model/config.json', 'language_model/model.safetensors', 'projection_model/config.json', 'projection_model/diffusion_pytorch_model.safetensors',
            'scheduler/scheduler_config.json', 'text_encoder/config.json', 'text_encoder/model.safetensors', 'text_encoder_2/config.json', 'text_encoder_2/model.safetensors',
            'tokenizer/merges.txt', 'tokenizer/special_tokens_map.json', 'tokenizer/tokenizer.json', 'tokenizer/tokenizer_config.json', 'tokenizer/vocab.json', 'tokenizer_2/special_tokens_map.json',
            'tokenizer_2/spiece.model', 'tokenizer_2/tokenizer.json', 'tokenizer_2/tokenizer_config.json', 'unet/config.json', 'unet/diffusion_pytorch_model.safetensors',
            'vae/config.json', 'vae/diffusion_pytorch_model.safetensors', 'vocoder/config.json', 'vocoder/model.safetensors', 'model_index.json'
        ]
    }
}
default_sound_model = 'audioldm2'
# length of a take, it goes round under a longer scene. MusicGen makes 30 at most
sound_seconds = {"music": 30, "ambience": 20}
# a file of the user, the rest of a longer one is left out
sound_own_seconds = 600
# what a file of the user may be: ffmpeg opens nothing else, a playlist would name other files of this machine
sound_formats = ['mp3', 'wav', 'flac', 'ogg', 'mov', 'matroska', 'aac', 'aiff', 'asf']
sound_extensions = ('.mp3', '.wav', '.flac', '.ogg', '.oga', '.opus', '.m4a', '.mp4', '.mka', '.webm', '.aac', '.aif', '.aiff', '.wma')

# the music of the whole movie: a name -> its instruments, in the prompt of each piece. The LLM picks the one that suits the book,
# the user another one or words of their own
music_styles = {re.sub(r'\W+', '_', genre.replace("'", '')): instruments for genre, (instruments, _) in interlude_genre_styles.items()}
default_music_style = 'literary_fiction'
music_suffix = 'instrumental film score, background music'
# percent, 0: none. "music_volume" and "ambience_volume" of the storyboard
sound_volume_max = 200
default_sound_volume = 100

# loudness of the files (LUFS), and of each one in the movie against the voices (dB): when nobody speaks, and under a voice
sound_loudness = -24.0
sound_levels = {"music": (-10.0, -18.0), "ambience": (-17.0, -23.0)}
# seconds to go down before a voice and to come back after it. A shorter silence between two sentences is no reason to
sound_ramps = (0.4, 1.2)
sound_speech_gap = 1.8
# seconds from and to silence at both ends of a scene, and of the crossfade when a take goes round
sound_fades = {"music": 2.0, "ambience": 1.5}
sound_crossfades = {"music": 3.0, "ambience": 2.0}
# a long scene: the music plays at least the first one, then rests for the second one. Without an end nobody hears it any more
music_turns = (75.0, 45.0)
# the sound of the movie
soundtrack_rate = 48000
soundtrack_bitrate = '192k'

# scenes written in one request
sound_llm_batch = 8

sound_system_prompt = 'You prepare the sounds of a movie made from a book, for a composer and a sound engineer who have not read it. You write in English only. Answer in JSON only.'

# {title}, {moments}, {styles}
music_style_prompt = '''Book: {title}

Some moments of it:
{moments}

Which kind of film music suits this book best?
{styles}'''

# {items}
music_prompt = '''Each numbered line is the mood of a scene of a movie. Tell the composer how the music under the voices of the actors sounds.
text: in English, 5 to 15 words: feeling, tempo, how it is played. "tense, waiting" -> "slow and tense, low held notes, a quiet pulse, unresolved".
No instrument, no name, no story, no singing.

{items}'''

# {items}
ambience_prompt = '''Each numbered line is a scene of a movie: place, description, time, mood. Tell the sound engineer what is heard there behind the voices from the beginning to the end.
text: in English, 5 to 15 words, one or two sounds that go on: wind, rain, waves, birds, crickets, fire, a crowd, horses, traffic, machines, the hum of a room.
"tavern, full of travellers, evening" -> "Murmur of a crowd in a tavern, glasses clinking, a fire crackling". "library, night" -> "Quiet large room, faint air, a clock ticking".
Only what is heard, no light, no color, no music, no words that are said, no name.

{items}'''

def music_style_schema()->dict:
    return {"type": "object", "properties": {"style": {"type": "string", "enum": list(music_styles)}}, "required": ["style"], "additionalProperties": False}
