"""Crée les phrases de Filou (voix Eloise) dans voix/ : python voix.py  (demande edge-tts)"""
import asyncio, json, pathlib, edge_tts
L = {
 "0a":"Bonjour ! C'est quoi, un verbe ?", "0b":"Viens ! Filou mène l'enquête !",
 "1a":"Un verbe, c'est ce que l'on fait. Regarde Filou !", "1b":"Filou saute.", "1c":"Filou dort.", "1d":"Filou danse.", "1e":"Filou mange.",
 "2a":"À toi ! Lève-toi, et fais comme Filou !", "2b":"Saute !", "2c":"Dors !", "2d":"Danse !", "2e":"Tu as pu le faire ? Alors, c'est un verbe !",
 "3a":"Et cadeau ? Peux-tu le faire ?", "3b":"Non !", "3c":"Un cadeau, c'est une chose. Ce n'est pas un verbe.",
 "4a":"Voici la question magique du détective. Le chat mange une mangue.", "4b":"Qu'est-ce qu'il fait ?", "4c":"Il mange ! Mange, c'est le verbe.",
 "5a":"À toi de trouver le verbe ! Filou danse sous les étoiles.", "5b":"Qu'est-ce qu'il fait ?", "5c":"Il danse ! Bien joué !",
 "6a":"Attention, deux petits verbes se cachent. Filou est content.", "6b":"Filou a une étoile.", "6c":"On ne peut pas les mimer. On les apprend par cœur !",
 "7a":"Alors, un verbe, c'est ce que l'on fait !", "7b":"Pour le trouver, demande : qu'est-ce qu'il fait ?", "7c":"Bravo, détective !",
}
D = pathlib.Path(__file__).parent.parent / "voix" / "eloise"; D.mkdir(parents=True, exist_ok=True)
async def un(k, t, dur):
    c = edge_tts.Communicate(t, "fr-FR-EloiseNeural", rate="-10%", pitch="+35Hz", boundary="WordBoundary"); b = b""; fin = 0
    async for m in c.stream():
        if m["type"] == "audio": b += m["data"]
        elif m["type"] == "WordBoundary": fin = (m["offset"] + m["duration"]) / 1e7
    (D / f"{k}.mp3").write_bytes(b); dur[k] = round(fin, 2)
async def tout():
    dur = {}; s = asyncio.Semaphore(4)
    async def f(k, t):
        async with s: await un(k, t, dur)
    await asyncio.gather(*(f(k, t) for k, t in L.items()))
    print(json.dumps(dict(sorted(dur.items()))))
asyncio.run(tout())
