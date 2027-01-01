# Daily articles, 1 January 2027. US locality primary, metric conversions shown.
# No prices, phone, email, emergency availability, licences or reviews are claimed.
# Cost content explains drivers only. Project content is illustrative.

def S(h, paras, table=None, bullets=None):
    return dict(h=h, paras=paras, table=table, bullets=bullets or [])

def T(caption, headers, rows):
    return dict(caption=caption, headers=headers, rows=rows)

ARTICLES = []

ARTICLES.append(dict(
 slug="why-does-my-toilet-keep-running", cat="Plumbing Services", img="toilet_bath",
 title="Why Does My Toilet Keep Running?",
 seo="Why Does My Toilet Keep Running? | Plumbing Guide",
 meta="A running toilet usually leaks past the flapper or overfills past the overflow tube. Use the dye test and float test to find the failed part fast.",
 alt="Illustration of a toilet tank showing the flapper, fill valve, float and overflow tube that cause a running toilet",
 intro="A toilet that runs, hisses or refills by itself is wasting water inside the tank. In US homes the cause is almost always one of two paths. Water leaks past the flapper at the tank bottom, or water spills over the overflow tube at the top. This guide shows how to tell them apart in minutes.",
 quick="Close the valve behind the toilet to stop the waste now. Then lift the tank lid. Water spilling into the overflow tube points to the float or fill valve. A tank that slowly loses level points to the flapper or its seat.",
 glance=T("Running toilet at a glance, United States homes", ["What you notice", "Likely cause", "First test"],
  [["Refills by itself now and then", "Flapper or flush valve seal leaks", "Dye test in the tank"],
   ["Water flows into overflow tube", "Float set high or fill valve fails", "Watch the resting water level"],
   ["Jiggling the handle stops it", "Chain too tight, loose or tangled", "Watch one flush, lid off"],
   ["New flapper still leaks", "Grit, scale or damage on the seat", "Clean and inspect the seat"],
   ["Water on the floor", "Tank bolts, supply line or overflow", "Shut off water, inspect dry"]]),
 sections=[
  S("The two paths water can take", [
    "The flapper is the rubber seal at the bottom of the tank. It lifts when you flush. Then it drops back onto the flush valve seat. That seal holds the next tank of water.",
    "The overflow tube is the open pipe standing in the tank. It is a safety drain. If the fill valve does not shut off, excess water runs down this tube into the bowl. That prevents a flood, but it wastes water all day.",
    "Every running toilet uses one of these two paths. Naming the path first stops guesswork. It also stops you buying parts you do not need."],
    bullets=["Flapper path: water leaves through the tank bottom, often silently.", "Overflow path: water leaves over the top, often with a hiss.", "Floor path: water outside the toilet is a separate leak. Shut the supply off first."]),
  S("Run the dye test and the level test", [
    "The US Environmental Protection Agency, EPA, describes a simple dye test. Put a few drops of food coloring in the tank. Wait 10 minutes without flushing. Color in the bowl means water is leaking past the flapper. Flush right after the test so dye does not stain the tank.",
    "For a slower leak, mark the water level inside the tank with a pencil. Close the supply valve behind the toilet. Check the mark after 30 minutes. A level that dropped with the supply off proves water is leaving past the flapper or seat.",
    "While you wait, look at the overflow tube. The resting water line should sit below the top of the tube. Many tanks have a marked water line inside. Water at or over the tube top points to the float or fill valve."],
    T("Three tests, three answers", ["Test", "How long", "What it proves"],
     [["Dye test", "10 minutes", "Color in bowl means flapper leak"],
      ["Level mark test", "30 minutes", "Drop with supply off means seat leak"],
      ["Float lift test", "1 minute", "Flow stops means level or float fault"],
      ["Meter check", "2 hours, no water use", "Movement means a leak somewhere"] ])),
  S("Fix the flapper path first", [
    "Check the chain before you buy anything. A chain that is too tight holds the flapper slightly open. A chain that is too loose can fall under the flapper. Leave a little slack, about half an inch, which is about 13 millimetres.",
    "Rub the flapper rubber with a finger. Black smears, stiffness or warping mean the rubber has aged. EPA guidance says to check the flapper and replace it at least every five years. In-tank bleach tablets can speed up rubber damage, so avoid them.",
    "Match the size before you buy. Most US toilets use a 2 inch or 3 inch flush valve opening. That is about 51 or 76 millimetres. Take the old flapper, or a photo of it, when you shop. Canister style valves need the seal made for that model."],
    bullets=["Shut off the supply and flush to drain the tank.", "Unhook the chain and the flapper ears from their pegs.", "Clean grit and scale from the flush valve seat.", "Fit the new flapper and set chain slack.", "Turn water on slowly and test two full flushes."]),
  S("Fix the overflow path", [
    "Lift the float by hand while water is running. If the flow stops, the level is set too high or the float is sticking. Lower the float so water stops below the overflow tube top. Maker guidance commonly puts that gap at about half an inch to one inch.",
    "If flow continues with the float held up, the fill valve seal has failed. Debris inside the valve can also stop it closing. Some valves can be flushed clean by following the maker steps for that model.",
    "Check the small refill tube too. It should clip at the top of the overflow tube. A tube pushed deep into the overflow can siphon water from the tank. That slow loss can look like a flapper leak."]),
  S("How much water is it wasting?", [
    "EPA WaterSense says a worn flapper can silently leak thousands of gallons a year. Across all leaks, EPA says the average US household leaks more than 9,300 gallons a year. That is about 35,200 litres. Fixing easy leaks can save about 10 percent on water bills, EPA says.",
    "Your own meter gives the honest number for your home. Read it, use no water for two hours, then read it again. Any movement means water is escaping somewhere. Close the toilet valve and repeat to isolate this fixture."],
    T("Illustrative leak arithmetic, not a bill quote", ["Illustrative rate", "Per day", "Per 30 days"],
     [["1 gallon per hour", "24 gallons, 91 litres", "720 gallons, 2,725 litres"],
      ["5 gallons per hour", "120 gallons, 454 litres", "3,600 gallons, 13,627 litres"],
      ["10 gallons per hour", "240 gallons, 908 litres", "7,200 gallons, 27,255 litres"] ])),
  S("When to call a professional", [
    "Call a qualified plumber if the shutoff valve is seized or leaks. Do the same if water reaches the floor and you cannot find the source. A cracked tank or bowl also needs professional help.",
    "Replacing the whole flush valve means separating the tank from the bowl. Old tank bolts can snap, and porcelain can crack if nuts are overtightened. That step is reasonable to hand over. Keep the old parts and photos. They help the plumber bring the right seal first time."]),
 ],
 example="Illustrative example only: your meter moves 6 gallons in two hours with no water use. That is 3 gallons per hour. Over 24 hours that is 72 gallons, about 273 litres. Over 30 days it is 2,160 gallons, about 8,176 litres. Your real rate comes from your own meter test.",
 sources=[("US EPA WaterSense, Fix a Leak Week, checked 1 January 2027", "https://www.epa.gov/watersense/fix-leak-week"),
          ("US EPA WaterSense, Residential Toilets, checked 1 January 2027", "https://www.epa.gov/watersense/residential-toilets")],
 links=[("services/toilet-installation", "Toilet installation options"), ("services/leak-detection", "Leak detection methods"), ("guides/articles/signs-of-a-hidden-water-leak", "Signs of a hidden water leak")],
 faqs=[("Why does my toilet refill by itself at night?", "A slow flapper leak lowers the tank level until the fill valve opens for a few seconds. Plumbers often call this ghost flushing. The dye test confirms it."),
       ("How high should water sit in the tank?", "Below the top of the overflow tube, commonly by about half an inch to one inch. Follow the mark inside your tank and the maker instructions for your valve."),
       ("Can cleaning tablets cause a running toilet?", "Yes, bleach or chlorine tablets inside the tank can damage rubber seals and tank parts. That damage often shows up as a flapper that no longer seals."),
       ("How often should a flapper be replaced?", "EPA guidance says check it regularly and replace it at least every five years. Replace sooner if the rubber is stiff, warped or leaves black smears."),
       ("Is a running toilet an emergency?", "Usually not, if you can close the valve behind the toilet. It becomes urgent if water reaches the floor, the valve will not close, or the tank is cracked."),
       ("Should I repair or replace the whole toilet?", "Repair the flapper or fill valve first in most cases. Consider replacement when porcelain is cracked, parts are unavailable, or the toilet is an old high-volume model.")],
))

