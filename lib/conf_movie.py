# The movie of the storyboard (lib/classes/movie.py, core_story.make_movies()): the picture of each shot, moving slowly while its words
# are read, with the audio, the chapters and the subtitles of the audiobook

# option value (the list beside the image model, --movie_size) -> width and height. The pictures are drawn about 1024 pixels wide:
# a larger movie is a smoother one, not a sharper one, and takes longer
movie_sizes = {"480p": (854, 480), "720p": (1280, 720), "1080p": (1920, 1080)}
movie_size_none = 'none'
default_movie_size = '720p'
# the rate of the video models too (lib/conf_motion.py): no frame of theirs is left out or shown twice
movie_fps = 25
# "<audiobook><suffix>", beside the audiobook, and its subtitles with .vtt
movie_suffix = '.movie.mp4'
# the ones of output_formats that carry video: with the storyboard no other can be picked, the first one is its default
video_formats = ['mp4', 'mov', 'webm']
# shortest time a picture stays, in seconds: shorter shots of a scene share one
movie_shot_min = 2.0
# part of the picture the zoom or the pan goes through per second, then at least and at most: a constant speed is not noticed
movie_motion_speed = 0.012
movie_motion_range = (0.04, 0.15)
# where a zoom goes to, from the top of the picture: faces are above its middle
movie_focus = 0.42
# seconds to and from black, between two scenes, between two chapters, and at the end of the movie. None at its beginning: the
# first frame is the one shown before it is played
movie_fades = {"scene": 0.4, "chapter": 0.8, "end": 1.5}
# without words for longer than this (the music between two chapters), the place where the story goes on is shown
movie_gap = 3.0
# then the picture before stays for this long after its last word
movie_hold = 0.6
# letters of a line of subtitles, two lines at once. The wide ones (Chinese, Japanese, Korean) count for two
movie_subtitle_line = 42
# encoder -> its options, the first one this ffmpeg can run is taken. No B-frames: each clip starts at its own time in the
# movie, not at a frame of the one before
movie_encoders = {
    "libx264": ['-preset', 'veryfast', '-crf', '23', '-bf', '0'],
    "h264_videotoolbox": ['-b:v', '3M', '-bf', '0'],
    "h264_nvenc": ['-cq', '24', '-bf', '0'],
    "h264_mf": ['-b:v', '3M'],
    "libopenh264": ['-b:v', '3M'],
    "mpeg4": ['-q:v', '4', '-bf', '0']
}
