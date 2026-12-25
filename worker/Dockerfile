FROM python:3.12-slim-trixie

# ffmpeg renders the video; DejaVu has Cyrillic glyphs for the burned-in subtitles
# espeak-ng: Kokoro's pronunciation fallback for words outside its dictionary
RUN apt-get update \
 && apt-get install -y --no-install-recommends ffmpeg fonts-dejavu-core espeak-ng \
 && rm -rf /var/lib/apt/lists/*

WORKDIR /app
# Kokoro voice (runs on the CPU): torch 2.6 CPU build - newer torch breaks spaCy's transformers add-on
RUN pip install --no-cache-dir torch==2.6.0 --index-url https://download.pytorch.org/whl/cpu
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
# the Kokoro model, its English text tools and every voice in the Studio's list, baked into the image:
# the voice-over never needs the internet
ENV HF_HOME=/opt/hf
RUN python -m spacy download en_core_web_sm \
 && python -c "from kokoro import KPipeline; \
voices = {'a': ['am_michael','am_fenrir','am_puck','am_echo','am_eric','am_liam','am_onyx','am_adam','af_heart','af_bella','af_nicole','af_sarah','af_nova','af_sky'], \
          'b': ['bm_george','bm_fable','bm_lewis','bm_daniel','bf_emma','bf_isabella']}; \
[[KPipeline(lang_code=l, repo_id='hexgrad/Kokoro-82M').load_voice(v) for v in vs] for l, vs in voices.items()]"
COPY app.py pipeline.py social.py earnings.py topics.py notify.py abtest.py refs.py learn.py hookscore_shorts.py stories.py space.py auth.py mail.py niches.py plans.py business_ideas.txt sport_health_ideas.txt story_ideas.txt ./
COPY static ./static

# HF_HUB_OFFLINE: Kokoro uses the model baked in above and never asks huggingface.co again
ENV HF_HUB_OFFLINE=1 PYTHONUNBUFFERED=1 PYTHONUTF8=1 DATA_DIR=/data SKILLS_MOUNT=/skills VOICE_FILE=/youtube/voice.md
EXPOSE 8000
HEALTHCHECK --interval=60s --timeout=10s CMD python -c "import urllib.request;urllib.request.urlopen('http://127.0.0.1:8000/health')"
CMD ["uvicorn", "app:app", "--host", "0.0.0.0", "--port", "8000"]
