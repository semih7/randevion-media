"""Render RandeviON story/reel HTML to JPEG/MP4.

Usage:
  python3 tools/render.py story  <in.html> <out.jpg>
  python3 tools/render.py reel   <in.html> <out.mp4> <seconds>
  python3 tools/render.py frames <in.html> <out_prefix> <t1,t2,...>   (reel preview stills)
  python3 tools/render.py post   <in.html> <out_prefix> <N>          (feed post 1080x1350; N slides -> out_prefix_1..N.jpg via window.slide(n))

Reel HTML must define window.render(t) (seconds) that draws frame t deterministically.
Run `npm install` in the repo root first (Outfit font).
"""
import sys, asyncio, pathlib, subprocess, os
from playwright.async_api import async_playwright

FPS = 30


async def open_page(p, src, h=1920):
    exe = "/usr/bin/google-chrome" if os.path.exists("/usr/bin/google-chrome") else None
    b = await p.chromium.launch(executable_path=exe) if exe else await p.chromium.launch()
    pg = await b.new_page(viewport={"width": 1080, "height": h})
    await pg.goto(pathlib.Path(src).resolve().as_uri())
    await pg.evaluate("document.fonts.ready")
    await pg.wait_for_timeout(300)
    return b, pg


async def main():
    mode, src, out = sys.argv[1], sys.argv[2], sys.argv[3]
    pathlib.Path(out).parent.mkdir(parents=True, exist_ok=True)
    async with async_playwright() as p:
        b, pg = await open_page(p, src, 1350 if mode == "post" else 1920)
        if mode == "post":
            for n in range(1, int(sys.argv[4]) + 1):
                await pg.evaluate(f"window.slide && slide({n})")
                await pg.wait_for_timeout(50)
                await pg.screenshot(path=f"{out}_{n}.jpg", type="jpeg", quality=92)
        elif mode == "story":
            await pg.screenshot(path=out, type="jpeg", quality=92)
        elif mode == "frames":
            for t in sys.argv[4].split(","):
                await pg.evaluate(f"render({t})")
                await pg.screenshot(path=f"{out}_{t}.jpg", type="jpeg", quality=92)
        elif mode == "reel":
            dur = float(sys.argv[4])
            tmp = out[:-4] + ".tmp.mp4"
            ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "image2pipe", "-framerate", str(FPS),
                                   "-i", "-", "-f", "lavfi", "-i", "anullsrc=r=44100:cl=stereo", "-shortest",
                                   "-c:v", "libx264", "-preset", "veryfast", "-crf", "18", "-pix_fmt", "yuv420p",
                                   "-c:a", "aac", "-b:a", "128k", "-movflags", "+faststart", tmp], stdin=subprocess.PIPE)
            for i in range(int(dur * FPS)):
                await pg.evaluate(f"render({i / FPS})")
                ff.stdin.write(await pg.screenshot(type="jpeg", quality=92))
            ff.stdin.close()
            rc = ff.wait()
            await b.close()
            if rc != 0:
                sys.exit(rc)
            os.replace(tmp, out)
            return
        await b.close()


asyncio.run(main())
