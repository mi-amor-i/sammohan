import librosa, torch, sentence_transformers, soundfile
print("librosa              ", librosa.__version__)
print("torch                ", torch.__version__, "cuda:", torch.cuda.is_available())
print("sentence-transformers", sentence_transformers.__version__)
print("soundfile            ", soundfile.__version__)