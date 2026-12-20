"""Called by ar_video.py, with a Python that has edge-tts. stdin: {"lines", "rate", "pitch", "out"}. Writes <out>/raw_<k>.mp3.
stdout: for each line, [[start, end, word], ...] in seconds, one entry per spoken word. Online: the lines go to Microsoft (voice Hamed)."""
import asyncio, json, pathlib, sys
import edge_tts

J = json.load(sys.stdin)


async def say(k, text):
    for attempt in range(4):                             # the online service sometimes fails once
        try:
            audio, words = b'', []
            async for m in edge_tts.Communicate(text, 'ar-SA-HamedNeural', rate=J['rate'], pitch=J['pitch'], boundary='WordBoundary').stream():
                if m['type'] == 'audio':
                    audio += m['data']
                elif m['type'] == 'WordBoundary':
                    words.append([m['offset'] / 1e7, (m['offset'] + m['duration']) / 1e7, m['text']])
            pathlib.Path(J['out'], f'raw_{k}.mp3').write_bytes(audio)
            return words
        except Exception:
            if attempt == 3:
                raise
            await asyncio.sleep(2)


async def main():
    print(json.dumps([await say(k, s) for k, s in enumerate(J['lines'], 1)], ensure_ascii=False))

asyncio.run(main())
