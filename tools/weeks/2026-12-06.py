# Week of 2026-12-06 (posts Mon Dec 7 to Sat Dec 12). Bike cards at 12:40 pm Boise (19:40Z), tips at 6:40 pm (01:40Z next day).
# Bike cards: stock from bike_model_specs (oem_manual, market us or all, preset standard), Dialed from a real
# setup_versions baseline for that model-year (weight band, skill from rider_profiles, terrain and goals from context).
#   Mon 2023 Yamaha YZ450F    2023 Owner's Service Manual YZ450F, BHR-2819U-10                       180 lb fast sand
#   Tue 2025 KTM 300 XC       KTM Owner's Manual 2025 250 SX / 300 SX / 250 XC / 300 XC, 3240042en  200 lb fast singletrack
#   Wed 2023 GasGas MC 250F   GasGas Owner's Manual 2023 MC 250F / EX 250F, 3215097en               170 lb comfortable singletrack
#   Thu 2026 KTM 500 EXC-F    KTM Owner's Manual 2026 450 / 500 EXC-F family, 3240243en             225 lb comfortable dunes
#   Fri 2024 Husqvarna TE 300 Husqvarna owner's manual 2024 TE 250 / TE 300 / TE 300 Pro, 3402717en 180 lb fast singletrack
#   Sat 2024 Yamaha YZ250F    2024 Owner's Service Manual YZ250F, BMF-2819U-10                       180 lb fast hardpack
# Skipped: 2026 Beta RR Race 300 (manual counts fork rebound from fully open, no rider sag in the catalog),
# 2023 and 2026 Honda CRF250R and 2024 Honda CRF450R (no stock rows in the catalog).
FOOT = "Dialed Offroad 3.0  ·  App Store  ·  Google Play"
CLOSER = {"type": "closer", "head": "A STARTING POINT. YOU FINISH IT ON THE BIKE.",
          "sub": "Ride it, log how it felt, change one thing at a time.",
          "cta": "Drop your bike, year and weight below and I'll run yours.", "footer": FOOT}
BASE = {"post_to_ig": True, "post_to_fb": True, "fb_mode": "cover"}

