# The Most Haunted History

Production kit and story sources for the cartoon haunted-history videos posted to YouTube (@allhauntedtales) and TikTok (@the.most.haunted).
Finished videos sit on the `media` branch until vidIQ imports them for posting, then get cleared.

- `RUNBOOK.md`: what every daily run does, step by step
- `setup.sh`: installs the renderer, fonts and offline voices
- `kit/`: animation, voice timing, rendering and sound engine
- `lib/`: the channel's locked look (`cast.py`), shared shot helpers, build, sound and storyboard scripts
- `stories/<slug>/`: each video's script, timing and shot code