ARTICLES.append(dict(
 slug="sewer-smell-in-the-house-causes", cat="Drainage & Sewer", img="pipes_urban",
 title="Sewer Smell in the House: Causes and First Checks",
 seo="Sewer Smell in the House: Causes | Plumbing Guide",
 meta="A sewer smell usually means gas is passing a dry trap, a failed toilet seal or a vent fault. Find the source by room and timing before you pay for digging.",
 alt="Illustration of a drain trap water seal, toilet base seal and roof vent that stop sewer smell entering a house",
 intro="A sewer smell in a US home almost always means sewer gas is passing a seal that should stop it. The most common cause is a dry drain trap. After that come a failed toilet base seal, a vent problem, biofilm in a drain, and only then a cracked pipe. Where and when you smell it narrows the cause fast.",
 quick="First rule out natural gas. Rotten egg smell near a gas appliance means leave and call your gas utility or emergency services from outside. If the smell sits near a drain or toilet, refill every trap with water and check again in an hour.",
 glance=T("Sewer smell at a glance", ["Where or when", "Likely cause", "First check"],
  [["One unused bathroom or floor drain", "Dry trap water seal", "Pour water into the drain"],
   ["Strongest at a toilet base", "Failed wax ring or loose toilet", "Check for rocking and staining"],
   ["Several rooms, drains gurgle", "Blocked or failed vent", "Fill all traps, note timing"],
   ["Right at a sink or shower opening", "Biofilm and build-up in drain", "Clean overflow and drain walls"],
   ["Steady, strong, with damp ground", "Cracked drain or sewer line", "Camera inspection, professional"]]),
 sections=[
  S("Rule out natural gas first", [
    "Sewer gas and natural gas can both smell like rotten eggs. That overlap matters. If the smell is strongest near a furnace, water heater, stove or dryer, treat it as a gas leak first. Leave the building. Call for help from a place where you cannot smell it.",
    "Do not flip switches or hunt for the source indoors if gas is possible. If the smell is clearly at a floor drain, guest bathroom or toilet base, and no gas appliance is near, the plumbing checks below are the right start. When in doubt, choose safety and call your utility."]),
  S("How traps and vents keep gas out", [
    "Every fixture drains through a trap. The trap is the curved pipe under a sink or inside a floor. It holds a small plug of water at all times. That water seal is the only barrier between the room and the sewer.",
    "Vent pipes run from the drains up through the roof. They let air in so water drains smoothly. They also carry sewer gas up and away above the roofline. When a trap dries out, a seal fails or a vent blocks, gas takes the indoor path instead."],
    bullets=["Trap seal: water blocks gas at each fixture.", "Vent stack: air moves so traps are not siphoned dry.", "Toilet seal: wax or rubber ring seals the toilet to the floor flange.", "Cleanout plugs: threaded caps must stay tight and intact."]),
  S("Start with the dry trap test", [
    "Trap water evaporates when a fixture sits unused. Guest bathrooms, basement floor drains, laundry tubs and second-home showers are the usual suspects. In warm, dry indoor air a seal can be lost in a few weeks.",
    "Pour about a gallon of water, about 3.8 litres, slowly into each floor drain. Run every sink, tub and shower for 30 seconds. Flush every toilet once. Wait an hour, then smell again room by room.",
    "If the smell is gone, a dry trap was the cause. Repeat the refill monthly for drains you rarely use. A spoon of mineral oil on top of the water slows evaporation in floor drains. If smell returns within a day or two, the trap may be cracked or poorly vented."],
    T("Dry trap refill routine", ["Fixture", "Action", "How often if unused"],
     [["Floor drain", "Pour in about 1 gallon, 3.8 litres", "Monthly"],
      ["Guest sink and shower", "Run water 30 seconds each", "Monthly"],
      ["Guest toilet", "Flush once, check base seal", "Monthly"],
      ["Laundry tub", "Run water, check standpipe trap", "Monthly"] ])),
  S("Check the toilet base seal", [
    "Smell strongest at floor level beside one toilet points to the base seal. The toilet may rock slightly when you push it gently. You may see staining or damp at the base after flushing.",
    "A failed wax ring lets sewer gas out and can let water escape under the floor. That hidden water damages subfloor quietly. The fix is to lift the toilet, replace the ring or gasket, and reset it level on sound flooring.",
    "Do not just caulk around the base and call it fixed. Caulk can hide a leak while damage spreads underneath. If the toilet rocks, the flange or floor may also need repair. That is professional work in most homes."]),
  S("Vent faults and drain biofilm", [
    "A blocked vent makes drains gurgle. Air gets pulled through traps instead of the vent. Smell then comes and goes, often right after a shower, washer cycle or flush. Nests, leaves, ice and roofing debris can block the roof vent opening.",
    "Air admittance valves under some sinks can also fail open. That lets gas into the cabinet. A cracked vent pipe inside a wall is less common, but it spreads smell widely. Roof and concealed vent work belongs with a qualified professional.",
    "Biofilm is the slimy build-up on drain walls and inside sink overflows. It can smell musty or sulphurous right at the opening. Scrub the overflow channel and drain walls. Clear hair and soap build-up. Avoid mixing chemical cleaners, and never pour chemicals into a blocked drain you may later open."]),
  S("When the line itself is the problem", [
    "A steady, strong smell with slow drains in several fixtures points deeper. So does smell outdoors along the sewer route, or damp ground above the line. Roots, displaced joints and cracked pipe can let gas and wastewater escape.",
    "A camera inspection records the inside of the line. It shows roots, cracks, standing water and collapsed sections. That evidence decides between cleaning, spot repair, lining and replacement. Digging without that evidence is guessing with a shovel.",
    "Sewage backing up into fixtures is urgent. Stop using water, keep people and pets away from contaminated water, and contact a qualified professional. This site gives first-step information only and does not claim emergency availability."]),
 ],
 example="Illustrative example only: a guest bathroom smells after a three week trip. You pour 1 gallon, about 3.8 litres, into the shower drain and run the sink for 30 seconds. One hour later the smell is gone. That result fits a dry trap. If it returns next day, the same test has ruled out the simple cause and a seal, vent or crack check is next.",
 sources=[("US EPA, septic and sewer basics for homeowners, checked 1 January 2027", "https://www.epa.gov/septic"),
          ("Centers for Disease Control and Prevention, sewer gas and health guidance, checked 1 January 2027", "https://www.cdc.gov/")],
 links=[("drainage-sewer/sewer-inspection", "Sewer camera inspection"), ("drainage-sewer/drain-cleaning", "Drain cleaning options"), ("services/overflowing-toilets", "Overflowing toilet first steps")],
 faqs=[("Is sewer smell dangerous?", "It can be. Sewer gas contains hydrogen sulfide and other gases, and rotten egg smell can also mean natural gas. Leave and call your gas utility if a gas appliance is near the smell."),
       ("Why does the smell come and go?", "Intermittent smell often fits a trap that is partly dry, or a vent fault that pulls gas through traps when water drains. Note which fixture ran just before the smell."),
       ("Will bleach fix a sewer smell?", "Bleach may mask biofilm odor briefly, but it does not restore a dry trap, seal a toilet base or clear a vent. Find the opening the gas is using and close it."),
       ("Why does my basement floor drain smell?", "Floor drains often sit unused for months, so the trap dries out. Refill it with about a gallon of water and repeat monthly if it stays unused."),
       ("Can a blocked vent cause slow drains too?", "Yes. Drains need air behind the water. A blocked vent causes gurgling, slow drainage and trap seals being pulled or pushed, which lets gas indoors."),
       ("When do I need a camera inspection?", "When smell is steady and strong, several fixtures drain slowly, or simple trap and seal checks fail. A camera shows roots, cracks and collapses before any digging.")],
))