WEEK = [
 # ---------------- Monday Dec 7 ----------------
 dict(BASE, **{
  "slug": "2026-12-07-yz450f-setup-sheet",
  "title": "Settings card: 2023 Yamaha YZ450F",
  "design": "sheet", "kind": "carousel", "scheduled_at": "2026-12-07T19:40:00Z",
  "caption": "2023 Yamaha YZ450F. About 180 lb, fast, sand moto, stability and jump support the goals. This is the baseline Dialed built, next to the standard settings from the 2023 YZ450F owner's service manual.\n\n"
             "Stock is 10 and 11 on the fork, 10 clicks and 1 turn on the shock, 13 on shock rebound, and 90 to 100 mm of sag. Dialed moved two things: fork compression 2 clicks in and shock low-speed 1 click in, to hold the bike up when the sand grabs it. Rebound and high-speed stay stock, sag at 97 mm.\n\n"
             "All counted out from fully closed. Starting points riders refine on the bike, one change at a time.\n\n"
             "Sand riders: what's the first clicker you move when the track gets deep?",
  "hashtags": "#yz450f #yamaha #sand #motocross #dialedoffroad",
  "story": "Quiz sticker: \"In deep sand, fork compression goes...\" In / Out / Leave it.",
  "slides": [
   {"type": "cover", "eyebrow": "DIALED BASELINE", "head": "2023 YAMAHA YZ450F", "sub": "about 180 lb  ·  fast  ·  sand moto", "footer": "Swipe for the numbers"},
   {"type": "table", "title": "STOCK VS DIALED", "sub": "2023 Yamaha YZ450F  ·  about 180 lb  ·  fast  ·  sand moto",
    "rows": [("Fork compression", "10", "8"), ("Fork rebound", "11", "11"), ("Shock low-speed comp", "10", "9"),
             ("Shock high-speed comp", "1 turn", "1 turn"), ("Shock rebound", "13", "13"), ("Riding sag", "90 to 100 mm", "97 mm"),
             ("Springs, fork / shock", "5.0 / 58 N/mm", "stock")],
    "note": "Clicks counted out from fully closed. Stock figures from the 2023 YZ450F owner's service manual."},
   {"type": "points", "title": "WHAT MOVED",
    "items": [("Fork comp, 2 clicks in", "Holds the front up in deep sand."),
              ("Shock low-speed, 1 click in", "Less squat when the sand grabs the rear."),
              ("Rebound and high-speed stay stock", "Not every click has to move."),
              ("Sag at 97 mm", "Inside Yamaha's 90 to 100 window.")]},
   CLOSER],
  "sheet_title": "2023 YZ450F",
  "sheet_sub": "Yamaha  ·  about 180 lb  ·  fast  ·  sand moto",
  "tiles": [("FORK COMP", "8", "stock 10", "2 clicks in"), ("FORK REBOUND", "11", "stock 11", None),
            ("SHOCK LOW-SPEED", "9", "stock 10", "1 click in"), ("SHOCK HIGH-SPEED", "1", "turn  ·  stock 1", None),
            ("SHOCK REBOUND", "13", "stock 13", None), ("SHOCK SPRING", "58", "N/mm  ·  manual standard", None)],
  "sag_value": "97 mm",
  "sag_note": "manual says 90 to 100 mm  ·  2023 Yamaha manual",
 }),
 dict(BASE, **{
  "slug": "2026-12-07-front-end-cheat-sheet",
  "title": "Carousel: the front end cheat sheet",
  "design": "paper_list", "kind": "carousel", "scheduled_at": "2026-12-08T01:40:00Z",
  "caption": "Six things the front of your bike does wrong and the clicker to start with for each. The rear end sheet got saved, so here's the other half.\n\n"
             "Starting points, not laws: set sag first, one change at a time, two clicks max, counted out from fully closed, and write down how it felt.\n\n"
             "Which one is your fork doing right now?",
  "hashtags": "#forksetup #suspensionsetup #motocross #enduro #dialedoffroad",
  "story": "Share the cover with \"Save this for the next ride\" and a poll: \"Front dives or front deflects?\"",
  "slides": [
   {"type": "cover", "eyebrow": "CHEAT SHEET", "head": "YOUR FRONT END, SYMPTOM BY SYMPTOM", "sub": "Save this for the next ride.", "footer": "In = more damping. Out = less. One change at a time."},
   {"type": "symptom", "head": "DIVES HARD UNDER BRAKING", "fix": "Fork compression: 1 to 2 clicks in.", "why": "Check sag first. A rear that sits too high throws weight onto the fork."},
   {"type": "symptom", "head": "HARSH ON SMALL CHOP AND ROOTS", "fix": "Fork compression: 1 to 2 clicks out.", "why": "It can't move fast enough on small hits, so your hands take them."},
   {"type": "symptom", "head": "PACKS DOWN IN BRAKING BUMPS", "fix": "Fork rebound: 1 to 2 clicks out (quicker).", "why": "It can't come back between hits, so each one starts lower and harsher."},
   {"type": "symptom", "head": "LOOSE AND DEFLECTS IN CHOP", "fix": "Fork rebound: 1 to 2 clicks in (slower).", "why": "Rebound that's too fast springs the front back at you."},
   {"type": "symptom", "head": "BOTTOMS ON BIG LANDINGS", "fix": "Fork compression: 1 to 2 clicks in.", "why": "If it bottoms on every landing, check fork air or the spring before clickers."},
   {"type": "symptom", "head": "PUSHES WIDE IN FLAT TURNS", "fix": "Riding sag: try 2 to 3 mm less.", "why": "A slightly higher rear puts more weight on the front tire."},
   {"type": "closer", "head": "ONE CHANGE AT A TIME. WRITE IT DOWN.", "sub": "Dialed logs every click you turn, counted out from fully closed, so you always know where you started.", "footer": FOOT}],
 }),
 # ---------------- Tuesday Dec 8 ----------------
 dict(BASE, **{
  "slug": "2026-12-08-300xc-split",
  "title": "Settings card: 2025 KTM 300 XC",
  "design": "split", "kind": "carousel", "scheduled_at": "2026-12-08T19:40:00Z",
  "caption": "2025 KTM 300 XC. About 200 lb, fast, singletrack, stability and grip the goals. Left is stock from KTM's 2025 owner's manual for the 250 SX, 300 SX, 250 XC and 300 XC, right is the baseline Dialed built for that rider.\n\n"
             "Fork comp 12 to 10, fork rebound stays at 18. Shock low-speed 15 to 14, high-speed stays at 1 1/2 turns, rebound stays at 15. Sag at the manual's 105 mm. A heavier rider at pace gets a little more hold up front and a rear that squats less on the gas.\n\n"
             "All counted out from fully closed. Starting points riders refine on the bike, one change at a time.\n\n"
             "XC riders: is your fork too soft or too harsh on the trail?",
  "hashtags": "#ktm #300xc #twostroke #singletrack #dialedoffroad",
  "story": "Poll on the split: \"Your 300 XC fork on the trail: too soft or too harsh?\"",
  "slides": [
   {"type": "hot", "head": "2025 KTM 300 XC. SINGLETRACK, ABOUT 200 LB.", "sub": ""},
   {"type": "points", "title": "WHAT MOVED",
    "items": [("Fork comp, 2 clicks in", "More hold for a heavier rider at pace."),
              ("Shock low-speed, 1 click in", "Keeps the rear up on the gas."),
              ("Rebound and high-speed stay stock", "Not every click has to move."),
              ("Sag at the manual's 105 mm", "Set it first, then click.")]},
   CLOSER],
  "split": {"left": "STOCK", "left_lines": ["Fork comp 12", "Fork reb 18", "Shock low 15", "High-speed 1 1/2", "Shock reb 15", "Sag 105 mm"],
            "right": "DIALED", "right_lines": ["Fork comp 10", "Fork reb 18", "Shock low 14", "High-speed 1 1/2", "Shock reb 15", "Sag 105 mm"]},
 }),
 dict(BASE, **{
  "slug": "2026-12-08-in-or-out",
  "title": "Carousel: in or out, what each direction does",
  "design": "dials", "kind": "carousel", "scheduled_at": "2026-12-09T01:40:00Z",
  "caption": "The question that keeps coming up: which way is in, and what does it do? In is clockwise, toward fully closed, and it means more damping on every clicker. On rebound that means a slower return, not a bouncier one.\n\n"
             "Here's every adjuster in one place, plus preload, which isn't a clicker but comes first. Count each one out from fully closed and change one at a time.\n\n"
             "Which clicker have you been turning the wrong way?",
  "hashtags": "#clickers #suspension101 #dirtbikes #motocross #dialedoffroad",
  "story": "Quiz sticker: \"Rebound in makes the fork...\" Come back slower / Bouncier / Stiffer.",
  "slides": [
   {"type": "cover", "eyebrow": "SUSPENSION 101", "head": "IN OR OUT? WHAT EACH DIRECTION DOES", "footer": "Swipe"},
   {"type": "point", "tag": "FORK  ·  COMPRESSION", "head": "IN HOLDS THE FRONT UP.", "body": "Less dive on the brakes and jump faces. Out is plusher over chatter but dives more."},
   {"type": "point", "tag": "FORK  ·  REBOUND", "head": "IN SLOWS THE RETURN.", "body": "In and the fork comes back slower and calmer. Out and it comes back quicker. In does not make it bouncier."},
   {"type": "point", "tag": "SHOCK  ·  LOW-SPEED", "head": "IN MEANS LESS SQUAT.", "body": "In holds the rear up on the gas and in G-outs. Out lets it sit down and find grip."},
   {"type": "point", "tag": "SHOCK  ·  HIGH-SPEED", "head": "IN FIRMS UP THE BIG HITS.", "body": "Set in turns, not clicks. A quarter turn in is a real change on landings and square edges."},
   {"type": "point", "tag": "SHOCK  ·  REBOUND", "head": "IN CALMS A KICKING REAR.", "body": "In slows the shock's return, so it kicks less. Too far in and it packs down, so come back out."},
   {"type": "point", "tag": "NOT A CLICKER", "head": "PRELOAD: TIGHTER MEANS LESS SAG.", "body": "Tightening the spring rings raises the rear and lowers sag. Set it before any clicker."},
   {"type": "closer", "head": "IN IS CLOCKWISE. COUNT FROM CLOSED.", "sub": "Dialed shows which adjuster, which way and how far, so you never guess the direction.", "footer": FOOT}],
 }),
 # ---------------- Wednesday Dec 9 ----------------
 dict(BASE, **{
  "slug": "2026-12-09-mc250f-setup-sheet",
  "title": "Settings card: 2023 GasGas MC 250F",
  "design": "sheet", "kind": "carousel", "scheduled_at": "2026-12-09T19:40:00Z",
  "caption": "2023 GasGas MC 250F. About 170 lb, comfortable pace, singletrack, stability and comfort the goals. A motocross bike on the trail. This is the baseline Dialed built, next to the standard settings from GasGas's 2023 owner's manual for the MC 250F and EX 250F.\n\n"
             "Stock is 12 and 12 on the fork, 15 clicks and 1 1/2 turns on the shock, 15 on shock rebound, 105 mm of riding sag. Dialed moved two things: fork compression 2 clicks out and shock low-speed 1 click out, so a track bike settles into roots and rocks. Fork air: set it from the manual for your weight.\n\n"
             "All counted out from fully closed. Starting points riders refine on the bike, one change at a time.\n\n"
             "Anyone else riding an MX bike on singletrack?",
  "hashtags": "#gasgas #mc250f #singletrack #suspension #dialedoffroad",
  "story": "Poll: \"MX bike on the trail?\" Yes / No / Thinking about it.",
  "slides": [
   {"type": "cover", "eyebrow": "DIALED BASELINE", "head": "2023 GASGAS MC 250F", "sub": "about 170 lb  ·  comfortable  ·  singletrack", "footer": "Swipe for the numbers"},
   {"type": "table", "title": "STOCK VS DIALED", "sub": "2023 GasGas MC 250F  ·  about 170 lb  ·  comfortable  ·  singletrack",
    "rows": [("Fork compression", "12", "14"), ("Fork rebound", "12", "12"), ("Shock low-speed comp", "15", "16"),
             ("Shock high-speed comp", "1 1/2 turns", "1 1/2 turns"), ("Shock rebound", "15", "15"), ("Riding sag", "105 mm", "105 mm"),
             ("Shock spring, 75 to 85 kg", "42 N/mm", "manual's row")],
    "note": "Clicks counted out from fully closed. Stock figures from the 2023 GasGas MC 250F owner's manual."},
   {"type": "points", "title": "WHAT MOVED",
    "items": [("Fork comp, 2 clicks out", "A softer front for roots and rocks."),
              ("Shock low-speed, 1 click out", "Lets the rear settle in for grip."),
              ("Fork air from the manual", "Set it for your weight first."),
              ("Sag at the manual's 105 mm", "Set it before any click.")]},
   CLOSER],
  "sheet_title": "2023 MC 250F",
  "sheet_sub": "GasGas  ·  about 170 lb  ·  comfortable  ·  singletrack",
  "tiles": [("FORK COMP", "14", "stock 12", "2 clicks out"), ("FORK REBOUND", "12", "stock 12", None),
            ("SHOCK LOW-SPEED", "16", "stock 15", "1 click out"), ("SHOCK HIGH-SPEED", "1 1/2", "turns  ·  stock 1 1/2", None),
            ("SHOCK REBOUND", "15", "stock 15", None), ("SHOCK SPRING", "42", "N/mm  ·  manual, 75 to 85 kg", None)],
  "sag_value": "105 mm",
  "sag_note": "manual says 105 mm  ·  2023 GasGas manual",
 }),
 dict(BASE, **{
  "slug": "2026-12-09-used-bike-truths",
  "title": "Carousel: 5 truths about a used bike's suspension",
  "design": "blue_list", "kind": "carousel", "scheduled_at": "2026-12-10T01:40:00Z",
  "caption": "Bought a used bike this winter? The suspension came with someone else's settings, and maybe someone else's springs and valving too.\n\n"
             "Count every clicker out from fully closed before you touch it, check sag against your manual, and look for oil on the fork tubes. Then start from a baseline and change one thing at a time.\n\n"
             "What's the first thing you check on a used bike?",
  "hashtags": "#usedbike #dirtbikes #suspension #motocross #dialedoffroad",
  "story": "Poll: \"Your bike: bought new or used?\"",
  "slides": [
   {"type": "cover", "eyebrow": "BUYING USED", "head": "5 TRUTHS ABOUT A USED BIKE'S SUSPENSION", "sub": "Read this before you ride it hard.", "footer": "Swipe"},
   {"type": "point", "num": "01", "head": "THE CLICKERS ARE SET FOR THE LAST OWNER.", "body": "Their weight, their track, their pace. Count every adjuster out from fully closed and write it down first."},
   {"type": "point", "num": "02", "head": "NOBODY TOLD YOU WHAT'S INSIDE.", "body": "It could be stock, resprung or revalved. Ask the seller, and look for a shop sticker on the fork or shock."},
   {"type": "point", "num": "03", "head": "CHECK SAG BEFORE YOU BLAME THE CLICKERS.", "body": "The last owner may have moved the preload. Measure it against your manual's number."},
   {"type": "point", "num": "04", "head": "OIL ON THE TUBES IS NOT A TUNING PROBLEM.", "body": "A wet fork tube or shock body means seals and a service, not a clicker change."},
   {"type": "point", "num": "05", "head": "START FROM A REFERENCE, THEN MAKE IT YOURS.", "body": "If it's stock, the manual's standard clickers are your reference. Ride it, then change one thing at a time."},
   {"type": "closer", "head": "DIALED GIVES IT A FRESH BASELINE.", "sub": "Add the bike, tell it stock, resprung or revalved, and get a starting point for your weight.", "footer": FOOT}],
 }),
 # ---------------- Thursday Dec 10 ----------------
 dict(BASE, **{
  "slug": "2026-12-10-500excf-split",
  "title": "Settings card: 2026 KTM 500 EXC-F",
  "design": "split", "kind": "carousel", "scheduled_at": "2026-12-10T19:40:00Z",
  "caption": "2026 KTM 500 EXC-F. About 225 lb, comfortable pace, dunes, stability and comfort the goals. Left is stock from KTM's 2026 owner's manual for the 450 and 500 EXC-F family, right is the baseline Dialed built for that rider.\n\n"
             "Fork comp 15 to 12, fork rebound stays at 17. Shock low-speed 15 to 13, high-speed stays at 2 turns, rebound stays at 15. Sag at the manual's 110 mm. A heavy rider in soft sand gets more hold at both ends. One more thing: the manual's shock spring table tops out at 95 kg, so riders above about 209 lb should look at the spring too.\n\n"
             "All counted out from fully closed. Starting points riders refine on the bike, one change at a time.\n\n"
             "Dune riders: what's your big bore running?",
  "hashtags": "#ktm #500excf #dunes #enduro #dialedoffroad",
  "story": "Question box: \"Your favorite dunes and the bike you ride them on.\"",
  "slides": [
   {"type": "hot", "head": "2026 KTM 500 EXC-F. DUNES, ABOUT 225 LB.", "sub": ""},
   {"type": "points", "title": "WHAT MOVED",
    "items": [("Fork comp, 3 clicks in", "Holds the front up in soft sand."),
              ("Shock low-speed, 2 clicks in", "Less squat in the bowls."),
              ("Rebound and high-speed stay stock", "Not every click has to move."),
              ("Over about 209 lb? Check the spring", "The manual's table stops at 95 kg.")]},
   CLOSER],
  "split": {"left": "STOCK", "left_lines": ["Fork comp 15", "Fork reb 17", "Shock low 15", "High-speed 2", "Shock reb 15", "Sag 110 mm"],
            "right": "DIALED", "right_lines": ["Fork comp 12", "Fork reb 17", "Shock low 13", "High-speed 2", "Shock reb 15", "Sag 110 mm"]},
 }),
 dict(BASE, **{
  "slug": "2026-12-10-dialed-score",
  "title": "App screens: how close to dialed",
  "design": "screens", "kind": "carousel", "scheduled_at": "2026-12-11T01:40:00Z",
  "big": "%", "sticker": "HOW CLOSE", "footer": FOOT,
  "frames": [("EVERY BIKE.", "ONE SCORE.", "Each bike in your garage shows how close its setup is to dialed.", 6),
             ("TELL IT WHAT", "THE BIKE DID.", "Better, same or worse, then tap what you felt. One tap after the moto.", 2),
             ("ONE CHANGE.", "CLICK BY CLICK.", "Which clicker, how many clicks and which way, counted out from fully closed.", 3),
             ("CLOSER", "EVERY MOTO.", "Every change you turn is tracked, and the score moves as the bike gets closer.", 4)],
  "caption": "Every bike in your Dialed garage carries a score for how close its setup is. Ride a moto, tap what the bike did, make one change, and watch it move.\n\n"
             "It's not a grade on you. It's a way to see that the last few changes are taking the bike somewhere. Starting points you refine on the bike, one change at a time, counted out from fully closed.\n\n"
             "Link in bio. How close to dialed is your bike right now?",
  "hashtags": "#suspensionsetup #clickers #motocross #enduro #dialedoffroad",
  "story": "Slider sticker on slide 01: \"How dialed is your bike?\"",
  "slides": [],
 }),
 # ---------------- Friday Dec 11 ----------------
 dict(BASE, **{
  "slug": "2026-12-11-te300-setup-sheet",
  "title": "Settings card: 2024 Husqvarna TE 300",
  "design": "sheet", "kind": "carousel", "scheduled_at": "2026-12-11T19:40:00Z",
  "caption": "2024 Husqvarna TE 300. About 180 lb, fast, singletrack, stability and grip the goals. This is the baseline Dialed built, next to the standard settings from Husqvarna's 2024 owner's manual for the TE 250, TE 300 and TE 300 Pro.\n\n"
             "Stock is 15 and 17 on the fork, 15 clicks and 2 turns on the shock, 15 on shock rebound, 110 mm of riding sag. Dialed moved two things: fork compression 2 clicks in and shock low-speed 1 click in, for a fast rider who wants the bike to hold its line. Rebound, high-speed and sag stay stock.\n\n"
             "All counted out from fully closed. Starting points riders refine on the bike, one change at a time.\n\n"
             "TE riders: what did you change first?",
  "hashtags": "#husqvarna #te300 #twostroke #singletrack #dialedoffroad",
  "story": "Quiz sticker: \"Stock fork compression on a 2024 TE 300?\" 12 / 15 / 18.",
  "slides": [
   {"type": "cover", "eyebrow": "DIALED BASELINE", "head": "2024 HUSQVARNA TE 300", "sub": "about 180 lb  ·  fast  ·  singletrack", "footer": "Swipe for the numbers"},
   {"type": "table", "title": "STOCK VS DIALED", "sub": "2024 Husqvarna TE 300  ·  about 180 lb  ·  fast  ·  singletrack",
    "rows": [("Fork compression", "15", "13"), ("Fork rebound", "17", "17"), ("Shock low-speed comp", "15", "14"),
             ("Shock high-speed comp", "2 turns", "2 turns"), ("Shock rebound", "15", "15"), ("Riding sag", "110 mm", "110 mm"),
             ("Shock spring, 75 to 85 kg", "45 N/mm", "manual's row")],
    "note": "Clicks counted out from fully closed. Stock figures from the 2024 Husqvarna TE 300 owner's manual."},
   {"type": "points", "title": "WHAT MOVED",
    "items": [("Fork comp, 2 clicks in", "More hold for a fast rider."),
              ("Shock low-speed, 1 click in", "Keeps the rear up on the gas."),
              ("Rebound and high-speed stay stock", "Not every click has to move."),
              ("Sag at the manual's 110 mm", "Set it first, then click.")]},
   CLOSER],
  "sheet_title": "2024 TE 300",
  "sheet_sub": "Husqvarna  ·  about 180 lb  ·  fast  ·  singletrack",
  "tiles": [("FORK COMP", "13", "stock 15", "2 clicks in"), ("FORK REBOUND", "17", "stock 17", None),
            ("SHOCK LOW-SPEED", "14", "stock 15", "1 click in"), ("SHOCK HIGH-SPEED", "2", "turns  ·  stock 2", None),
            ("SHOCK REBOUND", "15", "stock 15", None), ("SHOCK SPRING", "45", "N/mm  ·  manual, 75 to 85 kg", None)],
  "sag_value": "110 mm",
  "sag_note": "manual says 110 mm  ·  2024 Husqvarna manual",
 }),
 dict(BASE, **{
  "slug": "2026-12-11-corners-cheat-sheet",
  "title": "Carousel: the corners cheat sheet",
  "design": "paper_list", "kind": "carousel", "scheduled_at": "2026-12-12T01:40:00Z",
  "caption": "Corners are where a setup shows up first. Six things the bike does in a turn and the adjustment to start with for each.\n\n"
             "Starting points, not laws: set sag first, one change at a time, two clicks max, counted out from fully closed, and write down how it felt.\n\n"
             "Which part of the corner gives you the most trouble: entry, middle or exit?",
  "hashtags": "#cornering #suspensionsetup #motocross #dirtbikes #dialedoffroad",
  "story": "Poll: \"Where do you lose the most time?\" Corner entry / Middle / Exit.",
  "slides": [
   {"type": "cover", "eyebrow": "CHEAT SHEET", "head": "CORNERS, SYMPTOM BY SYMPTOM", "sub": "Save this for the next ride.", "footer": "In = more damping. Out = less. One change at a time."},
   {"type": "symptom", "head": "FRONT DIVES AND TUCKS ON ENTRY", "fix": "Fork compression: 1 to 2 clicks in.", "why": "The front blows through its travel when you brake into the turn."},
   {"type": "symptom", "head": "FRONT WON'T SETTLE INTO THE TURN", "fix": "Fork compression: 1 to 2 clicks out.", "why": "A front that won't compress rides high and won't bite. Check sag too."},
   {"type": "symptom", "head": "FRONT PUSHES WIDE IN FLAT TURNS", "fix": "Riding sag: try 2 to 3 mm less.", "why": "A slightly higher rear puts more weight on the front tire."},
   {"type": "symptom", "head": "REAR SQUATS AND WALLOWS ON EXIT", "fix": "Shock low-speed: 1 to 2 clicks in.", "why": "Low-speed handles rider-driven movement like squat. Check sag first."},
   {"type": "symptom", "head": "NO REAR GRIP ON SLICK EXITS", "fix": "Shock low-speed: 1 to 2 clicks out.", "why": "A softer rear sits down and lets the tire hook up. Check tire pressure too."},
   {"type": "symptom", "head": "REAR KICKS OVER EXIT BUMPS", "fix": "Shock rebound: 1 to 2 clicks in (slower).", "why": "It comes back too fast and unloads the rear tire."},
   {"type": "closer", "head": "ONE CHANGE AT A TIME. WRITE IT DOWN.", "sub": "Dialed logs every click you turn, counted out from fully closed, so you always know where you started.", "footer": FOOT}],
 }),
 # ---------------- Saturday Dec 12 ----------------
 dict(BASE, **{
  "slug": "2026-12-12-yz250f-split",
  "title": "Settings card: 2024 Yamaha YZ250F",
  "design": "split", "kind": "carousel", "scheduled_at": "2026-12-12T19:40:00Z",
  "caption": "2024 Yamaha YZ250F. About 180 lb, fast, hardpack moto, stability and jump support the goals. Left is stock from the 2024 YZ250F owner's service manual, right is the baseline Dialed built for that rider.\n\n"
             "Fork comp 10 to 8, fork rebound stays at 7. Shock low-speed 10 to 9, high-speed stays at 1 1/4 turns, rebound stays at 10. Sag 100 mm, the top of Yamaha's 90 to 100 window. More hold on jump faces and landings, and small moves everywhere else.\n\n"
             "All counted out from fully closed. Starting points riders refine on the bike, one change at a time.\n\n"
             "YZ250F riders: what's your fork compression on hardpack?",
  "hashtags": "#yz250f #yamaha #motocross #hardpack #dialedoffroad",
  "story": "Poll on the split: \"Hardpack: more fork compression or less?\"",
  "slides": [
   {"type": "hot", "head": "2024 YAMAHA YZ250F. ABOUT 180 LB ON HARDPACK.", "sub": ""},
   {"type": "points", "title": "WHAT MOVED",
    "items": [("Fork comp, 2 clicks in", "More hold on jump faces and landings."),
              ("Shock low-speed, 1 click in", "Less squat off the jump face."),
              ("Rebound and high-speed stay stock", "Not every click has to move."),
              ("Sag at 100 mm", "The top of Yamaha's 90 to 100 window.")]},
   CLOSER],
  "split": {"left": "STOCK", "left_lines": ["Fork comp 10", "Fork reb 7", "Shock low 10", "High-speed 1 1/4", "Shock reb 10", "Sag 90 to 100"],
            "right": "DIALED", "right_lines": ["Fork comp 8", "Fork reb 7", "Shock low 9", "High-speed 1 1/4", "Shock reb 10", "Sag 100 mm"]},
 }),
 dict(BASE, **{
  "slug": "2026-12-12-setup-request-answer",
  "title": "Comment answer: what we need to run your setup",
  "design": "classic", "kind": "carousel", "scheduled_at": "2026-12-13T01:40:00Z",
  "caption": "Most of the comments this week were setup requests, and we read every one. The ones that are hard to answer are missing a year, a weight or where you ride.\n\n"
             "Drop make, model and year, your weight, where you ride, and whether the suspension is stock, resprung or revalved. That's what a starting point is built from. Then you refine it on the bike, one change at a time, counted out from fully closed.\n\n"
             "What's your bike, year and weight?",
  "hashtags": "#suspensionsetup #dirtbikes #motocross #enduro #dialedoffroad",
  "story": "Question box: \"Bike, year, weight, where you ride.\" Answer a few in stories.",
  "slides": [
   {"type": "hot", "head": "WANT YOUR SETUP? DROP 4 THINGS.", "sub": "Most comments this week asked for a setup. The ones missing a year or a weight are the hardest to answer."},
   {"type": "points", "title": "WHAT WE NEED",
    "items": [("Make, model and year", "Clickers and springs change by year."),
              ("Your weight", "A rough number is fine: about 180 lb."),
              ("Where you ride", "Hardpack, sand, singletrack, rocks."),
              ("Stock, resprung or revalved", "A revalve changes what each click does.")]},
   {"type": "closer", "head": "THEN FINISH IT ON THE BIKE.", "sub": "Ride it, log how it felt, change one thing at a time.",
    "cta": "Drop your bike, year and weight below.", "footer": FOOT}],
 }),
]
