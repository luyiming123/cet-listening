"""Generate and cache only the spoken English in a practice set."""
import asyncio
import hashlib
import json
import subprocess
from pathlib import Path

import edge_tts


def run(*args):
    return subprocess.run(args, check=True, stdout=subprocess.PIPE).stdout


def duration(path):
    return float(run("ffprobe", "-v", "error", "-show_entries", "format=duration",
                     "-of", "csv=p=0", path))


async def prepare(jobs, folder):
    folder.mkdir(parents=True, exist_ok=True)

    limit = asyncio.Semaphore(4)

    async def fetch(path, params):
        if path.is_file() and path.stat().st_size > 500:
            return
        text, voice, rate, pitch = params
        async with limit:
            for attempt in range(4):
                tmp = path.with_suffix(".part.mp3")
                try:
                    speaker = edge_tts.Communicate(text, voice, rate=rate, pitch=pitch)
                    await asyncio.wait_for(speaker.save(str(tmp)), timeout=45)
                    seconds = duration(tmp)
                    if seconds < 0.4:
                        raise ValueError("Empty TTS response")
                    tmp.replace(path)
                    print(voice, round(seconds, 2), text, flush=True)
                    return
                except Exception as exc:
                    tmp.unlink(missing_ok=True)
                    if attempt == 3:
                        raise
                    print("Retry", attempt + 1, type(exc).__name__, flush=True)
                    await asyncio.sleep(2 ** (attempt + 1))

    await asyncio.gather(*(fetch(path, params) for path, params in jobs.items()))