ARTICLES.append(dict(
 slug="water-heater-temperature-120-vs-140", cat="Water Systems", img="boiler_hands",
 title="Water Heater Temperature: 120 vs 140 Degrees",
 seo="Water Heater Temperature 120 vs 140 | Plumbing Guide",
 meta="Most US homes should set the water heater to 120 degrees Fahrenheit. Hotter storage needs mixing valves, because 140 degree water can burn in seconds.",
 alt="Illustration of a water heater thermostat dial marked 120 and 140 degrees Fahrenheit with a mixing valve",
 intro="For most US homes, set the water heater to 120 degrees Fahrenheit. That is 49 degrees Celsius. The US Department of Energy and the Consumer Product Safety Commission both point to that setting. It limits scald risk and cuts standby heat loss. Hotter storage has a health reason in some homes, but it needs protection at the taps.",
 quick="Set 120 degrees Fahrenheit, 49 degrees Celsius, for most households. Consider hotter storage only with thermostatic mixing valves that temper water back down before taps and showers. Measure the real temperature at a tap, because dials are approximate.",
 glance=T("Temperature choice at a glance, United States", ["Household", "Setting", "Why"],
  [["Most homes", "120 F, 49 C", "Scald safety and lower standby loss"],
   ["Young children or older adults", "120 F, 49 C, or mixing valves", "Skin burns faster, reaction is slower"],
   ["Higher Legionella concern", "Talk to a health professional", "Hotter storage may be advised with valves"],
   ["Large building systems", "Follow local code and operator rules", "Building guidance differs from homes"]]),
 sections=[
  S("Why 120 degrees is the home setting", [
    "The US Department of Energy says most households only need 120 degrees Fahrenheit. It also slows mineral build-up and corrosion in the heater and pipes. The Consumer Product Safety Commission urges the same setting to reduce tap water scald injuries.",
    "Many heaters ship set hotter than that. The extra heat is not free. A hotter tank loses more heat while water waits to be used. It also raises the stakes of a mistake at the tap, especially for children under five and older adults."],
    T("Scald exposure times, CPSC Publication 5098", ["Water temperature", "Exposure linked to third-degree burns"],
     [["120 F, 49 C", "About 5 minutes"],
      ["130 F, 54 C", "About 30 seconds"],
      ["140 F, 60 C", "About 6 seconds"],
      ["150 F, 66 C", "About 2 seconds"] ])),
  S("The burn risk climbs steeply", [
    "Burn time does not fall in a gentle line. It falls off a cliff. CPSC Publication 5098 links 140 degree water to burns after about six seconds. At 150 degrees, the time is about two seconds for most adults.",
    "Children and older adults burn faster than healthy adults. Thin skin and slower reaction both matter. Hand-test bath water before a child gets in. That habit still matters at 120 degrees, because long exposure can still burn."]),
  S("Why some guidance says 140 degrees", [
    "Legionella bacteria grow best in warm water, roughly 77 to 113 degrees Fahrenheit. That is 25 to 45 degrees Celsius. Hotter storage, around 140 degrees Fahrenheit or 60 degrees Celsius, controls that growth far better.",
    "That is why building guidance often stores water hot. It is also why a home with a weakened immune system, chronic lung disease or older residents may get different advice. The safe pattern is store hot, then mix down. A thermostatic mixing valve blends cold water in before fixtures.",
    "Do not copy a hospital or hotel setting into a family bathroom without that mixing protection. Storage temperature and tap temperature are two different decisions. Good design keeps both in the safe range for their job."]),
  S("How to check and adjust safely", [
    "Run the hot tap nearest the heater for a few minutes. Measure with a kitchen thermometer in the stream. That reading is what skin actually meets. Tank dials and numbered settings are only approximate.",
    "On many gas heaters, a dial on the control sets temperature. On electric heaters, thermostats sit behind access panels near live wiring. That panel work belongs with a qualified professional unless you are trained and permitted.",
    "After any change, wait for the tank to settle, then measure again. Check a shower and a bath tap as well. Tell everyone in the home that the setting changed, and recheck after any heater service."],
    bullets=["Measure at the tap, not just the dial.", "Change one step at a time, then remeasure.", "Keep gas and electrical panel work with qualified professionals.", "Recheck after service, replacement or a new mixing valve."]),
  S("Comfort, capacity and energy trade-offs", [
    "A lower setting can feel like less hot water. That is because each shower uses a larger share of tank water. If a correctly sized tank now runs short, the answer may be capacity, recovery rate or a mixing valve strategy, not simply hotter taps.",
    "Dishwashers and laundry usually cope well at 120 degrees. Many machines heat water internally when a cycle needs more. Check your appliance manuals before raising the whole house temperature for one machine.",
    "Energy savings depend on usage, insulation, fuel and local prices. This guide gives no savings figure for your home, because none can be honest without those inputs. The direction is clear though: hotter storage loses more standby heat."]),
  S("Decision table for your home", [
    "Start at 120 degrees Fahrenheit. Move hotter only for a named reason, with mixing protection, and with professional advice where health risk is the reason. That order keeps the common case simple and the exception safe."],
    T("Choose by household, not by habit", ["Situation", "Sensible route"],
     [["Normal family use, no health flag", "120 F, 49 C at the heater"],
      ["Toddler or older adult at home", "120 F, plus hand-test baths"],
      ["Immune or lung health concern", "Health advice, hotter storage, mixing valves"],
      ["Tank runs short at peak time", "Check size and recovery before raising heat"],
      ["Rental or shared building", "Follow local code and operator duties"] ])),
 ],
 example="Illustrative example only: a tap measures 140 degrees Fahrenheit, 60 degrees Celsius. CPSC links that heat to burns in about six seconds. After adjustment and settling time, the same tap measures 120 degrees, 49 degrees Celsius, where the linked exposure is about five minutes. The setting changed burn time from seconds to minutes.",
 sources=[("US Consumer Product Safety Commission, Publication 5098, Tap Water Scalds, checked 1 January 2027", "https://www.cpsc.gov/s3fs-public/5098.pdf"),
          ("US Department of Energy, Energy Saver water heating guidance, checked 1 January 2027", "https://www.energy.gov/energysaver/water-heating")],
 links=[("services/water-heater-maintenance", "Water heater maintenance"), ("water-systems/tank-vs-tankless-water-heaters", "Tank vs tankless water heaters"), ("services/water-heater-repair", "Water heater repair signs")],
 faqs=[("Is 120 degrees hot enough for showers?", "Yes for most homes. Showers mix hot and cold well below tank temperature. If showers run short, check tank size, recovery and sediment before raising the setting."),
       ("Does 140 degrees kill Legionella?", "Hotter storage around 140 degrees Fahrenheit, 60 degrees Celsius, controls Legionella far better than warm storage. Pair it with mixing valves so taps stay safe."),
       ("Why is my tap hotter than the dial says?", "Dials are approximate and tanks can overshoot, especially after recovery. Measure at the tap with a thermometer and adjust from that reading."),
       ("Can I adjust an electric heater myself?", "Thermostats sit behind panels near live wiring. Unless you are trained and permitted, leave panel work to a qualified professional and measure results at the tap."),
       ("Will lowering the setting save money?", "It reduces standby heat loss, so the direction is saving. The amount depends on usage, insulation, fuel and local prices, so no honest universal figure exists."),
       ("What about dishwasher temperature?", "Many dishwashers heat water internally for cycles that need it. Check the appliance manual before raising whole-house temperature for one machine.")],
))

ARTICLES.append(dict(
 slug="why-is-my-faucet-dripping", cat="Fixtures & Installation", img="faucet_drip",
 title="Why Is My Faucet Dripping? Causes by Faucet Type",
 seo="Why Is My Faucet Dripping? | Plumbing Guide",
 meta="A dripping faucet usually means a worn washer, seal or cartridge. Match the fix to your faucet type and count the drip rate to see the waste.",
 alt="Illustration of a dripping kitchen faucet with washer, cartridge and O-ring seals shown beside it",
 intro="A faucet that drips all day usually has a worn seal inside the valve. EPA names old washers and gaskets as a frequent cause. The exact part depends on your faucet type. Compression, cartridge, ball and ceramic disc faucets each seal in a different way, so identify the type before you buy parts.",
 quick="Count drips for one minute and note where water escapes. Spout drips mean the valve seal is worn. Water around the handle or base means an O-ring or mounting seal. Shut off the supply under the sink before taking anything apart.",
 glance=T("Dripping faucet at a glance", ["Faucet type", "Usual worn part", "Clue"],
  [["Two handles, twist to close", "Rubber washer and valve seat", "Older compression design"],
   ["One lever, modern", "Cartridge or its seals", "Smooth lever movement"],
   ["One handle on a dome", "Seats, springs and O-rings", "Common older kitchen design"],
   ["Wide single lever", "Ceramic discs or sediment", "Discs damaged by grit"],
   ["Drip stops after a minute", "Debris in aerator", "Screen at spout tip is dirty"]]),
 sections=[
  S("First, where is the water escaping?", [
    "A drip from the spout with handles off means water is passing the closed valve. That is a washer, seat, cartridge or disc problem. A drip around the handle or spout base is different. That usually means an O-ring seal has worn.",
    "Timing matters too. A drip that stops within a minute or two of shutoff often comes from debris in the aerator. The aerator is the small screen at the spout tip. Unscrew it, rinse grit out, and test again before opening the valve."]),
  S("Match the cause to the faucet type", [
    "Compression faucets have separate hot and cold handles that screw shut. Each turn presses a rubber washer onto a metal seat. Years of that pressure harden and groove the washer. The hot side usually fails first, because heat ages rubber faster.",
    "Cartridge faucets seal inside a replaceable cartridge. Most modern single-lever faucets work this way. Grit, scale and age wear the internal seals. The fix is usually a matching cartridge, not a washer kit.",
    "Ball faucets seal with rubber seats pushed by small springs. Ceramic disc faucets seal with two hard discs that slide across each other. Sediment can score those discs. Parts do not swap between types, so a photo and model name save a wasted trip."],
    T("Parts by faucet type", ["Type", "Replace", "Watch out for"],
     [["Compression", "Washer, screw, maybe seat", "Pitted seat cuts new washers"],
      ["Cartridge", "Matching cartridge", "Model-specific fit"],
      ["Ball", "Seats, springs, O-rings", "Small parts, order matters"],
      ["Ceramic disc", "Disc cartridge unit", "Grit damage, flush lines"] ])),
  S("How much water does a drip waste?", [
    "EPA WaterSense says a faucet dripping once per second wastes more than 3,000 gallons a year. That is more than 11,300 litres. EPA compares it to the water for more than 180 showers.",
    "Drip size varies, so count your own rate. Put a cup under the spout for one minute. That count, with the table below, gives a fair scale. A hot water drip also wastes the energy used to heat that water."],
    T("Illustrative waste by drip rate, EPA scale", ["Drip rate", "Approx. gallons per year", "Approx. litres per year"],
     [["10 per minute", "About 500", "About 1,900"],
      ["30 per minute", "About 1,500", "About 5,700"],
      ["60 per minute, 1 per second", "More than 3,000, EPA", "More than 11,300"] ])),
  S("Safe repair sequence", [
    "Close the hot and cold shutoff valves under the sink. Open the faucet to drain pressure. Plug the drain so small screws cannot fall in. Photograph each stage as parts come off, in order, on a towel.",
    "Replace like with like. Seat new washers flat. Lubricate O-rings only if the maker directs it. Tighten firmly without force, because cracked bodies turn a seal job into a faucet replacement.",
    "Turn supplies back on slowly. Check under the sink with a dry hand or paper towel. Run hot and cold, then watch the spout for a full minute with handles off. A dry minute is your proof."],
    bullets=["Shut off both supplies before opening the valve.", "Keep parts in removal order, photographed.", "Match cartridge or washer to the exact model.", "Test dry under the sink after reassembly."]),
  S("Pressure, scale and repeat drips", [
    "Very high water pressure hammers every seal in the home. Dripping faucets, running toilets and banging pipes together can signal pressure that needs checking. A gauge on an outdoor tap gives a first reading.",
    "Hard water scale also stops seals closing cleanly. White crust on aerators and shower heads is the visible clue. Cleaning the aerator helps flow, but scaled valve seats may still need renewal. Repeat drips soon after repair point to seat damage, wrong parts or pressure, not bad luck."]),
  S("Repair or replace the faucet?", [
    "Repair makes sense when the body is sound and parts are available. Replace when the body is corroded, the finish has failed, or cartridges are no longer made. If you replace, EPA WaterSense bathroom faucets use at most 1.5 gallons per minute. That is about 5.7 litres per minute, against a standard 2.2 gallons, about 8.3 litres.",
    "Check mounting holes, deck thickness and supply connections before buying. Keep isolation valves working, so the next seal change does not need a whole-house shutoff. That small detail pays off at every future repair."]),
 ],
 example="Illustrative example only: you count 30 drips in one minute. That is one drip every two seconds. On the EPA scale in the table, that is roughly 1,500 gallons a year, about 5,700 litres. Fixing the seal stops that whole stream, hot side energy included.",
 sources=[("US EPA WaterSense, Fix a Leak Week, checked 1 January 2027", "https://www.epa.gov/watersense/fix-leak-week"),
          ("US EPA WaterSense, Bathroom Faucets, checked 1 January 2027", "https://www.epa.gov/watersense/bathroom-faucets")],
 links=[("services/faucet-installation", "Faucet installation guide"), ("services/kitchen-plumbing", "Kitchen plumbing basics"), ("guides/articles/why-does-my-toilet-keep-running", "Why a toilet keeps running")],
 faqs=[("Why does the drip stop after a minute?", "That pattern often means debris in the aerator screen, not a failed valve seal. Clean the aerator and test again before opening the faucet."),
       ("Why does the hot side drip first?", "Heat ages rubber washers and seals faster. Hot-side parts commonly wear out before cold-side parts in the same faucet."),
       ("Can I just tighten the handle harder?", "No. Extra force grooves washers and can crack parts. A drip with handles off means the seal itself needs renewal."),
       ("How do I know which cartridge to buy?", "Use the faucet brand and model, plus a photo of the old cartridge. Cartridges are model-specific and do not swap between brands."),
       ("Is a slow drip worth fixing?", "Yes. Even 10 drips a minute waste roughly 500 gallons a year on the EPA scale, and a hot drip wastes heating energy too."),
       ("When should a professional do it?", "When shutoff valves fail, supply lines are corroded, the faucet body is seized, or the drip returns quickly after a correct seal change.")],
))

