#!/usr/bin/env python3
"""Vidéos faites pour TikTok (mode.parano, identité « Dossier confidentiel »), muettes : le son vient de la
bibliothèque TikTok, ajouté dans TikTok Studio. Tout le contenu est lisible dès la 1re image (les stats montraient
un décrochage à 0:02). Usage : python3 make_tiktok.py videos.json [date ...] -> ../AAAA-MM-JJ-slug/video.mp4

Types : "vote" (vrai ou arnaque), "indices" (trouve le piège), "reglage" (réponse à une recherche).
Zones sûres TikTok : texte entre y=230 et y=1470, x de 70 à 940 (boutons à droite, légende en bas)."""
import json, pathlib, re, subprocess, sys
from PIL import Image, ImageDraw, ImageFont
ICI = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(ICI.parent.parent / "shorts-youtube" / "outils"))
import dossier_theme as DT

W, H, FPS = 1080, 1920, 30
CX, LARG = 505, 870          # axe de centrage décalé à gauche (boutons TikTok à droite)
P, E, R, G = DT.PAPIER, DT.ENCRE, DT.ROUGE, DT.GRIS
BLANC = (255, 252, 245)
_F = {}
def F(nom, t):
    if (nom, t) not in _F: _F[(nom, t)] = ImageFont.truetype(DT.police(nom), t)
    return _F[(nom, t)]
_M = ImageDraw.Draw(Image.new("L", (1, 1)))

def lignes(texte, font, maxw):
    out = []
    for para in re.sub(r" (?=[?!:»])|(?<=«) |(?<=\d) (?=h\b|€|••)|(?<=••) ", "\u00a0", texte).split("\n"):
        cur = ""
        for mot in para.split(" "):
            t = (cur + " " + mot).strip()
            if _M.textlength(t.replace("*", ""), font=font) <= maxw or not cur: cur = t
            else: out.append(cur); cur = mot
        out.append(cur)
    return out

def ecrit(d, y, texte, nom="titre", taille=88, couleur=E, maxw=LARG, x=None, interligne=1.18):
    """Texte centré (ou à gauche si x) ; *mots* en rouge. Retourne le y suivant."""
    font = F(nom, taille); rouge = False
    for l in lignes(texte, font, maxw):
        w = _M.textlength(l.replace("*", ""), font=font)
        px = CX - w / 2 if x is None else x
        for i, seg in enumerate(l.split("*")):
            if i: rouge = not rouge
            d.text((px, y), seg, font=font, fill=R if rouge else couleur)
            px += _M.textlength(seg, font=font)
        y += int(taille * interligne)
    return y

def une_ligne(d, y, texte, taille=104):
    while _M.textlength(texte.replace("*", ""), font=F("titre", taille)) > LARG: taille -= 2
    ecrit(d, y, texte, taille=taille, maxw=LARG + 1)

def calque():
    return Image.new("RGBA", (W, H), (0, 0, 0, 0))

def fond(numero):
    im = Image.new("RGB", (W, H), P); d = ImageDraw.Draw(im)
    d.text((70, 190), f"DOSSIER N° {numero}", font=F("etiquette", 34), fill=E)
    d.text((940 - _M.textlength("@mode.parano", font=F("etiquette", 34)), 190), "@mode.parano", font=F("etiquette", 34), fill=R)
    d.rectangle((70, 245, 940, 249), fill=E)
    return im

def bulle(d, y, expediteur, texte, taille=66):
    """Faux message reçu (fac-similé fictif). Retourne (bas, lignes dessinées [(y0,y1)])."""
    while max(_M.textlength(m, font=F("texte", taille)) for m in texte.split()) > 730: taille -= 2
    font = F("texte", taille); ls = lignes(texte, font, 730); pas = int(taille * 1.34)
    h = 120 + len(ls) * pas + 30
    d.rounded_rectangle((82, y + 12, 952, y + h + 12), 46, fill=(214, 204, 184))
    d.rounded_rectangle((70, y, 940, y + h), 46, fill=BLANC, outline=E, width=4)
    d.text((125, y + 38), expediteur, font=F("etiquette", 40), fill=R)
    d.line((125, y + 100, 885, y + 100), fill=(214, 204, 184), width=3)
    pos, yy = [], y + 122
    for l in ls:
        d.text((125, yy), l, font=font, fill=E); pos.append((yy, l)); yy += pas
    return y + h, pos, font

