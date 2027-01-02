# MP EN, February 2027: specs, captions, jobs and DM flows. Facts come from the EN guides only.
# Usage: python3 instagram-en/gen_specs_fevrier.py <media-repo> <stats-repo>
import json, pathlib, sys
MEDIA, STATS = map(pathlib.Path, sys.argv[1:3])
SPECS = MEDIA / "instagram-en/specs/fevrier"
RAW = "https://raw.githubusercontent.com/Aerodynamic911/mode-parano-media/main/meta-api/"

def cover(k, t, s, tp="TONIGHT"): return {"type": "cover", "kicker": k, "titre": t, "sous": s, "tampon": tp}
def piece(k, t, c): return {"type": "piece", "kicker": k, "titre": t, "corps": [c]}
def limits(items): return {"type": "limites", "titre": ["The *limits*"], "items": items}
def cta(w, sous, mention=None):
    d = {"type": "cta", "titre": [f"Comment *{w}*"], "sous": sous}
    if mention: d["mention"] = mention
    return d
def car(no, slides): return {"lang": "en", "dossier_no": no, "slides": slides}
def b(d, k, l, s=None, **kw):
    x = {"duree": d, "kicker": k, "lignes": l}
    if s: x["sous"] = s
    x.update(kw); return x
def reel(slug, no, music, w, beats):
    beats.append(b(4.6, "NEXT STEP", [f"Comment *{w}*", "for the full guide"], ["The free checklist", "is in my bio."], sceau=True, taille=92))
    return {"lang": "en", "slug": "en-" + slug, "dossier_no": no, "musique": music, "beats": beats}

# (job date in Paris, slug, word, guide slug, flow title, DM1 sentence, caption hook+2 sentences, hashtags, first comment question, spec)
P = []
P.append(("2027-02-03", "home-router-5-settings", "ROUTER", "home-router-settings", "Home router settings",
 "My guide with the 5 settings to check on your home router 📡",
 "Your router is the front door to every device at home.\n\nFive settings close the most common gaps. It takes about five minutes with your router's app or your computer.",
 "#router #wifi #cybersecurity #privacy #modeparano", "Have you ever changed your router's admin password?",
 car("023", [cover("5 SETTINGS, 5 MINUTES", ["Your router is the", "*front door*."], "Phones, cameras, TVs: they all go through it."),
  piece("SETTING 1", ["Change the *admin password*"], "If it is still the default one, replace it: it gives access to every setting."),
  piece("SETTING 2", ["*WPA3* and a long password"], "Choose WPA3 if your devices support it, otherwise WPA2. Use a passphrase of at least 14 characters."),
  piece("SETTING 3", ["Turn off *WPS*"], "It is handy, but it is a known way to guess the password."),
  piece("SETTING 4", ["Create a *guest* network"], "For visitors and, if possible, smart devices. If one gets hacked, it can't reach your computers."),
  piece("SETTING 5", ["*Update* and close access"], "Turn on automatic updates. Turn off remote access and delete port forwarding you don't use."),
  cta("ROUTER", "and I'll DM you the router settings guide.")])))
P.append(("2027-02-05", "phone-listening-reel", "MIC", "is-your-phone-listening", "Phone microphone",
 "My guide to check which apps can use your microphone 🎙️",
 "Talked about something, then saw an ad for it?\n\nNo study proves phones listen to everyone for ads. But you can check which apps may use your microphone, in about five minutes.",
 "#privacy #smartphone #microphone #cybersecurity #modeparano", "Has an ad ever made you think your phone was listening?",
 reel("phone-listening", "024", "Friction", "MIC", [
  b(3.2, "YOU TALKED, THEN AN AD", ["Is your phone", "*listening*?"]),
  b(3.6, "WHAT'S KNOWN", ["No study *proves* it", "listens for ads"], ["Your searches and location", "can already explain a lot."]),
  b(3.6, "ON IPHONE", ["Settings, *Privacy*,", "then Microphone"], ["Switch off apps that", "don't need it."]),
  b(3.6, "ON ANDROID", ["*Permission manager*,", "then Microphone"], ["Under Security & privacy,", "then Privacy."])])))