ARTICLES.append(dict(
 slug="how-to-find-main-water-shutoff-valve", cat="Emergency Plumbing", img="water_meters",
 title="How to Find Your Main Water Shutoff Valve",
 seo="Find Your Main Water Shutoff Valve | Plumbing Guide",
 meta="Your main shutoff sits where water enters the home. Find it by home type, close it by valve type, and test it yearly before an emergency does.",
 alt="Illustration of a main water shutoff ball valve and gate valve beside a water meter where supply enters a house",
 intro="Knowing your main water shutoff is the single best preparation for a burst pipe. In US homes it sits where the supply line enters the building. Find it on a calm day, test it, and label it. This is first-step information only. This site does not claim emergency availability.",
 quick="Look where the water line enters the home: basement front wall, crawl space, garage, utility room or near the water heater. A lever closes with a quarter turn across the pipe. A round wheel closes clockwise until it stops.",
 glance=T("Where to look first, by home type", ["Home type", "Look first", "Also check"],
  [["Basement", "Front wall facing street, near meter", "Utility or laundry room"],
   ["Crawl space", "Just inside access hatch", "Utility closet above line entry"],
   ["Slab, no basement", "Garage or utility room", "Closet access panel, near heater"],
   ["Warm climate", "Exterior wall or ground box", "Near meter at property line"],
   ["Condo or apartment", "Unit access panel or closet", "Near water heater or laundry"],
   ["Private well", "Pipe after pressure tank", "Pump breaker as backup"]]),
 sections=[
  S("Two shutoffs, two owners", [
    "Most homes on city water have two main shutoffs. The house-side valve is yours, where the line enters the home. The meter or curb valve outside often belongs to the water utility. Rules on who may operate the curb valve vary by city.",
    "Use your house-side valve first. It stops water to every fixture inside. It does not stop a leak in the underground line between meter and house. If the meter moves with your main closed, that buried section or the meter itself needs the utility or a professional."]),
  S("Find it by following the pipe", [
    "Start at the water heater and follow the cold line backward. It usually leads toward the entry point. The main pipe is the largest supply pipe in the home. The shutoff sits within a few feet of where it enters through wall or floor.",
    "Check behind access panels in closets and laundry rooms in slab homes. In cold regions the valve is indoors to avoid freezing. In warm regions it may sit outside near a hose tap. Ask the seller, landlord or building manager if you just moved in."],
    bullets=["Largest pipe, near entry point, near meter.", "Cold line backward from the water heater.", "Access panels count: open and look.", "Label it once found, with date tested."]),
  S("Close each valve type correctly", [
    "A ball valve has a lever handle. Lever in line with the pipe means open. A quarter turn, lever across the pipe, means closed. Ball valves are fast and reliable, which is why they suit emergencies.",
    "A gate valve has a round wheel. Turn it clockwise, several full turns, until it stops. Turn firmly, not forcefully. An old gate valve that spins without slowing water has failed inside. Use fixture valves and get it replaced.",
    "If a valve will not move with reasonable hand pressure, stop. Forcing it can snap the stem and turn a drill into a flood. Close the nearest fixture valve instead and book a replacement."],
    T("Valve types at a glance", ["Valve", "Open looks like", "Closed looks like"],
     [["Ball, lever handle", "Lever along the pipe", "Lever across the pipe"],
      ["Gate, round wheel", "Wheel turned fully anti-clockwise", "Wheel clockwise until stop"],
      ["Fixture stop, oval handle", "Handle turned anti-clockwise", "Handle clockwise until stop"] ])),
  S("Shut off, drain, and confirm", [
    "Close the main valve. Then open the lowest cold tap in the home, such as a laundry tub or basement sink. Open one high tap too, so air enters and lines drain. When flow slows to a drip and stops, the main is truly closed.",
    "In a real leak, skip the mop and go to the valve first. Keep away from water near outlets, power strips and appliances. If water is near the electrical panel, keep clear and call for help. Protect people first, property second."]),
  S("Smaller valves that save the day", [
    "Most fixtures have their own stop valve. Toilets have an oval handle behind the bowl. Sinks have a pair of valves underneath. The water heater has a cold valve above it. Laundry boxes have hot and cold valves behind the washer.",
    "Closing one fixture valve keeps the rest of the home running. That matters during a toilet or faucet repair. Test these small valves yearly too. A seized fixture stop discovered mid-repair is a common cause of panic."]),
  S("Turn water back on without a new problem", [
    "Close the taps you opened for draining. Open the main valve slowly. Fast opening can hammer pipes and stir sediment. Then open one cold tap until flow runs steady and clear.",
    "Walk the home and check fixtures, the heater and any repaired joint. Look under sinks with a dry hand. If the heater was drained or its supply was off for long, follow maker steps before restoring heat. Never heat an empty tank."]),
 ],
 example="Illustrative example only: a burst hose flows at an illustrative 5 gallons per minute, about 19 litres. Ten minutes finding the valve means about 50 gallons, 189 litres, on the floor. One minute, because the valve is labelled and tested, means about 5 gallons, 19 litres. Preparation is the whole difference.",
 sources=[("US EPA WaterSense, Fix a Leak Week, checked 1 January 2027", "https://www.epa.gov/watersense/fix-leak-week"),
          ("Ready.gov, home water emergency preparedness, checked 1 January 2027", "https://www.ready.gov/")],
 links=[("services/emergency-plumbing", "Emergency plumbing first steps"), ("services/burst-pipe-emergencies", "Burst pipe emergencies"), ("guides/articles/signs-of-a-hidden-water-leak", "Signs of a hidden water leak")],
 faqs=[("Which way do I turn the main valve?", "A lever turns a quarter turn so it sits across the pipe. A round wheel turns clockwise until it stops. Both are closed positions you can verify at a low tap."),
       ("What if the valve will not move?", "Do not force it. Close the nearest fixture valve, or the meter valve if your utility allows it, and arrange replacement of the seized main valve."),
       ("Can I use the street meter valve?", "Rules vary by city, and that valve often belongs to the utility. Use your house-side valve first and ask your utility about curb valve rules."),
       ("How often should I test the shutoff?", "Once a year is a sensible habit. Close it, confirm flow stops at a low tap, reopen slowly, and note the date on the label."),
       ("Where is the shutoff in an apartment?", "Usually a unit valve behind an access panel, in a utility closet, or near the water heater or laundry. Ask building management if you cannot find it."),
       ("Does closing the main stop a yard leak?", "Not if the leak is between meter and house. If the meter moves with your main closed, contact the utility or a professional about that buried section.")],
))

