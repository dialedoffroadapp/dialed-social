# Week of 2026-11-29 (posts Mon Nov 30 to Sat Dec 5). Bike cards at 12:40 pm Boise (19:40Z), tips at 6:40 pm (01:40Z next day).
# Bike cards: stock from bike_model_specs (oem_manual, market us or all, preset standard), Dialed from a real
# setup_versions baseline for that model-year (weight band, skill from rider_profiles, terrain and goals from context).
#   Mon 2025 GasGas EX 250   Owner's Manual 2025 MC 250, MC 300, EX 250, EX 300 (US)    175 lb comfortable singletrack
#   Tue 2026 Yamaha YZ250FX  2026 Owner's Service Manual YZ250FX, DP3-2819U-10          210 lb fast singletrack
#   Wed 2023 Husqvarna FC 350 Husqvarna owner's manual 2023 FC 350 / FX 350, 3402632en  195 lb comfortable singletrack
#   Thu 2021 Yamaha YZ450F   2021 Owner's Service Manual YZ450F, B2W-2819U-11           175 lb comfortable hardpack
#   Fri 2026 KTM 300 EXC     KTM owner's manual 2026 250 XC-W / 300 EXC family, 3240239en 205 lb comfortable hard enduro
#   Sat 2022 Kawasaki KX450  Owner's Manual 2022 KX450J/K, 99803-0216                   140 lb learning loam
FOOT = "Dialed Offroad 3.0  ·  App Store  ·  Google Play"
CLOSER = {"type": "closer", "head": "A STARTING POINT. YOU FINISH IT ON THE BIKE.",
          "sub": "Ride it, log how it felt, change one thing at a time.",
          "cta": "Drop your bike, year and weight below and I'll run yours.", "footer": FOOT}
BASE = {"post_to_ig": True, "post_to_fb": True, "fb_mode": "cover"}

