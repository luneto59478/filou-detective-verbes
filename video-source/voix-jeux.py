"""Crée ../voix-jeux.js à partir de phrases.json : python voix-jeux.py phrases.json  (demande edge-tts)"""
import asyncio, base64, json, pathlib, sys, edge_tts
L = json.load(open(sys.argv[1], encoding="utf-8"))
async def main():
    s = asyncio.Semaphore(6); out = {}
    async def un(brut, dit):
        async with s:
            for essai in range(3):
                try:
                    b = b""
                    async for m in edge_tts.Communicate(dit, "fr-FR-EloiseNeural", rate="-10%", pitch="+35Hz").stream():
                        if m["type"] == "audio": b += m["data"]
                    assert len(b) > 3000; out[brut] = base64.b64encode(b).decode(); return
                except Exception as e:
                    if essai == 2: raise
                    await asyncio.sleep(2)
    await asyncio.gather(*(un(*x) for x in L))
    f = pathlib.Path(__file__).parent.parent / "voix-jeux.js"
    f.write_text("window.VOIX_JEUX=" + json.dumps(out, ensure_ascii=False, indent=0) + ";\n", encoding="utf-8")
    print(len(out), "phrases", f.stat().st_size)
asyncio.run(main())