ARTICLES.append(dict(
 slug="what-affects-whole-house-repiping-cost", cat="Cost & Planning", img="install_steel_pipes",
 title="What Affects Whole-House Repiping Cost?",
 seo="What Affects Repiping Cost? | Plumbing Guide",
 meta="Repiping quotes differ because access, fixture count, material and wall repair differ. Compare written scopes line by line, not headline numbers.",
 alt="Illustration of new supply pipes being routed through open wall framing during a whole-house repipe",
 intro="Two similar US homes can receive very different repiping quotes, and both can be honest. The pipe itself is rarely the main driver. Access, fixture count, material, wall repair and permits decide where a quote lands. This guide explains those drivers only. It publishes no prices, because no universal price is honest.",
 quick="Compare scopes, not totals. Ask every bidder the same questions: which fixtures, which material, how access is gained, whether wall patching and paint are included, and whether permits and inspection are included.",
 glance=T("Repiping cost drivers at a glance", ["Driver", "Why it moves the quote", "Ask this"],
  [["Fixture count", "Each outlet needs pipe, stub-out and valve", "How many fixtures are included?"],
   ["Access and foundation", "Slab and two-story routing is slower", "Where will pipes run?"],
   ["Pipe material", "Copper costs more and joints take longer", "Which material and grade?"],
   ["Wall repair scope", "Patch, texture and paint vary widely", "What finish is included?"],
   ["Permits and inspection", "Rules and fees vary by city", "Who pulls the permit?"],
   ["Hidden conditions", "Rot, mold or old valves surface late", "How are extras approved?"]]),
 sections=[
  S("Fixture count beats floor area", [
    "Repiping price tracks fixtures more than square footage. A fixture is any point water must reach. Count toilets, sinks, showers, tubs, dishwasher, washing machine, hose taps, refrigerator line and water heater connection.",
    "Each fixture needs a run, a stub-out, a shutoff valve and a tested connection. A compact home with three bathrooms can cost more to repipe than a larger home with one. Count your fixtures before requesting quotes. That count makes bids comparable."],
    T("Illustrative fixture count worksheet", ["Fixture", "Illustrative count", "Your count"],
     [["Toilets", "2", ""],
      ["Bathroom sinks", "3", ""],
      ["Showers and tubs", "2", ""],
      ["Kitchen sink and dishwasher", "2", ""],
      ["Washer, hose taps, heater", "4", ""],
      ["Illustrative total", "13 fixtures", ""] ])),
  S("Access is the quiet multiplier", [
    "A one-story home over a basement or crawl space is the straightforward case. Pipes run below the floor through open joists. Openings are fewer and patching is smaller.",
    "A slab home forces new lines through walls, ceilings or attic. Old lines under concrete are usually abandoned in place. A two-story home doubles vertical runs and wall openings. Finished basements and tile bathrooms add protection and repair work.",
    "Ask where new pipes will run and how many openings are expected. A bidder who has thought about routing gives a firmer scope. A bidder who has not is guessing, and the guess becomes your change order."]),
  S("Material changes labor as much as pipe", [
    "PEX is flexible, so it threads through framing with fewer joints. Copper is rigid, so every direction change is a fitting and a joint to make and test. That labor difference usually matters more than the pipe price difference.",
    "Material choice also interacts with water chemistry, freeze risk, sunlight exposure and local code. The cheapest material in the wrong setting is not cheap for long. Our PEX versus copper guide covers that decision in detail."]),
  S("Wall repair is where bids diverge", [
    "Every repipe opens walls or ceilings. Closing them again is a separate scope. Bids handle it three ways: open only, patch to texture, or patch, texture and paint to match. Those are three different jobs wearing one label.",
    "A quote without wall repair looks cheaper and is not. You simply pay another contractor later, plus your own time coordinating. Get the finish level in writing, room by room if tile or wallpaper is involved."],
    bullets=["Open only: you arrange patching and paint.", "Patch to texture: ready for your paint.", "Patch, texture, paint: finished to match.", "Tile and stone: specialist repair, priced apart."]),
  S("Permits, valves and hidden conditions", [
    "Whole-house repiping is permitted work in most US cities. The permit brings an inspection while walls are open. That inspection is your independent check that the new system meets code. Fees and rules vary by jurisdiction, so ask who pulls the permit.",
    "Old shutoff valves, supply connectors and the main entry valve often need renewal during a repipe. So may a water heater near end of life, while walls are open anyway. Agree in advance how extras are priced and approved, in writing, before work starts.",
    "Hidden rot, mold or damaged framing can appear once walls open. No bidder can price what nobody has seen. A fair contract names a contingency process instead of pretending surprises are impossible."]),
  S("How to compare three written quotes", [
    "Give every bidder the same fixture count and the same finish expectation. Then compare line by line: fixtures, material, routing, openings, wall finish, permits, valves, heater work, warranty terms and schedule. The lowest total with the thinnest scope is rarely the lowest final cost.",
    "Ask what is excluded, in writing. Ask how pressure testing is done and whether photos of concealed runs are provided. Keep the final invoice, permit record and pipe material details with your home documents. Future buyers and plumbers will thank you."]),
 ],
 example="Illustrative example only, with no prices: Home A has 9 fixtures, a crawl space and patch-to-texture finish. Home B has 16 fixtures, a slab, two stories and patch, texture and paint. Even with identical pipe material, Home B has more connections, slower routing and a larger finish scope. Different quotes for these homes are expected, not suspicious.",
 sources=[("US Department of Energy, plumbing and water distribution guidance, checked 1 January 2027", "https://www.energy.gov/energysaver/water-heating"),
          ("International Code Council, model plumbing code resources, checked 1 January 2027", "https://www.iccsafe.org/")],
 links=[("guides/articles/pex-vs-copper-pipe-which-to-choose", "PEX vs copper pipe"), ("services/pipe-replacement", "Pipe replacement options"), ("guides/cost/pipe-repair-cost", "Pipe repair cost drivers")],
 faqs=[("Why do repiping quotes vary so much?", "Fixture count, access, material, wall finish and permits differ by home and by bidder scope. Compare written scopes line by line before comparing totals."),
       ("Does a repipe include drywall repair?", "Only if the written scope says so, and to what finish. Open only, patch to texture, and patch with paint are three different scopes."),
       ("Is square footage a good pricing guide?", "No. Fixture count predicts work better. Count every toilet, sink, shower, appliance and hose tap before requesting quotes."),
       ("Are permits needed for repiping?", "In most US cities, yes. Permit and inspection rules vary locally, so confirm who pulls the permit and what inspection stages apply."),
       ("What happens to old pipes?", "They are usually abandoned in place, drained and capped. Removal adds labor and disposal, and some old materials need specialist handling."),
       ("Should the water heater be replaced at the same time?", "Only if its age or condition justifies it. Walls being open can make timing convenient, but it is a separate decision with its own scope.")],
))

ARTICLES.append(dict(
 slug="how-often-to-flush-water-heater-anode-rod", cat="Maintenance", img="laundry_heater",
 title="How Often Should You Flush a Water Heater?",
 seo="How Often to Flush a Water Heater | Plumbing Guide",
 meta="Flush sediment yearly, test the relief valve, and inspect the anode rod every three to four years. Hard water and softeners shorten those intervals.",
 alt="Illustration of a tank water heater with drain valve, anode rod and temperature pressure relief valve labelled",
 intro="Tank water heater maintenance has three jobs: flush sediment, test the safety valve, and inspect the anode rod. Intervals come from the US Department of Energy and heater makers. Hard water and water softeners shorten them. Follow your model manual first, because it governs your warranty.",
 quick="Drain a quart, about 0.95 litres, every three months or flush yearly, per DOE and maker guidance. Test the temperature and pressure relief valve regularly. Inspect the anode rod every three to four years, sooner with a softener.",
 glance=T("Water heater maintenance at a glance", ["Task", "Interval", "Source of guidance"],
  [["Drain sediment, partial", "A quart every 3 months", "US Department of Energy"],
   ["Full flush", "Yearly, more in hard water", "Heater makers, model manual"],
   ["Relief valve check", "Every 6 to 12 months", "DOE and maker guidance"],
   ["Anode rod inspection", "Every 3 to 4 years", "US Department of Energy"],
   ["Anode with softener", "Yearly inspection", "Maker guidance"],
   ["Tankless descaling", "Yearly, more in hard water", "Tankless makers"]]),
 sections=[
  S("Why sediment matters", [
    "Minerals settle on the tank floor as sediment. That layer insulates water from the burner or element. Heating slows, energy use rises, and trapped water pops and rumbles as it boils through the sediment.",
    "Sediment also holds moisture against the tank floor. That speeds corrosion from inside. Rumbling, longer recovery and rusty hot water are the common warnings. Flushing removes loose sediment before it bakes into scale."]),
  S("Flushing schedule and safe method", [
    "DOE guidance suggests draining a quart of water from the tank every three months. That is about 0.95 litres. Maker guidance commonly adds a fuller flush once a year, and more often where water is hard or drain water comes out milky or gritty.",
    "Turn off heat first: gas control to pilot or off per manual, or breaker off for electric. Close the cold supply. Attach a hose to the drain valve and route it to a safe drain. Open a hot tap to let air in, then drain until water runs clear.",
    "Drain water is hot enough to scald. Keep children and pets away, and never drain onto plants or into a septic system without checking local rules. Refill the tank fully and confirm water flows from a hot tap before restoring heat. Heating an empty or part-filled tank damages elements."],
    bullets=["Heat off, cold supply closed, hose routed safely.", "Drain until clear, watching for grit and rust.", "Refill fully before restoring heat.", "Record date and what came out."]),
  S("The anode rod: the tank bodyguard", [
    "Most steel tanks contain a sacrificial anode rod. It corrodes so the tank wall does not. DOE lists inspecting it every three to four years as routine maintenance. With a water softener, makers advise yearly inspection, because softened water consumes rods faster.",
    "Replace the rod when more than 6 inches, about 15 centimetres, of bare core wire shows. Do the same when it has thinned to under half its original diameter, or shows heavy pitting. Running without a working rod shortens tank life and can void warranty terms.",
    "Rod removal needs a large socket, headroom above the tank and a firm grip on a tight fitting. Segmented rods suit low ceilings. If the fitting will not move, stop rather than twisting tank connections. That is a reasonable professional job."]),
  S("Relief valve and temperature checks", [
    "The temperature and pressure relief valve is a safety device. It opens if heat or pressure runs away. Mineral deposits can make it stick. DOE and maker guidance put checks at every six to twelve months, following the manual method for your model.",
    "The discharge pipe must route to a safe, visible drain point. It must never be capped or reduced. A valve that drips steadily, or will not reseat after testing, needs replacement by a qualified professional. Treat a discharging relief valve as a symptom, not a nuisance."]),
  S("Hard water and softeners change intervals", [
    "Hard water loads a tank with sediment and scale faster. Annual flushing may not be enough where drain water stays gritty. Tankless heaters in hard water need descaling on the maker schedule, often yearly or more.",
    "Softened water flips the problem. Sediment falls, but anode rods wear faster. That is why softener homes inspect rods yearly. Know which water you have before copying a neighbor schedule."],
    T("Adjust intervals to your water", ["Your water", "Flush or descale", "Anode inspection"],
     [["Soft to moderately hard", "Yearly full flush", "Every 3 to 4 years"],
      ["Hard to very hard, unsoftened", "Every 6 to 12 months", "Every 2 to 3 years"],
      ["Salt softener fitted", "Yearly, sediment is lower", "Yearly"] ])),
  S("Keep a simple maintenance log", [
    "Write the date, task and findings on a card taped to the heater. Note sediment amount, rod condition and relief valve result. That log turns the next service from guesswork into a trend.",
    "Photograph the data plate with model and serial numbers. Keep the manual with the log. When you sell the home, that record shows care that buyers and inspectors value. When a fault appears, it helps a professional diagnose faster."]),
 ],
 example="Illustrative example only: a tank installed in 2027 gets a quart drained each quarter, a full flush each year, and its first anode inspection in 2030, three years in. With a softener fitted in 2028, anode inspection moves to yearly from 2029. The calendar follows the water, not habit.",
 sources=[("US Department of Energy, Energy Saver, storage water heaters, checked 1 January 2027", "https://www.energy.gov/energysaver/water-heating"),
          ("US Geological Survey, hardness of water, checked 1 January 2027", "https://www.usgs.gov/special-topics/water-science-school/science/hardness-water")],
 links=[("services/water-heater-maintenance", "Water heater maintenance"), ("guides/articles/water-heater-temperature-120-vs-140", "Water heater temperature guide"), ("services/water-heater-repair", "Water heater repair signs")],
 faqs=[("How often should I flush my water heater?", "Drain a quart every three months per DOE, with a fuller yearly flush per maker guidance. Hard water and gritty drain water mean flushing more often."),
       ("What does an anode rod do?", "It corrodes in place of the steel tank wall. Inspect it every three to four years, yearly with a softener, and replace it when core wire shows widely."),
       ("Why does my heater rumble and pop?", "Sediment on the tank floor traps water that boils and pops through it. Flushing removes loose sediment. Heavy scale may need professional attention."),
       ("Can I test the relief valve myself?", "Follow your manual method and interval, commonly every six to twelve months. A valve that drips steadily or will not reseat needs professional replacement."),
       ("Does a tankless heater need flushing?", "Tankless units need descaling of the heat exchanger instead, on the maker schedule. Hard water shortens that interval."),
       ("What if drain water is rusty?", "Rusty water can signal tank corrosion, especially with an old anode rod. Record it, check the rod, and get professional advice before the tank leaks.")],
))

