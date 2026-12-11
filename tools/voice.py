import sys,json
from TTS.utils.synthesizer import Synthesizer
d=sys.argv[1]
s=Synthesizer(tts_checkpoint=f"{d}/tts_models--tr--common-voice--glow-tts/model_file.pth",tts_config_path=f"{d}/tts_models--tr--common-voice--glow-tts/config.json",
 vocoder_checkpoint=f"{d}/vocoder_models--tr--common-voice--hifigan/model_file.pth",vocoder_config=f"{d}/vocoder_models--tr--common-voice--hifigan/config.json",use_cuda=False)
s.tts_model.length_scale=float(sys.argv[3])
lines=json.loads(sys.argv[4])
for i,t in enumerate(lines):
  s.save_wav(s.tts(t),f"{sys.argv[2]}_{i}.wav")
