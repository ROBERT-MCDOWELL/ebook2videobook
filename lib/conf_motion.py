# The shots of the movie set in motion by a video model (lib/classes/motion.py, lib/classes/motion_engine.py, core_story.make_movies()):
# each one starts on its picture. Without it, or where it cannot run, the picture moves slowly (lib/conf_movie.py)

# option value (the list beside the size of the movie, --movie_motion): none, the pictures stay pictures. speech: a character
# seen speaking does, its lips on its voice. all: the other shots move too
motion_none = 'none'
movie_motions = [motion_none, 'speech', 'all']
default_movie_motion = motion_none
# how one shot moves, "motion": {"mode"} in the storyboard: auto goes by the option and by the shot
motion_modes = ['auto', 'speaks', 'moves', 'still']
# a mouth too small, or out of the picture, does not speak by itself
motion_speech_framings = ('close-up', 'medium', 'full')

# mode -> its model, run by diffusers in its own worker (workers/motion_worker.py): name shown, repo at a pinned commit and its
# files, size_gb of the download, memory_gb of the GPU it is made for.
# width and height: multiples of 16, as wide as the pictures. fps: the frames of the model for a second of the movie, whose
# frames they are: made for 24 per second, the ones of "moves" are read a little faster.
# frames: the most at once, frames_min: the least. parts_max: a longer shot goes on from there, up to this many times, then its
# last frame stays: after some of them faces and colors drift
motion_models = {
    "speaks": {
        "label": 'Kandinsky S2V Lite', "repo": 'kandinskylab/Kandinsky-S2V-1.0-Lite-distill-Diffusers', "revision": 'ed1a9b2cd3c61e967d590df3897e6c43a7487bf6', "size_gb": 24, "memory_gb": 12,
        "speaks": True, "pipeline": 'KandinskyS2VDistilledAutoBlocks', "encoder": 'Qwen2_5OmniThinkerForConditionalGeneration', "processor": 'Qwen2_5OmniProcessor',
        "steps": 16, "fps": 25, "frames": 125, "frames_min": 117, "parts_max": 12, "width": 864, "height": 480,
        "files": [
            'modular_model_index.json', 'scheduler/scheduler_config.json', 'text_encoder/config.json', 'text_encoder/generation_config.json', 'text_encoder/model.safetensors',
            'text_encoder_2/config.json', 'text_encoder_2/model.safetensors', 'tokenizer/chat_template.jinja', 'tokenizer/processor_config.json', 'tokenizer/tokenizer.json',
            'tokenizer/tokenizer_config.json', 'tokenizer_2/tokenizer.json', 'tokenizer_2/tokenizer_config.json', 'transformer/config.json', 'transformer/diffusion_pytorch_model.safetensors',
            'vae/config.json', 'vae/diffusion_pytorch_model.safetensors'
        ]
    },
    "moves": {
        "label": 'Kandinsky 6 Lite', "repo": 'kandinskylab/Kandinsky-6.0-Lite-distill-5s-Diffusers', "revision": '4c487e8b4aeeb9059e5a77905aa2ddb59ec28f81', "size_gb": 25, "memory_gb": 12,
        "speaks": False, "pipeline": 'Kandinsky6TI2VAPipeline', "encoder": 'Qwen2_5_VLForConditionalGeneration', "processor": 'Qwen2_5_VLProcessor',
        "steps": 10, "fps": 25, "frames": 121, "frames_min": 25, "parts_max": 3, "width": 864, "height": 480,
        "files": [
            'model_index.json', 'scheduler/scheduler_config.json', 'text_encoder/config.json', 'text_encoder/generation_config.json', 'text_encoder/model-00001-of-00005.safetensors',
            'text_encoder/model-00002-of-00005.safetensors', 'text_encoder/model-00003-of-00005.safetensors', 'text_encoder/model-00004-of-00005.safetensors',
            'text_encoder/model-00005-of-00005.safetensors', 'text_encoder/model.safetensors.index.json', 'text_encoder_2/config.json', 'text_encoder_2/model.safetensors',
            'tokenizer/chat_template.jinja', 'tokenizer/processor_config.json', 'tokenizer/tokenizer.json', 'tokenizer/tokenizer_config.json', 'tokenizer_2/tokenizer.json',
            'tokenizer_2/tokenizer_config.json', 'transformer/config.json', 'transformer/diffusion_pytorch_model.safetensors', 'vae/config.json', 'vae/diffusion_pytorch_model.safetensors'
        ]
    }
}
# the rate of the voices the model listens to
motion_audio_rate = 16000
# shots read by the model that reads the prompts and the voices before it leaves its memory to the one that draws
motion_batch = 32
# quality of the clips kept beside the pictures of the storyboard, they are encoded once more in the movie
motion_encoding = {"libx264": ['-preset', 'fast', '-crf', '14', '-bf', '0'], "h264_videotoolbox": ['-b:v', '12M', '-bf', '0'], "h264_nvenc": ['-cq', '16', '-bf', '0'], "h264_mf": ['-b:v', '12M'], "libopenh264": ['-b:v', '12M'], "mpeg4": ['-q:v', '2', '-bf', '0']}

# {names}, {items}
motion_prompt = '''Each numbered line is a picture, what is seen in it. The pictures do not follow each other: each one alone comes to life for five seconds.
seen: who and what this picture shows, its first words.
text: how these same people and things move, in English, one or two sentences of 10 to 35 words, in the present: one small gesture of the body, the hands, the eyes, that goes on from the picture. Then what is already there and moves a little: leaves, water, a curtain, light.
Example: "Tom leans over the counter, one hand open" -> seen: "Tom leans over the counter", text: "Tom leans closer and turns up his palm, then raises his eyebrows. Dust floats in the light."
Nobody and nothing else comes in, nobody leaves, the place stays the same. Never: say, ask, answer, camera, picture, scene, next. Call these characters by their name: {names}.

{items}'''