ARTICLES.append(dict(
 slug="when-to-replace-washing-machine-hoses", cat="Leak Prevention", img="bath_washer",
 title="When to Replace Washing Machine Hoses",
 seo="When to Replace Washer Hoses | Plumbing Guide",
 meta="Replace washing machine hoses every five years, braided or not. The rubber core ages from inside under constant pressure, so calendar beats appearance.",
 alt="Illustration of braided stainless and rubber washing machine supply hoses with shutoff valves behind a washer",
 intro="Washing machine hoses sit under full household pressure all day, every day. Not just during a wash. The rubber core ages from inside, so a hose can look fine and still be near failure. Maker and insurer guidance converges on one rule: replace on the calendar, about every five years.",
 quick="Replace both hoses every five years, or at warranty expiry if sooner. Choose braided stainless for kink and abrasion resistance. Write the install date on each hose. Close laundry valves before trips.",
 glance=T("Washer hose rules at a glance", ["Question", "Answer"],
  [["How often replace?", "Every 5 years, both hoses"],
   ["Braided stainless lasts longer?", "Braid resists damage, core still ages"],
   ["Inspect how often?", "Every 6 months, look and feel"],
   ["Replace now if?", "Bulge, rust, cracks, damp, unknown age"],
   ["Before travel?", "Close hot and cold laundry valves"],
   ["New washer fitted?", "Fit new hoses, never reuse old ones"]]),
 sections=[
  S("Why age beats appearance", [
    "Heat, chlorine and constant pressure harden rubber from the inside. The outside can look sound while the liner is brittle. Failure often starts at the metal crimp where hose meets valve, with little or no drip warning.",
    "That is why inspection alone is not enough. A five year calendar, matching common maker guidance, replaces hoses before age risk climbs. If you do not know the age of your hoses, that unknown is itself the answer: replace them and start the clock."]),
  S("Rubber versus braided stainless", [
    "Plain rubber hoses are the basic option. Braided stainless hoses wrap the core in a steel jacket. The braid resists bulging, kinking, puncture and abrasion when the machine is pulled out for cleaning.",
    "The braid does not stop the inner core aging. So braided hoses keep the same replacement calendar. Buy for protection and warranty length, not for a promise of forever. Check couplings are sound metal and washers are included."],
    T("Hose types compared", ["Type", "Strength", "Limit"],
     [["Plain rubber", "Simple, widely available", "Bulges and kinks more easily"],
      ["Braided stainless", "Resists kink and abrasion", "Core still ages, same calendar"],
      ["Braided with auto shutoff", "Valve closes on excess flow", "May miss a small slow leak"] ])),
  S("Warning signs that mean now", [
    "Replace immediately if you see a bulge, blister or soft spot. Do the same for rust at couplings, cracks at the bend, or dampness at either end. A hose stretched tight or kinked behind the machine is also at risk.",
    "Check every six months. Pull the machine out only with help and care for flooring and connections. Feel along each hose and look at both ends with a flashlight. Photograph the date labels while you are there."],
    bullets=["Bulge, blister or soft spot anywhere.", "Rust or mineral crust at couplings.", "Cracks where the hose bends.", "Damp floor, wall or cabinet behind machine.", "Age unknown or past five years."]),
  S("Replace both hoses safely", [
    "Unplug the washer. Close hot and cold laundry valves. Expect some water to spill, so place a bucket and towels first. Undo hoses at the wall, then at the machine. Check inlet screens and rinse grit away.",
    "Fit new washers in each coupling. Thread by hand first so nothing cross-threads. Then add a quarter to half turn with pliers. The rubber washer seals, not brute force. No thread tape is needed on washer-sealed hose couplings.",
    "Open valves slowly. Dry every joint, then watch for five minutes. Run a short fill and check again with a dry finger. Push the machine back leaving slack so hoses do not kink. Write the month and year on each hose."]),
  S("Valves, pans and alarms", [
    "Laundry shutoff valves only help if they work. Exercise them twice a year: close, open, check for weeping at the stem. A single-lever laundry box that shuts both supplies is easy to use before trips.",
    "A drain pan under an upstairs washer routes small leaks to a drain where one is fitted. A battery water alarm on the floor behind the machine catches slow drips early. Neither replaces hose renewal. Together, calendar, valves and alarm cover age, absence and accident."]),
  S("The same rule for other flexible hoses", [
    "Toilet and faucet supply connectors age the same way. So do dishwasher and refrigerator lines. When you replace washer hoses, inspect every flexible connector you can reach. Replace any that are old, corroded or of unknown age, and date the new ones.",
    "Keep a home log with install dates for hoses, heater service and valve tests. Five minutes of records prevents the most common indoor flood in many homes: a pressurised hose nobody remembered."]),
 ],
 example="Illustrative example only: hoses fitted in January 2027 are due in January 2032, five years later, even if they look perfect. A six month check in July 2027 finds no bulge or rust, so they stay. The calendar date, not the July appearance, sets replacement.",
 sources=[("Institute for Business and Home Safety, water damage prevention guidance, checked 1 January 2027", "https://ibhs.org/"),
          ("US EPA WaterSense, Fix a Leak Week, checked 1 January 2027", "https://www.epa.gov/watersense/fix-leak-week")],
 links=[("services/leaking-pipe-repair", "Leaking pipe repair"), ("guides/water-damage-prevention", "Water damage prevention"), ("guides/articles/how-to-find-main-water-shutoff-valve", "Find your main shutoff valve")],
 faqs=[("How often should washer hoses be replaced?", "Every five years for both hoses, or at warranty expiry if sooner. Braided stainless keeps the same calendar because the inner core still ages."),
       ("Are braided hoses burst-proof?", "No. Braid resists kinks and abrasion and can slow a failure, but the rubber core and couplings still age. Calendar replacement still applies."),
       ("Should I turn laundry valves off between washes?", "Closing them after wash day is good practice where valves are easy to reach. At minimum, close them before any trip longer than a weekend."),
       ("Can I reuse hoses on a new washer?", "No. Fit new hoses with new washers when a machine is installed. Old hoses moved to a new machine carry their age risk with them."),
       ("How tight should hose couplings be?", "Hand-tight plus a quarter to half turn with pliers. The rubber washer makes the seal. Overtightening cracks fittings and crushes washers."),
       ("What else should I check behind the washer?", "Shutoff valve operation, inlet screens, drain hose security, floor damp and the standpipe. Photograph hose date labels for your home log.")],
))