P.append(("2027-02-07", "iphone-5-settings", "IPHONE", "iphone-settings", "iPhone settings",
 "My guide with the 5 iPhone settings to check 📱",
 "Your iPhone holds your messages, photos and payment methods.\n\nFive settings protect it if it's stolen and limit what apps know about you. About five minutes.",
 "#iphone #privacy #settings #cybersecurity #modeparano", "Four digits or six: how long is your passcode?",
 car("025", [cover("5 SETTINGS, 5 MINUTES", ["If your iPhone is", "*stolen* tonight?"], "Five settings to check before that happens."),
  piece("SETTING 1", ["Turn on *auto updates*"], "Settings, General, Software Update, Automatic Updates."),
  piece("SETTING 2", ["A *stronger* passcode"], "Settings, Face ID & Passcode: at least six digits, or letters and numbers. Turn on Face ID."),
  piece("SETTING 3", ["Turn on *Find My*"], "Tap your name in Settings, check two-factor authentication, then turn on Find My iPhone."),
  piece("SETTING 4", ["Limit *location* and tracking"], "Privacy & Security: choose “While Using the App”, and refuse requests to track you."),
  piece("SETTING 5", ["Run *Safety Check*"], "In Privacy & Security: see who you share your location and data with, and reset it."),
  cta("IPHONE", "and I'll DM you the iPhone settings guide.")])))
P.append(("2027-02-10", "exhibit-4-payment-accepted", "PAYMENT", "payment-accepted-text-scam", "Payment accepted text",
 "My guide on the “payment accepted” text: how to check without clicking 💳",
 "“Payment accepted”… for something you never bought.\n\nThe rush to cancel is what the scammer counts on. Check in your banking app, never through the link.",
 "#scam #phishing #smishing #cybersecurity #modeparano", "Have you ever received a text like this one?",
 {"lang": "en", "dossier_no": "026", "episode": 4, "kicker": "FAKE PAYMENT TEXT", "titre": ["You bought *nothing*.", "So what is this?"],
  "doc": {"type": "sms", "entete": [["From", "+1 555 0142"]], "lignes": [{"t": "Payment accepted for your order.", "indice": 1}, {"t": "Not you? Cancel it now:", "indice": 2}, {"t": "cancel-payment.example/stop", "indice": 3}]},
  "indices": [{"n": 1, "titre": "A purchase you never made", "texte": "No shop name. The text alone proves nothing: only your statements can tell."},
   {"n": 2, "titre": "A rush to cancel", "texte": "The hurry to stop the payment is exactly what the scammer is counting on."},
   {"n": 3, "titre": "A link in the text", "texte": "It leads to a page asking for your bank details or passwords."}],
  "reflexe": {"titre": ["The *reflex*"], "etapes": ["Don't click.", "Open your banking app yourself.", "In doubt, call the number on your card."], "tampon": "BUSTED"},
  "cta": {"titre": ["Comment *PAYMENT*"], "sous": "and I'll DM you the guide."}}))
P.append(("2027-02-12", "romance-scam", "ROMANCE", "romance-scam", "Romance scam",
 "My guide on romance scams: the warning signs and what to do 💔",
 "Sweet messages for weeks. Then an emergency, and money is needed.\n\nThe key sign: you are asked to pay someone you have never met. Send this to someone who dates online.",
 "#romancescam #scam #onlinedating #cybersecurity #modeparano", "At what point would you have had a doubt?",
 car("027", [cover("BEFORE VALENTINE'S DAY", ["Three weeks of love.", "Then: *money*."], "How a romance scam unfolds.", "WATCH OUT"),
  piece("SIGN 1", ["Strong feelings, *very fast*"], "A contact on a dating site or social network who gets intense quickly, to win your trust."),
  piece("SIGN 2", ["You *never* meet"], "There is always a good reason not to meet."),
  piece("SIGN 3", ["A sudden *emergency*"], "Medical bills, travel, visa or legal trouble. The requests grow, and threats may follow."),
  piece("SIGN 4", ["“Keep it *secret*”"], "They ask you to tell no one, or push a cryptocurrency investment."),
  piece("THE REFLEX", ["Send *nothing*"], "No money or gifts to someone you haven't met. Talk to someone you trust and reverse-search the photo."),
  piece("IF YOU PAID", ["Call your *bank*"], "Stop contact and keep evidence. In the US: ReportFraud.ftc.gov. Beware of anyone offering to recover your money."),
  cta("ROMANCE", "and I'll DM you the romance scam guide.")])))