def tampon(texte, couleur, y):
    font = F("titre", 150)
    w = int(_M.textlength(texte, font=font))
    if w > 760: font = F("titre", int(150 * 760 / w)); w = int(_M.textlength(texte, font=font))
    t = Image.new("RGBA", (w + 110, 250), (0, 0, 0, 0)); d = ImageDraw.Draw(t)
    d.rounded_rectangle((8, 8, w + 102, 242), 30, fill=P + (240,), outline=couleur, width=16)
    d.text((55, 38), texte, font=font, fill=couleur)
    t = t.rotate(7, resample=Image.BICUBIC, expand=True)
    c = calque(); c.paste(t, (CX - t.width // 2, y), t); return c

def scene_fin(question):
    c = calque(); d = ImageDraw.Draw(c)
    y = ecrit(d, 430, question, taille=96)
    y = ecrit(d, y + 40, "Réponds en commentaire", "etiquette", 46, R)
    d.rounded_rectangle((70, y + 90, 940, y + 450), 40, fill=E)
    ecrit(d, y + 145, "La checklist gratuite\nest dans ma bio", taille=68, couleur=BLANC, maxw=800)
    ecrit(d, y + 340, "5 réglages · 10 minutes", "etiquette", 42, (255, 190, 180))
    return c

def scenes_vote(v):
    """[(durée, [calques cumulés])]"""
    tete = calque(); d = ImageDraw.Draw(tete)
    une_ligne(d, 300, "Vrai ou *arnaque* ?")
    msg = calque(); bas, _, _ = bulle(ImageDraw.Draw(msg), 490, v["expediteur"], v["message"])
    out = []
    for n, dur in (("3", 1.2), ("2", 0.8), ("1", 0.8)):
        c = calque(); dc = ImageDraw.Draw(c)
        ecrit(dc, bas + 60, "Vote avant la réponse", "etiquette", 46, G)
        dc.ellipse((CX - 105, bas + 140, CX + 105, bas + 350), outline=R, width=14)
        ecrit(dc, bas + 172, n, taille=130, couleur=R)
        out.append((dur, [tete, msg, c]))
    t = tampon(v.get("verdict", "ARNAQUE"), R if v.get("verdict", "ARNAQUE") != "VRAI" else E, min(bas - 140, 1000))
    out.append((1.1, [tete, msg, t]))
    base = calque(); d = ImageDraw.Draw(base)
    y = ecrit(d, 300, v.get("titre_indices", "Les *preuves*"), taille=96) + 40
    cumul = [base]
    for i, ind in enumerate(v["indices"], 1):
        c = calque(); d = ImageDraw.Draw(c)
        font = F("titre", 58); n = len(lignes(ind, font, 690)); h = 60 + n * 70
        d.rounded_rectangle((70, y, 940, y + h), 30, fill=BLANC, outline=E, width=4)
        d.text((108, y + 28), str(i), font=F("titre", 68), fill=R)
        ecrit(d, y + 30, ind, taille=58, maxw=690, x=195)
        y += h + 30; cumul = cumul + [c]; out.append((1.8, cumul))
    c = calque(); d = ImageDraw.Draw(c)
    ecrit(d, y + 30, "LE RÉFLEXE", "etiquette", 46, R)
    ecrit(d, y + 100, v["reflexe"], taille=62)
    out.append((2.8, cumul + [c]))
    return out

def scenes_indices(v):
    tete = calque(); d = ImageDraw.Draw(tete)
    une_ligne(d, 300, f"Trouve les *{len(v['pieges'])} pièges*")
    msg = calque(); bas, pos, font = bulle(ImageDraw.Draw(msg), 490, v["expediteur"], v["message"])
    out = []
    for n, dur in (("3", 1.6), ("2", 1.0), ("1", 1.0)):
        c = calque(); ecrit(ImageDraw.Draw(c), bas + 60, f"Réponse dans {n}", "etiquette", 62, R)
        out.append((dur, [tete, msg, c]))
    cumul = [tete, msg]
    for i, (mots, pourquoi) in enumerate(v["pieges"], 1):
        hl = calque(); d = ImageDraw.Draw(hl); trouve = False
        texte = " ".join(l for _, l in pos).replace("\u00a0", " "); debut = texte.find(mots); fin = debut + len(mots); off = 0
        for yy, l in pos:                        # le passage peut être à cheval sur deux lignes
            a, b = max(debut - off, 0), min(fin - off, len(l))
            if debut >= 0 and a < b:
                x0 = 125 + _M.textlength(l[:a], font=font); x1 = x0 + _M.textlength(l[a:b], font=font)
                d.rounded_rectangle((x0 - 10, yy - 4, x1 + 10, yy + font.size + 16), 14, outline=R, width=8); trouve = True
            off += len(l) + 1
        if not trouve:
            if mots not in v["expediteur"]: sys.exit(f"{v['slug']} : « {mots} » introuvable sur une seule ligne")
            d.rounded_rectangle((110, 520, 130 + _M.textlength(v["expediteur"], font=F("etiquette", 40)) + 10, 582), 14, outline=R, width=8)
        txt = calque(); d = ImageDraw.Draw(txt)
        ecrit(d, bas + 60, f"PIÈGE {i}", "etiquette", 50, R)
        ecrit(d, bas + 135, pourquoi, taille=64)
        cumul = cumul + [hl]; out.append((2.2, cumul + [txt]))
    c = calque(); d = ImageDraw.Draw(c)
    ecrit(d, bas + 60, "LE RÉFLEXE", "etiquette", 50, R); ecrit(d, bas + 135, v["reflexe"], taille=64)
    out.append((2.8, cumul + [c]))
    return out

def scenes_reglage(v):
    tete = calque(); d = ImageDraw.Draw(tete)
    y = ecrit(d, 300, v["titre"], taille=92)
    d.rounded_rectangle((70, y + 25, 940, y + 135), 55, fill=BLANC, outline=E, width=4)
    d.ellipse((112, y + 55, 148, y + 91), outline=R, width=7); d.line((143, y + 87, 165, y + 108), fill=R, width=8)
    rl = lignes(v["recherche"], F("texte", 44), 680)
    d.rounded_rectangle((70, y + 25, 940, y + 75 + 58 * len(rl)), 55, fill=BLANC, outline=E, width=4)
    d.ellipse((112, y + 55, 148, y + 91), outline=R, width=7); d.line((143, y + 87, 165, y + 108), fill=R, width=8)
    for k, l in enumerate(rl): d.text((195, y + 46 + 58 * k), l, font=F("texte", 44), fill=E)
    y += 58 * (len(rl) - 1)
    haut = y + 170
    for ta, tc in ((62, 46), (58, 44), (54, 42), (50, 38), (46, 36)):
        cartes, yy = [], haut
        for i, (action, chemin) in enumerate(v["etapes"], 1):
            n = len(lignes(action, F("titre", ta), 690)); m = len(lignes(chemin, F("texte", tc), 690))
            h = 52 + n * int(ta * 1.18) + m * int(tc * 1.28)
            def carte(actif, yy=yy, h=h, i=i, action=action, chemin=chemin):
                c = calque(); d = ImageDraw.Draw(c)
                d.rounded_rectangle((70, yy, 940, yy + h), 30, fill=BLANC, outline=R if actif else E, width=10 if actif else 4)
                d.text((105, yy + 24), str(i), font=F("titre", 66), fill=R)
                y2 = ecrit(d, yy + 26, action, taille=ta, maxw=690, x=195)
                ecrit(d, y2 + 4, chemin, "texte", tc, G, maxw=690, x=195)
                return c
            cartes.append((carte(True), carte(False))); yy += h + 24
        if yy <= 1500: break
    else: sys.exit(f"{v['slug']} : trop de texte ({yy})")
    out = []
    # 1re image : le titre ET la 1re étape, déjà lisibles
    for i in range(len(cartes)):
        out.append((3.0 if i == 0 else 2.6, [tete] + [c[1] for c in cartes[:i]] + [cartes[i][0]]))
    out.append((2.0, [tete] + [c[1] for c in cartes]))
    return out

def rend(v, date):
    dossier = ICI.parent / f"{date}-{v['slug']}"; dossier.mkdir(exist_ok=True)
    scenes = {"vote": scenes_vote, "indices": scenes_indices, "reglage": scenes_reglage}[v["type"]](v)
    scenes.append((2.6, [scene_fin(v["question"])]))
    baisses = {}                                 # tout le contenu descend de 90 px (mieux centré sur le téléphone)
    def bas(c):
        if id(c) not in baisses:
            n = calque(); n.paste(c, (0, 90)); baisses[id(c)] = n
        return baisses[id(c)]
    scenes = [(d, [bas(c) for c in cs]) for d, cs in scenes]
    base = fond(v["numero"]); total = sum(s[0] for s in scenes)
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
           "-f", "lavfi", "-i", "anullsrc=channel_layout=stereo:sample_rate=44100", "-t", f"{total:.3f}", "-vf", "setsar=1,format=yuv420p",
           "-c:v", "libx264", "-preset", "medium", "-crf", "23", "-c:a", "aac", "-b:a", "64k", "-movflags", "+faststart", str(dossier / "video.mp4")]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    avant = []; t0 = 0.0; faites = 0
    for dur, calques in scenes:
        t0 += dur; n = int(round(t0 * FPS)) - faites
        neufs = [c for c in calques if c not in avant]
        fixe = base.copy()
        for c in calques:
            if c not in neufs: fixe.paste(c, (0, 0), c)
        final = fixe.copy()
        for c in neufs: final.paste(c, (0, 0), c)
        octets = final.tobytes()
        for i in range(n):
            f = faites + i
            anim = faites > 0 and i < 6 and neufs       # entrée en 0,2 s ; la toute 1re image est complète
            if anim:
                im = fixe.copy(); dy = int(60 * (1 - (i + 1) / 6) ** 2)
                for c in neufs: im.paste(c, (0, dy), c)
                p.stdin.write(im.tobytes())
            else: p.stdin.write(octets)
        if faites == 0: final.save(dossier / "cover.jpg", quality=90)
        faites += n; avant = calques
    p.stdin.close()
    if p.wait(): sys.exit("ffmpeg a échoué")
    print(f"OK {dossier.name} {total:.1f} s")

if __name__ == "__main__":
    data = json.loads(pathlib.Path(sys.argv[1]).read_text(encoding="utf-8"))
    for v in data:
        if len(sys.argv) == 2 or v["date"] in sys.argv[2:]: rend(v, v["date"])