ARTICLES.append(dict(
 slug="bathroom-remodel-plumbing-order-of-work", cat="Projects", img="bath_glass_shower",
 title="Bathroom Remodel Plumbing: Order of Work",
 seo="Bathroom Remodel Plumbing Order | Plumbing Guide",
 meta="Bathroom plumbing order runs plan, demolish, rough-in, inspection, waterproofing, tile, then fixtures. Illustrative stages, with permits varying by city.",
 alt="Illustration of a bathroom remodel in stages from exposed rough-in pipes to finished shower and vanity",
 intro="A bathroom remodel succeeds or fails on order of work. Drains, valves and fixture positions lock in early, long before tile and trim appear. This illustrative stage guide shows the plumbing sequence in a typical US remodel. Permits and inspections vary by city, so confirm local rules before demolition.",
 quick="Choose fixtures before demolition. Rough in drains first, then supply and valve bodies. Pass rough inspection before walls close. Waterproof and flood test before tile. Fit fixtures last, then final inspection.",
 glance=T("Illustrative order of work at a glance", ["Stage", "Plumbing content", "Gate before next stage"],
  [["1. Plan and permit", "Fixture list, rough-in dimensions", "Permit issued if required"],
   ["2. Demolition", "Expose framing, subfloor, old pipes", "Repairs identified"],
   ["3. Rough-in", "Drains, vents, supply, valve bodies", "Pressure and drain tests"],
   ["4. Rough inspection", "Inspector sees open walls", "Approval before covering"],
   ["5. Boards and waterproofing", "Membrane, shower flood test", "Test passed before tile"],
   ["6. Tile, paint, fixtures", "Vanity, toilet, trim, glass", "Final inspection"]]),
 sections=[
  S("Choose fixtures before demolition", [
    "The shower valve body sits inside the wall. The toilet drain position fixes where the toilet can sit. Vanity plumbing height depends on the cabinet and basin. All of those decisions happen at rough-in, weeks before finished fixtures arrive.",
    "So the fixture list comes first: tub or shower base, valve and trim family, toilet type, vanity size, faucet style. Keep specification sheets with rough-in dimensions on site. Changing a valve family after walls close means opening finished work."]),
  S("Demolition reveals the real scope", [
    "Strip-out exposes framing, subfloor and old pipework. Hidden leaks often show as stained or soft subfloor around toilets and tubs. Old supply and drain materials become visible, and their condition may widen the scope.",
    "Photograph everything exposed, with measurements. Repair structure and subfloor before new plumbing, because pipes need sound support and correct falls. In older homes, check local rules on lead paint and asbestos before disturbing materials. Those are specialist matters."]),
  S("Rough-in: drains first, then supply", [
    "Drain lines need steady downward slope and have little room for adjustment. So drains and vents go first. Supply lines and the shower valve body follow. A tub or shower base is often set at this stage, because its drain connects from behind or below.",
    "Blocking for grab bars, benches, floating vanities and glass panels goes in while walls are open. So does the exhaust fan housing and duct route, coordinated with electrical work. Water, power and venting share the same cavities, so trades sequence around the pipes."],
    bullets=["Drains and vents set to slope first.", "Supply lines and valve bodies second.", "Tub or shower base drain connected.", "Blocking for bars, bench and glass.", "Fan duct routed to outdoors."]),
  S("Rough inspection is the immovable gate", [
    "Where a permit applies, an inspector checks rough plumbing before anything is covered. Drain systems are commonly tested with water head, and supply lines with pressure, under the adopted local code. Work does not proceed past a failed inspection.",
    "That gate protects you. Concealed joints are proven while they can still be reached. Schedule float around inspection timing, because building departments vary. Closing walls early to save a day can cost a full reopening later."]),
  S("Waterproofing before tile, always", [
    "Tile and grout are not waterproof on their own. The membrane or liner beneath them does that job, especially in showers. Flood testing the shower floor proves the system before tile covers it forever.",
    "Drain position, curb or linear drain choice and floor slope must agree before waterproofing starts. A beautiful tile job over a failed membrane is a demolition job in waiting. Keep test photos with your project records."],
    T("Illustrative stage responsibilities", ["Stage", "Typical lead", "Homeowner decision"],
     [["Fixture selection", "Homeowner and designer", "Valve, toilet, vanity, finishes"],
      ["Rough-in", "Plumber", "Confirm positions on site"],
      ["Inspection", "Building department", "Permit and access"],
      ["Waterproofing", "Tile contractor", "Membrane system choice"],
      ["Fixtures and trim", "Plumber", "Final walkthrough list"] ])),
  S("Fixtures last, then final checks", [
    "Paint commonly happens after tile and before vanity and toilet fitting. Then come cabinet, countertop, sink, faucets, toilet, shower trim and accessories. Shower glass is usually measured after tile, so it arrives later than other fixtures.",
    "Test everything under real use: fill and drain the tub, run the shower, flush repeatedly, check under the vanity with dry paper. Label shutoff valves. Keep valve model numbers, spare cartridges information and inspection records together. This project description is illustrative, not a claim of completed work by this brand."]),
 ],
 example="Illustrative example only: a remodel moves a shower drain 12 inches, about 30 centimetres. That single move affects joist notching rules, drain slope, waterproofing layout and glass measurement. Deciding it at plan stage costs a drawing change. Deciding it after tile costs demolition. Order of work is cost control.",
 sources=[("International Code Council, International Residential Code resources, checked 1 January 2027", "https://www.iccsafe.org/"),
          ("US EPA WaterSense, bathroom fixture efficiency, checked 1 January 2027", "https://www.epa.gov/watersense")],
 links=[("projects/bathroom-plumbing", "Bathroom plumbing project scopes"), ("services/shower-installation", "Shower installation guide"), ("services/toilet-installation", "Toilet installation guide")],
 faqs=[("What comes first in a bathroom remodel?", "Planning and fixture selection, then permit where required, then demolition. Rough plumbing follows once walls are open and positions are fixed."),
       ("Why choose fixtures before demolition?", "Valve bodies, drain positions and toilet rough-in are built into walls early. Fixtures chosen later may not match the concealed work."),
       ("Can walls close before inspection?", "Where a permit applies, no. Rough inspection happens with walls open, and covering work early can require reopening it."),
       ("Is tile waterproof?", "No. Tile and grout shed water but are not the waterproof layer. The membrane beneath, flood tested in showers, does that job."),
       ("When is shower glass measured?", "Usually after tile is finished, so it fits the real opening. That is why glass often arrives after other fixtures."),
       ("Are permits always required?", "Rules vary by city and scope. Moving drains, valves or walls commonly needs a permit. Confirm with your local building department first.")],
))

ARTICLES.append(dict(
 slug="pex-vs-copper-pipe-which-to-choose", cat="Homeowner Decisions", img="copper_pipe_bend",
 title="PEX vs Copper Pipe: Which Should You Choose?",
 seo="PEX vs Copper Pipe Compared | Plumbing Guide",
 meta="PEX is flexible, corrosion-proof and faster to install. Copper is rigid, heat and sunlight tolerant, and recyclable. Water, climate and code decide.",
 alt="Illustration comparing flexible PEX tubing coils with rigid copper pipe lengths and fittings",
 intro="PEX and copper both serve US homes well when installed correctly. PEX is flexible plastic tubing that threads through framing with fewer joints. Copper is rigid metal pipe with a long track record. The right choice depends on water chemistry, freeze risk, sunlight, code and how much wall opening your home allows.",
 quick="Choose PEX for most retrofits, freeze-prone runs and acidic water. Choose copper where sunlight, high heat, rodent risk or local preference dominates. Confirm local code and water conditions before deciding.",
 glance=T("PEX vs copper at a glance", ["Factor", "PEX", "Copper"],
  [["Flexibility", "Bends, fewer fittings", "Rigid, fitting at each turn"],
   ["Corrosion", "Does not corrode", "Can corrode in acidic water"],
   ["Freezing", "Expands, more forgiving", "More likely to split"],
   ["Sunlight and heat", "UV damages it, indoor use", "Tolerates UV and high heat"],
   ["Rodents", "Can be chewed", "Resists chewing"],
   ["Recycling", "Not recyclable as pipe", "Fully recyclable metal"]]),
 sections=[
  S("What each material is", [
    "PEX stands for cross-linked polyethylene. It is flexible tubing joined with crimp, clamp or expansion fittings. Long coils mean fewer joints hidden in walls. Fewer joints mean fewer potential leak points and faster installation.",
    "Copper pipe comes in rigid lengths, commonly Type L or Type M in homes. Joints are soldered or press-fitted. Every direction change needs a fitting. That labor is skilled and slower, but the finished system is hard, heat tolerant and familiar to every inspector."]),
  S("Durability and water chemistry", [
    "Copper life is long in neutral water, often quoted in decades. In acidic or aggressive water, copper can pit and pinhole far sooner. Well water chemistry matters here, so test before choosing metal.",
    "PEX does not corrode or scale internally. Its enemies are sunlight, extreme heat and some chemicals. Stored or installed in direct sun, PEX degrades. Keep it indoors, shielded, and away from flues and heat sources per maker clearances.",
    "Published lifespan estimates vary by source and conditions. Treat any single year figure as an estimate, not a promise. Installation quality, pressure, temperature and water decide real life for both materials."]),
  S("Freeze, pressure and installation", [
    "PEX expands when water inside freezes, then contracts on thaw. That makes it more forgiving in cold walls and crawl spaces. It is freeze-tolerant, not freeze-proof. Fittings and valves can still fail, and insulation remains essential.",
    "Copper splits more readily when trapped water freezes. In cold climates, routing and insulation matter more with copper. Both systems need correct pressure. Excess pressure stresses every joint, valve and appliance connector in the home."],
    T("Choose by condition", ["Your condition", "Lean toward", "Why"],
     [["Acidic well water", "PEX", "No metal corrosion"],
      ["Freeze-prone runs", "PEX, plus insulation", "Expands instead of splitting"],
      ["Sun-exposed or hot areas", "Copper", "UV and heat tolerance"],
      ["Rodent history in walls", "Copper", "Cannot be chewed through"],
      ["Minimal wall opening", "PEX", "Threads through framing"],
      ["Historic or premium spec", "Copper", "Long record, recyclable"] ])),
  S("Cost drivers, without invented prices", [
    "Copper material costs more than PEX, and copper labor takes longer. So copper quotes usually land higher for the same scope. How much higher depends on fixture count, access and wall repair, as our repiping cost guide explains.",
    "Compare written scopes with the same fixtures and finish level. Ask which PEX type and fitting system, or which copper type, is specified. Vague material lines make quotes impossible to compare fairly."]),
  S("Code, fittings and workmanship", [
    "Both materials are accepted in most US plumbing codes, with conditions. Local amendments exist, so confirm with your building department. Fittings must match the pipe system and be installed with the correct tools and gauges.",
    "Workmanship decides more than brand. Supported runs, correct bend radius, protected penetrations and pressure testing protect either material. Photograph concealed runs before walls close. Keep material and fitting records with your home documents."]),
  S("A simple decision path", [
    "Test water chemistry if you are on a well. Map freeze risk and sunlight exposure run by run. Confirm code acceptance. Then price both materials on the identical written scope. Mixed systems are also normal: copper near the heater, PEX for distribution, where code and makers allow.",
    "That sequence turns a material argument into a home-specific decision. It also gives your plumber the facts needed to warrant the work with confidence."]),
 ],
 example="Illustrative example only: a slab home needs 13 fixtures repiped with minimal wall opening. Flexible PEX routes through attic and interior walls with fewer joints. The same home with a sun-exposed exterior run uses copper for that exposed section. One home, two materials, each where it performs best.",
 sources=[("International Code Council, model plumbing code resources, checked 1 January 2027", "https://www.iccsafe.org/"),
          ("US Geological Survey, water quality and hardness guidance, checked 1 January 2027", "https://www.usgs.gov/special-topics/water-science-school")],
 links=[("guides/articles/what-affects-whole-house-repiping-cost", "What affects repiping cost"), ("services/pipe-replacement", "Pipe replacement options"), ("services/frozen-pipe-solutions", "Frozen pipe solutions")],
 faqs=[("Is PEX safe for drinking water?", "PEX made for potable water and installed to code and maker instructions is widely accepted in US homes. Confirm local code and use listed pipe and fittings."),
       ("Which lasts longer, PEX or copper?", "Estimates vary by source and water conditions. Copper has the longer track record in neutral water. Acidic water, sunlight and installation quality change the answer."),
       ("Can PEX go outdoors?", "PEX degrades in sunlight and is for indoor, shielded use. Exposed outdoor runs usually call for copper or another listed material."),
       ("Does PEX handle freezing better?", "Yes, it expands more forgivingly than rigid copper. It is not freeze-proof, and fittings still need insulation and sensible routing."),
       ("Can I mix PEX and copper?", "Often yes, with listed transition fittings and code compliance. Copper near heat sources with PEX distribution is a common pattern."),
       ("Which is cheaper to install?", "PEX usually costs less in material and labor for the same scope. Access, fixtures and wall repair still decide the final quote.")],
))