WEEK = [
 # ---------------- Monday Nov 30 ----------------
 dict(BASE, **{
  "slug": "2026-11-30-ex250-setup-sheet",
  "title": "Settings card: 2025 GasGas EX 250",
  "design": "sheet", "kind": "carousel", "scheduled_at": "2026-11-30T19:40:00Z",
  "caption": "2025 GasGas EX 250. About 175 lb, comfortable pace, singletrack, stability and grip the goals. This is the baseline Dialed built, next to the standard settings from GasGas's 2025 owner's manual for the MC and EX 250 and 300.\n\n"
             "Stock is 12 and 18 on the fork, 15 clicks and 1 1/2 turns on the shock, 15 on shock rebound, 100 mm of rider sag. Dialed moved two things: fork compression 2 clicks out, shock low-speed 1 click out. Everything else stays stock. A softer front for roots and rocks and a rear that settles in for grip.\n\n"
             "All counted out from fully closed. Starting points riders refine on the bike, one change at a time.\n\n"
             "EX riders: what was the first clicker you moved?",
  "hashtags": "#gasgas #ex250 #singletrack #twostroke #dialedoffroad",
  "story": "Quiz sticker: \"Stock fork compression on a 2025 EX 250?\" 10 / 12 / 15.",
  "slides": [
   {"type": "cover", "eyebrow": "DIALED BASELINE", "head": "2025 GASGAS EX 250", "sub": "about 175 lb  ·  comfortable  ·  singletrack", "footer": "Swipe for the numbers"},
   {"type": "table", "title": "STOCK VS DIALED", "sub": "2025 GasGas EX 250  ·  about 175 lb  ·  comfortable  ·  singletrack",
    "rows": [("Fork compression", "12", "10"), ("Fork rebound", "18", "18"), ("Shock low-speed comp", "15", "14"),
             ("Shock high-speed comp", "1 1/2 turns", "1 1/2 turns"), ("Shock rebound", "15", "15"), ("Rider sag", "100 mm", "100 mm"),
             ("Shock spring, 75 to 85 kg", "45 N/mm", "manual's row")],
    "note": "Clicks counted out from fully closed. Stock figures from the 2025 GasGas EX 250 owner's manual."},
   {"type": "points", "title": "WHAT MOVED",
    "items": [("Fork comp, 2 clicks out", "A softer front follows roots and rocks."),
              ("Shock low-speed, 1 click out", "Lets the rear settle in and find grip."),
              ("Rebound and high-speed stay stock", "Not every click has to move."),
              ("Sag at the manual's 100 mm", "Set it before any click.")]},
   CLOSER],
  "sheet_title": "2025 EX 250",
  "sheet_sub": "GasGas  ·  about 175 lb  ·  comfortable  ·  singletrack",
  "tiles": [("FORK COMP", "10", "stock 12", "2 clicks out"), ("FORK REBOUND", "18", "stock 18", None),
            ("SHOCK LOW-SPEED", "14", "stock 15", "1 click out"), ("SHOCK HIGH-SPEED", "1 1/2", "turns  ·  stock 1 1/2", None),
            ("SHOCK REBOUND", "15", "stock 15", None), ("SHOCK SPRING", "45", "N/mm  ·  manual, 75 to 85 kg", None)],
  "sag_value": "100 mm",
  "sag_note": "manual says 100 mm  ·  2025 GasGas manual",
 }),
 dict(BASE, **{
  "slug": "2026-11-30-rear-end-cheat-sheet",
  "title": "Carousel: the rear end cheat sheet",
  "design": "paper_list", "kind": "carousel", "scheduled_at": "2026-12-01T01:40:00Z",
  "caption": "Six things the rear of your bike does wrong and the clicker to start with for each. Starting points, not laws: one change at a time, two clicks max, and write down how it felt.\n\n"
             "Save it for the next ride and check sag before you touch any of it.\n\n"
             "Which one is your bike doing right now?",
  "hashtags": "#shocksetup #suspensionsetup #motocross #enduro #dialedoffroad",
  "story": "Share the cover with \"Save this for the next ride\" and a poll: \"Rear kicks or rear packs?\"",
  "slides": [
   {"type": "cover", "eyebrow": "CHEAT SHEET", "head": "YOUR REAR END, SYMPTOM BY SYMPTOM", "sub": "Save this for the next ride.", "footer": "In = more damping. Out = less. One change at a time."},
   {"type": "symptom", "head": "REAR KICKS ON BRAKING BUMPS", "fix": "Shock rebound: 1 to 2 clicks in (slower).", "why": "The shock comes back too fast and bucks the rear up."},
   {"type": "symptom", "head": "REAR FEELS DEAD AND HARSH IN CHOP", "fix": "Shock rebound: 1 to 2 clicks out (quicker).", "why": "It can't recover between hits, so each one starts lower in the stroke."},
   {"type": "symptom", "head": "REAR SQUATS ON THE GAS", "fix": "Shock low-speed: 1 to 2 clicks in.", "why": "Check sag first. Too much sag lets the rear sit down early."},
   {"type": "symptom", "head": "NO REAR GRIP ON SLICK CORNER EXITS", "fix": "Shock low-speed: 1 to 2 clicks out.", "why": "A softer rear sits down and lets the tire hook up. Check tire pressure too."},
   {"type": "symptom", "head": "BOTTOMS ON BIG LANDINGS", "fix": "Shock high-speed: 1/4 turn in.", "why": "If it bottoms on every landing, check sag and the spring before clickers."},
   {"type": "symptom", "head": "HARSH ON SQUARE EDGES", "fix": "Shock high-speed: 1/4 turn out.", "why": "High-speed handles sharp, fast hits. It's a strong adjuster, so keep moves small."},
   {"type": "closer", "head": "ONE CHANGE AT A TIME. WRITE IT DOWN.", "sub": "Dialed logs every click you turn, counted out from fully closed, so you always know where you started.", "footer": FOOT}],
 }),
 # ---------------- Tuesday Dec 1 ----------------
 dict(BASE, **{
  "slug": "2026-12-01-yz250fx-split",
  "title": "Settings card: 2026 Yamaha YZ250FX",
  "design": "split", "kind": "carousel", "scheduled_at": "2026-12-01T19:40:00Z",
  "caption": "2026 Yamaha YZ250FX. About 210 lb, fast, singletrack, stability and grip the goals. Left is stock from the 2026 YZ250FX owner's service manual, right is the baseline Dialed built for that rider.\n\n"
             "Fork comp 7 to 13, fork rebound 7 to 12. Shock low-speed 10 to 11, high-speed 1 5/8 turns to 1 1/2, rebound 10 to 14. Sag 100 mm, the top of Yamaha's 90 to 100 window. A softer, quicker front and a rear that recovers between roots. Six clicks is a big move: if the front starts to dive, come back toward stock two at a time.\n\n"
             "All counted out from fully closed. Starting points riders refine on the bike, one change at a time.\n\n"
             "FX riders: how far off stock is your fork?",
  "hashtags": "#yz250fx #yamaha #singletrack #enduro #dialedoffroad",
  "story": "Poll on the split: \"Ever moved a clicker more than 4 clicks?\" Yes / Never.",
  "slides": [
   {"type": "hot", "head": "2026 YAMAHA YZ250FX. SINGLETRACK, ABOUT 210 LB.", "sub": ""},
   {"type": "points", "title": "WHAT MOVED",
    "items": [("Fork comp 6 out, rebound 5 out", "A softer, quicker front for roots and rocks."),
              ("Shock rebound, 4 clicks out", "The rear recovers between hits."),
              ("Low-speed 1 out, high-speed 1/8 in", "Small moves at the back."),
              ("Big moves: test two at a time", "If the front dives, come back toward stock.")]},
   CLOSER],
  "split": {"left": "STOCK", "left_lines": ["Fork comp 7", "Fork reb 7", "Shock low 10", "High-speed 1 5/8", "Shock reb 10", "Sag 90 to 100"],
            "right": "DIALED", "right_lines": ["Fork comp 13", "Fork reb 12", "Shock low 11", "High-speed 1 1/2", "Shock reb 14", "Sag 100 mm"]},
 }),
 dict(BASE, **{
  "slug": "2026-12-01-service-truths",
  "title": "Carousel: 5 suspension service truths",
  "design": "blue_list", "kind": "carousel", "scheduled_at": "2026-12-02T01:40:00Z",
  "caption": "Off season is service season. Five things to know before your fork and shock go in, so you get your bike back feeling like your bike.\n\n"
             "Count every clicker out from fully closed before it goes, re-check sag when it comes back, and ride your baseline before you change anything. One change at a time after that.\n\n"
             "When was your last suspension service?",
  "hashtags": "#suspensionservice #offseason #dirtbikes #motocross #dialedoffroad",
  "story": "Poll: \"When did you last service your fork?\" This year / Last year / Never.",
  "slides": [
   {"type": "cover", "eyebrow": "OFF SEASON", "head": "5 SUSPENSION SERVICE TRUTHS", "sub": "Read this before your fork goes in.", "footer": "Swipe"},
   {"type": "point", "num": "01", "head": "WORN OIL DAMPS LESS.", "body": "As fork and shock oil wears, the clickers feel like they do less. Your manual lists the service interval."},
   {"type": "point", "num": "02", "head": "WRITE YOUR CLICKERS DOWN FIRST.", "body": "Count every adjuster out from fully closed before it goes in. A service can reset them, and you want your numbers back."},
   {"type": "point", "num": "03", "head": "FRESH OIL CAN FEEL DIFFERENT.", "body": "New oil and seals can change the feel. Re-check sag and ride your baseline before you change anything."},
   {"type": "point", "num": "04", "head": "A WEEPING SEAL IS NOT A TUNING PROBLEM.", "body": "Oil on the fork tube or a wet shock body means a service, not a clicker change."},
   {"type": "point", "num": "05", "head": "LOG THE HOURS.", "body": "Most manuals count service in engine hours. Track them so the next one isn't a guess."},
   {"type": "closer", "head": "DIALED KEEPS THE LOG.", "sub": "Engine hours, every setup and every click you turned, on the bike in your garage.", "footer": FOOT}],
 }),
 # ---------------- Wednesday Dec 2 ----------------
 dict(BASE, **{
  "slug": "2026-12-02-fc350-setup-sheet",
  "title": "Settings card: 2023 Husqvarna FC 350",
  "design": "sheet", "kind": "carousel", "scheduled_at": "2026-12-02T19:40:00Z",
  "caption": "2023 Husqvarna FC 350. About 195 lb, comfortable pace, singletrack, stability and comfort the goals. This is the baseline Dialed built, next to the standard settings from the 2023 Husqvarna FC 350 owner's manual.\n\n"
             "Stock is 12 and 18 on the fork, 15 clicks and 1 1/2 turns on the shock, 15 on shock rebound, 105 mm of riding sag. Dialed went 4 clicks out on fork compression and 4 in on fork rebound, 1 out on low-speed and 1 out on shock rebound. High-speed and sag stay put. Fork air: set it from the manual for your weight.\n\n"
             "All counted out from fully closed. Starting points riders refine on the bike, one change at a time.\n\n"
             "350 riders: track bike or trail bike?",
  "hashtags": "#husqvarna #fc350 #singletrack #suspension #dialedoffroad",
  "story": "Question box: \"What trails do you ride your 350 on?\" Share a few back.",
  "slides": [
   {"type": "cover", "eyebrow": "DIALED BASELINE", "head": "2023 HUSQVARNA FC 350", "sub": "about 195 lb  ·  comfortable  ·  singletrack", "footer": "Swipe for the numbers"},
   {"type": "table", "title": "STOCK VS DIALED", "sub": "2023 Husqvarna FC 350  ·  about 195 lb  ·  comfortable  ·  singletrack",
    "rows": [("Fork compression", "12", "16"), ("Fork rebound", "18", "14"), ("Shock low-speed comp", "15", "14"),
             ("Shock high-speed comp", "1 1/2 turns", "1 1/2 turns"), ("Shock rebound", "15", "16"), ("Riding sag", "105 mm", "105 mm"),
             ("Shock spring, 85 to 95 kg", "48 N/mm", "manual's row")],
    "note": "Clicks counted out from fully closed. Stock figures from the 2023 Husqvarna FC 350 owner's manual."},
   {"type": "points", "title": "WHAT MOVED",
    "items": [("Fork comp, 4 clicks out", "A softer front for roots and rocks."),
              ("Fork rebound, 4 clicks in", "A slower return keeps it calm."),
              ("Low-speed and shock rebound, 1 out", "Small moves to match the front."),
              ("Sag stays at 105 mm", "Set it first, then click.")]},
   CLOSER],
  "sheet_title": "2023 FC 350",
  "sheet_sub": "Husqvarna  ·  about 195 lb  ·  comfortable  ·  singletrack",
  "tiles": [("FORK COMP", "16", "stock 12", "4 clicks out"), ("FORK REBOUND", "14", "stock 18", "4 clicks in"),
            ("SHOCK LOW-SPEED", "14", "stock 15", "1 click out"), ("SHOCK HIGH-SPEED", "1 1/2", "turns  ·  stock 1 1/2", None),
            ("SHOCK REBOUND", "16", "stock 15", "1 click out"), ("SHOCK SPRING", "48", "N/mm  ·  manual, 85 to 95 kg", None)],
  "sag_value": "105 mm",
  "sag_note": "manual says 105 mm  ·  2023 Husqvarna manual",
 }),
 dict(BASE, **{
  "slug": "2026-12-02-where-clickers-are",
  "title": "Carousel: where your clickers actually are",
  "design": "dials", "kind": "carousel", "scheduled_at": "2026-12-03T01:40:00Z",
  "caption": "You can't count clicks on an adjuster you can't find. Here's where they usually live on a modern dirt bike, plus the one thing that isn't a clicker and has to come first.\n\n"
             "Layouts vary by fork and brand, so your manual has the final word. Find them, count each one out from fully closed, and write the numbers down before you change anything.\n\n"
             "Which adjuster took you longest to find?",
  "hashtags": "#clickers #suspension101 #dirtbikes #motocross #dialedoffroad",
  "story": "Quiz sticker: \"Where's the shock rebound adjuster?\" Top of the shock / Reservoir / Bottom of the shock.",
  "slides": [
   {"type": "cover", "eyebrow": "SUSPENSION 101", "head": "WHERE YOUR CLICKERS ACTUALLY ARE", "footer": "Swipe"},
   {"type": "point", "tag": "FORK  ·  TOP", "head": "ONE ON TOP OF THE FORK.", "body": "Most forks have an adjuster in the top cap. Some put one on top of each leg instead."},
   {"type": "point", "tag": "FORK  ·  BOTTOM", "head": "ONE DOWN BY THE AXLE.", "body": "The other often sits in the bottom of the fork leg. Your manual says which is compression and which is rebound."},
   {"type": "point", "tag": "SHOCK  ·  RESERVOIR", "head": "LOW-SPEED: THE SMALL SCREW.", "body": "On the shock reservoir. A flat screwdriver turns it in clicks."},
   {"type": "point", "tag": "SHOCK  ·  RESERVOIR", "head": "HIGH-SPEED: THE BIG NUT.", "body": "Around the low-speed screw, turned with a wrench in turns, not clicks. A quarter turn is a real change."},
   {"type": "point", "tag": "SHOCK  ·  BOTTOM", "head": "REBOUND: DOWN BY THE LINKAGE.", "body": "At the bottom of the shock. Count it out from fully closed like the rest."},
   {"type": "point", "tag": "NOT A CLICKER", "head": "SAG: THE RINGS ON THE SPRING.", "body": "The preload rings on the shock spring set sag. Set it before you turn a single clicker."},
   {"type": "closer", "head": "FIND THEM. COUNT THEM. WRITE THEM DOWN.", "sub": "Dialed shows which adjuster to turn, which way and how far, counted out from fully closed.", "footer": FOOT}],
 }),
 # ---------------- Thursday Dec 3 ----------------
 dict(BASE, **{
  "slug": "2026-12-03-yz450f-split",
  "title": "Settings card: 2021 Yamaha YZ450F",
  "design": "split", "kind": "carousel", "scheduled_at": "2026-12-03T19:40:00Z",
  "caption": "2021 Yamaha YZ450F. About 175 lb, comfortable pace, hardpack moto, stability and comfort the goals. Left is stock from the 2021 YZ450F owner's service manual, right is the baseline Dialed built for that rider.\n\n"
             "Fork comp 9 to 12, fork rebound 9 to 12. Shock low-speed 9 to 10, high-speed stays at 1 turn, rebound 11 to 12. Sag 100 mm, the top of Yamaha's 90 to 100 window. A plusher, quicker front for hardpack chatter and small moves out back.\n\n"
             "All counted out from fully closed. Starting points riders refine on the bike, one change at a time.\n\n"
             "Big Yamaha owners: where does yours feel harshest?",
  "hashtags": "#yz450f #yamaha #motocross #hardpack #dialedoffroad",
  "story": "Poll on the split: \"Stock fork on hardpack: harsh or fine?\"",
  "slides": [
   {"type": "hot", "head": "2021 YAMAHA YZ450F. HARDPACK, ABOUT 175 LB.", "sub": ""},
   {"type": "points", "title": "WHAT MOVED",
    "items": [("Fork comp 3 out, rebound 3 out", "A plusher, quicker front for chatter."),
              ("Low-speed and shock rebound, 1 out", "A touch softer and quicker out back."),
              ("High-speed stays at 1 turn", "Not every adjuster has to move."),
              ("Sag at 100 mm", "The top of Yamaha's 90 to 100 window.")]},
   CLOSER],
  "split": {"left": "STOCK", "left_lines": ["Fork comp 9", "Fork reb 9", "Shock low 9", "High-speed 1", "Shock reb 11", "Sag 90 to 100"],
            "right": "DIALED", "right_lines": ["Fork comp 12", "Fork reb 12", "Shock low 10", "High-speed 1", "Shock reb 12", "Sag 100 mm"]},
 }),
 dict(BASE, **{
  "slug": "2026-12-03-the-why",
  "title": "App screens: every change comes with the why",
  "design": "screens", "kind": "carousel", "scheduled_at": "2026-12-04T01:40:00Z",
  "big": "WHY", "sticker": "THE REASONING", "footer": FOOT,
  "frames": [("TAP WHAT", "THE BIKE DID.", "Front pushes, rear kicks, harsh on small bumps. One tap after the moto.", 2),
             ("ONE CHANGE.", "AND WHY.", "Which clicker, which way, and the reason in plain words.", 3),
             ("SEE WHAT", "IT DID.", "Every change you turned, next to how the next moto felt.", 4),
             ("LEARN", "YOUR BIKE.", "Each bike in your garage keeps its own setups and its own story.", 6)],
  "caption": "A number without a reason is just a guess you borrowed. Every change Dialed suggests comes with the why in plain words: what the bike is doing, which clicker fixes it, and which way to turn it.\n\n"
             "Turn it, ride the next moto, and see what it did. Starting points you refine on the bike, one change at a time, counted out from fully closed.\n\n"
             "Link in bio. Do you know why your clickers are where they are?",
  "hashtags": "#suspensionsetup #clickers #motocross #enduro #dialedoffroad",
  "story": "Share slide 02 with the link sticker: \"One change, and why.\"",
  "slides": [],
 }),
 # ---------------- Friday Dec 4 ----------------
 dict(BASE, **{
  "slug": "2026-12-04-300exc-setup-sheet",
  "title": "Settings card: 2026 KTM 300 EXC",
  "design": "sheet", "kind": "carousel", "scheduled_at": "2026-12-04T19:40:00Z",
  "caption": "2026 KTM 300 EXC. About 205 lb, comfortable pace, hard enduro, stability and comfort the goals. This is the baseline Dialed built, next to the standard settings from KTM's 2026 owner's manual for the 250 XC-W and 300 EXC family.\n\n"
             "Stock is 15 and 17 on the fork, 15 clicks and 2 turns on the shock, 15 on shock rebound, 110 mm of rider sag. Dialed moved two things: fork compression 1 click out, shock high-speed a quarter turn in. For this rider, stock is already close, so the first moves are small.\n\n"
             "All counted out from fully closed. Starting points riders refine on the bike, one change at a time.\n\n"
             "Hard enduro riders: what's the first clicker you touch?",
  "hashtags": "#ktm #300exc #hardenduro #twostroke #dialedoffroad",
  "story": "Question box: \"Your hardest climb and the bike you did it on.\"",
  "slides": [
   {"type": "cover", "eyebrow": "DIALED BASELINE", "head": "2026 KTM 300 EXC", "sub": "about 205 lb  ·  comfortable  ·  hard enduro", "footer": "Swipe for the numbers"},
   {"type": "table", "title": "STOCK VS DIALED", "sub": "2026 KTM 300 EXC  ·  about 205 lb  ·  comfortable  ·  hard enduro",
    "rows": [("Fork compression", "15", "14"), ("Fork rebound", "17", "17"), ("Shock low-speed comp", "15", "15"),
             ("Shock high-speed comp", "2 turns", "1 3/4 turns"), ("Shock rebound", "15", "15"), ("Rider sag", "110 mm", "110 mm"),
             ("Shock spring, 85 to 95 kg", "72 N/mm", "manual's row")],
    "note": "Clicks counted out from fully closed. Stock figures from KTM's 2026 300 EXC owner's manual."},
   {"type": "points", "title": "WHAT MOVED",
    "items": [("Fork comp, 1 click out", "A touch softer over rocks and roots."),
              ("High-speed, 1/4 turn in", "More hold on the big square hits."),
              ("Rebound and low-speed stay stock", "Stock is close for this rider."),
              ("Sag at the manual's 110 mm", "Set it first, then click.")]},
   CLOSER],
  "sheet_title": "2026 300 EXC",
  "sheet_sub": "KTM  ·  about 205 lb  ·  comfortable  ·  hard enduro",
  "tiles": [("FORK COMP", "14", "stock 15", "1 click out"), ("FORK REBOUND", "17", "stock 17", None),
            ("SHOCK LOW-SPEED", "15", "stock 15", None), ("SHOCK HIGH-SPEED", "1 3/4", "turns  ·  stock 2", "1/4 turn in"),
            ("SHOCK REBOUND", "15", "stock 15", None), ("SHOCK SPRING", "72", "N/mm  ·  manual, 85 to 95 kg", None)],
  "sag_value": "110 mm",
  "sag_note": "manual says 110 mm  ·  2026 KTM manual",
 }),
 dict(BASE, **{
  "slug": "2026-12-04-fork-height-cheat-sheet",
  "title": "Carousel: the fork height cheat sheet",
  "design": "paper_list", "kind": "carousel", "scheduled_at": "2026-12-05T01:40:00Z",
  "caption": "Fork height in the clamps is the adjustment most riders forget they have. A few millimeters changes how the bike steers, and it costs nothing.\n\n"
             "Measure first, move both legs the same, a few mm at a time, torque the pinch bolts to the manual, and treat it like a clicker change: one at a time, written down.\n\n"
             "Have you ever moved your fork tubes?",
  "hashtags": "#forksetup #suspensionsetup #dirtbikes #motocross #dialedoffroad",
  "story": "Poll: \"Ever moved your fork height?\" Yes / No / Didn't know I could.",
  "paper_footer": "Same height both legs. Torque the pinch bolts to the manual.",
  "slides": [
   {"type": "cover", "eyebrow": "CHEAT SHEET", "head": "FORK HEIGHT: THE FREE ADJUSTMENT", "sub": "Save this for the next ride.", "footer": "A few mm at a time. Both legs the same."},
   {"type": "symptom", "label": "FIRST", "head": "MEASURE BEFORE YOU MOVE ANYTHING", "fix": "Measure tube height above the top clamp on both legs.", "why": "Write it down so you can always go back.", "label2": "DO THIS"},
   {"type": "symptom", "head": "FRONT PUSHES IN FLAT TURNS", "fix": "Slide the tubes up 2 to 3 mm in the clamps.", "why": "The front sits lower and puts more weight on the front tire. Check sag first."},
   {"type": "symptom", "head": "HEADSHAKE ON FAST STRAIGHTS", "fix": "Slide the tubes down 2 to 3 mm, back toward stock.", "why": "A higher front slows the steering and calms the bike at speed."},
   {"type": "symptom", "head": "FRONT DIVES HARD ON THE BRAKES", "fix": "Check fork compression and sag before fork height.", "why": "Height changes the bike's attitude. Clickers and sag change how it moves.", "label2": "CHECK FIRST"},
   {"type": "closer", "head": "A FEW MM IS A LOT. ONE CHANGE AT A TIME.", "sub": "Log it like a clicker change: what you moved, how far, and how the next moto felt.", "footer": FOOT}],
 }),
 # ---------------- Saturday Dec 5 ----------------
 dict(BASE, **{
  "slug": "2026-12-05-kx450-split",
  "title": "Settings card: 2022 Kawasaki KX450",
  "design": "split", "kind": "carousel", "scheduled_at": "2026-12-05T19:40:00Z",
  "caption": "2022 Kawasaki KX450. About 140 lb, learning, loam, stability and comfort the goals. Left is stock from the 2022 KX450 owner's manual, right is the baseline Dialed built for that rider.\n\n"
             "Fork comp stays at 14, fork rebound 12 to 10. Shock low-speed 18 to 16, rebound 12 to 10, high-speed at 1 1/4 turns, sag at 103 mm. A lighter rider pushes the stock springs less, so everything that moved went 2 clicks softer or quicker. Check your manual for its high-speed and sag figures.\n\n"
             "All counted out from fully closed. Starting points riders refine on the bike, one change at a time.\n\n"
             "Lighter riders on a 450: what did you change first?",
  "hashtags": "#kx450 #kawasaki #motocross #loam #dialedoffroad",
  "story": "Poll on the split: \"Is a 450 too much bike to learn on?\" Yes / No.",
  "slides": [
   {"type": "hot", "head": "2022 KAWASAKI KX450. LOAM, ABOUT 140 LB.", "sub": ""},
   {"type": "points", "title": "WHAT MOVED",
    "items": [("Fork rebound, 2 clicks out", "A lighter rider needs a quicker return."),
              ("Shock low-speed, 2 clicks out", "Lets the rear settle into the loam."),
              ("Shock rebound, 2 clicks out", "Keeps the rear from packing down."),
              ("Fork comp stays at 14", "Sag at 103 mm, set first.")]},
   CLOSER],
  "split": {"left": "STOCK", "left_lines": ["Fork comp 14", "Fork reb 12", "Shock low 18", "High-speed: manual", "Shock reb 12", "Sag: see manual"],
            "right": "DIALED", "right_lines": ["Fork comp 14", "Fork reb 10", "Shock low 16", "High-speed 1 1/4", "Shock reb 10", "Sag 103 mm"]},
 }),
 dict(BASE, **{
  "slug": "2026-12-05-revalved-answer",
  "title": "Comment answer: does it work on revalved suspension?",
  "design": "classic", "kind": "image", "scheduled_at": "2026-12-06T01:40:00Z",
  "caption": "Someone in the comments asked if Dialed works on revalved suspension. Yes. The app asks whether your suspension is stock, resprung or revalved, because a revalve changes what each click does and the manual's numbers stop being your reference.\n\n"
             "The loop stays the same: ride it, tap what the bike did, make one change, counted out from fully closed.\n\n"
             "Is your suspension stock, resprung or revalved?",
  "hashtags": "#revalve #suspensiontuning #dirtbikes #motocross #dialedoffroad",
  "story": "Poll: \"Your suspension?\" Stock / Resprung / Revalved.",
  "slides": [
   {"type": "hot", "head": "REVALVED? IT STILL WORKS.", "sub": "Someone asked. Tell the app it's revalved and the manual stops being your reference. Then ride, tap what it did, one change at a time."}],
 }),
]