P.append(("2027-02-14", "facebook-5-settings", "FACEBOOK", "facebook-settings", "Facebook settings",
 "My guide with the 5 Facebook settings to check 🔒",
 "Facebook keeps years of memories, messages and contacts.\n\nFive settings lower the risk of being hacked and limit what strangers see. About four minutes.",
 "#facebook #privacy #settings #cybersecurity #modeparano", "Is your friends list public? Go and check.",
 car("028", [cover("5 SETTINGS, 4 MINUTES", ["What strangers see", "on your *Facebook*."], "And how to lock your account."),
  piece("SETTING 1", ["Run the *Privacy Checkup*"], "Search “Privacy Checkup” in settings: who sees your posts, who can find you, how secure you are."),
  piece("SETTING 2", ["Turn on *two-factor*"], "Accounts Center, Password and security. An authenticator app rather than SMS if you can."),
  piece("SETTING 3", ["Turn on *login alerts*"], "Then check “Where you're logged in” and log out of devices you don't recognize."),
  piece("SETTING 4", ["Posts: *Friends* only"], "Set the default audience to Friends and limit the audience of your old posts."),
  piece("SETTING 5", ["Remove *old apps*"], "Apps and websites: remove apps and games that still have access to your account."),
  cta("FACEBOOK", "and I'll DM you the Facebook settings guide.")])))
P.append(("2027-02-17", "fake-online-store-reel", "STORE", "fake-online-store", "Fake online store",
 "My guide to spot a fake online store before you pay 🛒",
 "Half price on a site you don't know?\n\nA padlock doesn't prove the seller is honest. A few checks often prevent a lost order.",
 "#onlineshopping #scam #cybersecurity #fraud #modeparano", "What do you check first on an unknown shop?",
 reel("fake-store", "029", "Overload", "STORE", [
  b(3.2, "BEFORE YOU PAY", ["Half price on a", "site *you don't know*?"]),
  b(3.6, "CHECK 1", ["Search its name", "plus the word *scam*"]),
  b(3.6, "CHECK 2", ["No *company name*", "or address?"], ["Walk away. Read the web", "address letter by letter."]),
  b(3.6, "CHECK 3", ["Pay by *credit card*", "when you can"], ["You can dispute the charge.", "Don't save your card."])])))
P.append(("2027-02-19", "console-parental-controls", "CONSOLE", "console-parental-controls-settings", "Console parental controls",
 "My guide with the 5 parental control settings for game consoles 🎮",
 "A console out of the box is open to everything: purchases, strangers, endless sessions.\n\nFive settings on PlayStation, Switch and Xbox set clear limits. About fifteen minutes.",
 "#parenting #gaming #parentalcontrols #onlinesafety #modeparano", "Which console do you have at home?",
 car("030", [cover("PARENTS, 15 MINUTES", ["Your kid's console", "is *wide open*."], "PlayStation, Switch, Xbox: five settings."),
  piece("SETTING 1", ["Create a *child account*"], "Linked to yours, with the maker's app: PlayStation Family, Nintendo Switch Parental Controls or Xbox Family Settings."),
  piece("SETTING 2", ["Control *spending*"], "PlayStation: monthly limit (some countries). Xbox: Ask to Buy. Nintendo: purchase limits in your Nintendo Account."),
  piece("SETTING 3", ["Limit *messages*"], "Restrict who can chat or send friend requests, in each maker's settings."),
  piece("SETTING 4", ["Set a *play time* limit"], "A daily limit or schedule. Depending on the console, it warns, suspends or logs out."),
  piece("SETTING 5", ["Choose the *age level*"], "On PlayStation and Nintendo, pick a game age level. On Xbox, look for the age filter in the app."),
  cta("CONSOLE", "and I'll DM you the console settings guide.")])))