# Depth supplement: one extra decision section per article, added 1 Jan 2027
# after competitor review showed longer diagnosis and decision coverage.
_EXTRA = {
 "why-does-my-toilet-keep-running": S("Common mistakes that waste a weekend", [
   "Replacing the whole tank kit before testing is the classic mistake. It costs more, disturbs old bolts and seals, and can create a floor leak that did not exist before. Test first, then replace the one failed part.",
   "Buying a flapper by color alone is another. Size and valve style decide fit. So does chain slack after fitting. A correct flapper with a tight chain still leaks, and the owner blames the new part.",
   "Ignoring the shutoff valve is the third mistake. If that valve weeps or will not close, fix it during the same visit. The next repair, yours or a professional, depends on it."],
   bullets=["Test before buying parts.", "Match size and valve style exactly.", "Set chain slack after fitting.", "Prove the shutoff valve works."]),
 "sewer-smell-in-the-house-causes": S("A room-by-room smell log that helps", [
   "Write down room, time, weather and which fixtures ran before the smell. One room after a trip points to a dry trap. Whole-house smell after laundry points to venting. Smell at one toilet base points to its seal.",
   "That log turns a vague complaint into evidence. It helps a professional choose between trap, seal, vent and camera work. It also stops repeat visits that test the same simple cause again.",
   "Note rain as well. Heavy rain can surcharge drains and push gas through weak seals. Seasonal onset in freezing weather can point to a frost-blocked vent opening. Patterns are diagnostic gold."]),
 "water-heater-temperature-120-vs-140": S("Mixing valves, explained plainly", [
   "A thermostatic mixing valve blends hot tank water with cold water. The blend leaves at a set, safer temperature. That lets a tank store hotter for health or capacity reasons while taps stay in the safer range.",
   "Mixing valves need correct sizing, check valves and periodic testing. Scale can affect them in hard water. They are professional fitting and maintenance items in most homes, not set-and-forget hardware.",
   "Point-of-use protection at a bath or shower is another layer. Anti-scald shower valves react to pressure and temperature swings. Layers matter most where children, older adults or care needs are present."]),
 "why-is-my-faucet-dripping": S("Tools and parts to gather first", [
   "Gather shutoff access, a towel, a cup for screws, Allen keys, an adjustable wrench and the correct seal kit before starting. Photograph the faucet and any model markings. That preparation prevents a dismantled sink waiting on a parts run.",
   "Protect the basin finish with a towel. Plug the drain. Keep removed parts in order and orientation. Small springs and seats roll easily and matter greatly.",
   "If shutoff valves are corroded or will not close, stop there. Replace valves first or call a professional. Opening a faucet without reliable isolation risks a flood under the sink."],
   bullets=["Correct seal kit for the exact model.", "Allen keys and adjustable wrench.", "Towel, cup, drain plug, flashlight.", "Photo record at every stage."]),
 "how-to-find-main-water-shutoff-valve": S("Label, photograph and share the location", [
   "Tie a durable tag to the valve: main water shutoff, date tested, direction to close. Photograph it with nearby landmarks. Share that photo with everyone who lives in or cares for the home.",
   "Show a trusted neighbor or house sitter where it is before travel. In a burst, minutes spent searching are gallons on the floor. A labelled valve converts panic into a short, known routine.",
   "Recheck after any plumbing work. Valves get moved, boxed in or replaced during remodels. Update the tag and photo the same week, while the change is fresh."]),
 "what-affects-whole-house-repiping-cost": S("Red flags in a repiping quote", [
   "A quote with no fixture count is a guess. A quote silent on wall finish hides a second contract. A quote that discourages permits or inspection removes your independent check. Each is a reason to pause.",
   "Pressure to sign today, vague material lines and unnamed warranty terms are also warnings. Good scopes survive a night of comparison. They name fixtures, material, routing, finish, permits and exclusions in writing.",
   "Ask for license and insurance details where your state requires them, and verify them through official channels. This site publishes no contractor claims, so your own verification is the safeguard."],
   bullets=["No fixture count or material named.", "Wall finish silent or vague.", "Permits discouraged.", "Exclusions not in writing."]),
 "how-often-to-flush-water-heater-anode-rod": S("Signs maintenance is already overdue", [
   "Rumbling that grows louder, hot water that runs rusty, and recovery that keeps slowing all suggest sediment and corrosion are advanced. Moisture at the tank base is more serious. A tank-body leak usually means replacement, not maintenance.",
   "Do not flush a badly corroded tank hoping to restore it. Flushing can disturb sediment that was plugging pinholes. If age, rust and base moisture agree, get professional advice on replacement timing before a leak chooses the date.",
   "Keep the maintenance log honest about missed years. A professional who knows the gap can judge rod, valve and tank condition with open eyes."]),
 "when-to-replace-washing-machine-hoses": S("Upstairs laundry deserves extra layers", [
   "A washer above finished rooms can damage ceilings, walls and flooring in one failure. That location justifies every layer: braided hoses on calendar, working shutoff valves, a drain pan where fitted, and a water alarm.",
   "Test the alarm when you inspect hoses. Replace its battery on schedule. Confirm the pan drain is clear if one exists. Layers only work when each is maintained.",
   "Close laundry valves before travel without exception upstairs. The habit costs seconds. The failure it prevents is among the most expensive common household water losses."]),
 "bathroom-remodel-plumbing-order-of-work": S("Decisions that lock in at rough-in", [
   "Toilet centerline from the side wall, shower valve height, tub filler position, vanity drain height and grab bar blocking all lock in while walls are open. Clearances and heights follow local code and fixture specifications.",
   "Walk the framed room with tape on the floor before rough-in ends. Stand in the shower footprint. Sit where the toilet will be. Reach for the imagined valve. Bodies find errors that drawings hide.",
   "Record final positions with photos and measurements from fixed corners. That record helps every later trade, and any future repair, find concealed work without exploratory holes."],
   bullets=["Toilet centerline and clearances.", "Shower valve and head heights.", "Vanity drain and supply heights.", "Grab bar and glass blocking."]),
 "pex-vs-copper-pipe-which-to-choose": S("Questions to ask your plumber", [
   "Ask which material and grade is specified, and why it suits your water and climate. Ask which fitting system will be used and how joints are tested. Ask how runs are supported, insulated and protected at penetrations.",
   "Ask what is excluded: wall finish, valves, heater connections, permits. Ask for concealed-run photos before walls close. Those answers reveal workmanship standards better than any material slogan.",
   "Finally, ask how future repairs will access the system. Isolation valves at fixtures, labelled manifolds where used, and records of material and fittings make the next decade of ownership easier."]),
}
for _a in ARTICLES:
    if _a["slug"] in _EXTRA:
        _a["sections"].append(_EXTRA[_a["slug"]])