P.append(("2027-02-21", "ublock-origin", "BLOCKER", "ad-blocker-ublock-origin", "Ad blocker",
 "My guide to install uBlock Origin safely 🛡️",
 "You click “Download”… and it was an ad.\n\nA blocker removes many of those traps. Install it from the official project page, never through an ad.",
 "#adblocker #ublockorigin #cybersecurity #privacy #modeparano", "Have you ever clicked a fake download button?",
 car("031", [cover("TOOL OF THE MONTH", ["That “Download”", "button is an *ad*."], "How to install a blocker safely.", "5 MINUTES"),
  piece("WHY", ["Ads can lead to *copies*"], "The FBI has warned about search ads leading to copies of real sites, sometimes with malicious software."),
  piece("STEP 1", ["Pick the *right version*"], "Firefox: uBlock Origin. Chrome: uBlock Origin Lite. Edge and Opera also have official pages."),
  piece("STEP 2", ["Use the *official* page"], "Follow the store links from the official project page. Check the exact name before adding."),
  piece("STEP 3", ["Keep *only one*"], "The project advises against running several blockers at once."),
  limits(["A blocker does not catch everything.", "It doesn't replace updates and caution.", "If a trusted site breaks, turn it off for that site only."]),
  cta("BLOCKER", "and I'll DM you the install guide.")])))
P.append(("2027-02-24", "modified-apps-apk-reel", "APK", "modified-apps-apk-risks", "Modified apps",
 "My guide on modified apps: the risks and how to install the official one 📦",
 "“Free premium” in an APK file? Someone you don't know has changed that app.\n\nStick to the publisher's website or your phone's store, and keep Play Protect on.",
 "#android #apk #cybersecurity #malware #modeparano", "Have you ever installed an app from outside the store?",
 reel("modified-apps", "032", "Liftoff", "APK", [
  b(3.2, "FREE PREMIUM?", ["That modded app", "has been *changed*."]),
  b(3.6, "THE RISK", ["You don't know", "*who* edited it"], ["No reliable updates,", "possible malware."]),
  b(3.6, "DO THIS", ["Get it from the", "*official* store"], ["Or the publisher's", "own website."]),
  b(3.6, "CHECK", ["Keep *Play Protect*", "turned on"], ["Play Store, your profile icon,", "then Play Protect."])])))
P.append(("2027-02-26", "tiktok-5-settings", "TIKTOK", "tiktok-settings", "TikTok settings",
 "My guide with the 5 TikTok settings to check 🎵",
 "A video you post can be viewed, downloaded and reused by strangers.\n\nFive settings decide who sees you and who can message you. About five minutes.",
 "#tiktok #privacy #settings #onlinesafety #modeparano", "Public or private: how is your account set?",
 car("033", [cover("5 SETTINGS, 5 MINUTES", ["Who can *reuse*", "your TikToks?"], "Check these five settings."),
  piece("SETTING 1", ["*Private* or public"], "In your privacy settings. A private account lets you decide who sees your videos."),
  piece("SETTING 2", ["Lock your *messages*"], "Manage direct messages: you can choose not to receive message requests."),
  piece("SETTING 3", ["Comments, *Duet*, Stitch"], "Choose who can comment on your videos and who can reuse a clip of them."),
  piece("SETTING 4", ["Block *downloads*"], "Manage video downloads: stop others from saving your videos. It doesn't stop screenshots."),
  piece("SETTING 5", ["Show *less* about you"], "Check Suggested accounts, Activity Status, location and view history."),
  cta("TIKTOK", "and I'll DM you the TikTok settings guide.")])))
P.append(("2027-02-28", "gmail-or-proton-mail", "MAIL", "gmail-vs-proton-mail", "Gmail or Proton Mail",
 "My honest Gmail vs Proton Mail comparison ✉️ (I'm a Proton partner)",
 "Gmail or Proton Mail? It depends on what matters to you.\n\nMore free space on one side, no ads and zero-access encryption (according to Proton) on the other. I'm a Proton partner.",
 "#email #privacy #gmail #protonmail #modeparano", "Which one do you use today, and why?",
 car("034", [cover("HONEST COMPARISON", ["Gmail or", "*Proton Mail*?"], "Point by point, limits included.", "COMPARED"),
  piece("FREE SPACE", ["Gmail has *more*"], "Up to 15 GB shared with Drive and Photos, against 1 GB for mail on Proton's free plan."),
  piece("ADS", ["Proton shows *none*"], "Gmail's free inbox has ads. Google says it does not read your messages to choose them."),
  piece("ACCESS", ["Who holds the *key*?"], "Google keeps technical access to your inbox. Proton says it cannot read your messages."),
  piece("MY ADVICE", ["Start *free*"], "Use a Proton address for sensitive accounts first, and keep Gmail while you decide."),
  limits(["The free plan is small: 1 GB.", "End-to-end encryption only between Proton users or with a password.", "Lose password and recovery code: you may lose the inbox."]),
  cta("MAIL", "and I'll DM you the full comparison.", "Partnership")])))

for i, (date, slug, word, guide, title, dm, body, tags, question, spec) in enumerate(P):
    is_reel, is_exh = "beats" in spec, "indices" in spec
    job = f"{date}_0200_en-{slug}_ig"
    kind = "reel" if is_reel else ("exhibit" if is_exh else "carousel")
    d = SPECS / (f"{job}.{kind}.json")
    d.write_text(json.dumps(spec, ensure_ascii=False, indent=1))
    n = 1 if is_reel else (4 if is_exh else len(spec["slides"]))
    from datetime import date as D, timedelta
    ny = D.fromisoformat(date) - timedelta(days=1)
    partner = word == "MAIL"
    first = f"📌 {question} Tell me in the comments.\nThe free checklist is in my bio."
    j = {"network": "instagram", "account": "en", "type": "reel" if is_reel else "carousel",
         "publish_at": f"{date}T01:00:00Z",
         "paris": f"{date[8:]}/02 02:00 (= {ny.strftime('%a %d/%m')} 20:00 New York)",
         "caption": f"{body}\n\nComment {word} and I'll DM you the guide.\nThe free checklist is in my bio.\n.\n{tags}"}
    if is_reel: j["media_url"] = RAW + job + "/01.mp4"
    else: j["image_urls"] = [RAW + f"{job}/{k:02d}.jpg" for k in range(1, n + 1)]
    j.update(first_comment=first, flow_keyword=word, note="MP EN février.", via="worker")
    (STATS / f"publication/meta/jobs/{job}.json").write_text(json.dumps(j, ensure_ascii=False, indent=1))
    fid = 23 + i
    flow = {"id": f"en{fid}", "title": title, "keyword": word, "keywords": [], "active": True, "auto_link": "all",
            "active_since": "2027-01-02T00:00:00Z",
            "dm1": f"Hey! 👋 Thanks for the comment.\n\n{dm}\n\nThe link is just below 👇",
            "dm2": "Here's the guide, free. Questions? Reply here, I read everything 💚",
            "link_button": "Open the guide",
            "url": f"https://mode-parano.com/en/guides/{guide}/?utm_source=dmen{fid}"}
    (STATS / f"flows-dm/en/flows/{fid}-{guide}.json").write_text(json.dumps(flow, ensure_ascii=False, indent=2) + "\n")
print(len(P), "posts")
