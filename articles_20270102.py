# Daily articles, 2 January 2027. US locality primary, metric conversions shown.
# No prices, phone, email, emergency availability, licences or reviews are claimed.
# Illustrative numbers are labelled illustrative.

def S(h, paras, table=None, bullets=None):
    return dict(h=h, paras=paras, table=table, bullets=bullets or [])

def T(caption, headers, rows):
    return dict(caption=caption, headers=headers, rows=rows)

def A(**kw):
    kw.setdefault("date", "2027-01-02")
    kw.setdefault("date_label", "2 January 2027")
    return kw

ARTICLES = []

ARTICLES.append(A(
 slug="high-water-pressure-pressure-reducing-valve", cat="Water Systems", img="manifold_gauges",
 title="High Water Pressure at Home: When You Need a Pressure-Reducing Valve",
 seo="High Water Pressure: PRV Guide | Plumbing",
 meta="Static pressure above 80 psi needs a pressure-reducing valve in US model codes. Learn to measure pressure, spot symptoms and plan the expansion tank.",
 alt="Illustration of a pressure gauge, pressure-reducing valve and expansion tank on a home water line",
 intro="High water pressure feels great in the shower. It quietly punishes hoses, valves, toilet parts and water heaters. In United States homes, the model plumbing codes draw the line at 80 psi static pressure, about 552 kPa. Above that line, an approved pressure-reducing valve, or PRV, belongs on the water service.",
 quick="Measure first. Screw a hose-bib pressure gauge onto an outdoor faucet. Read it with every fixture closed. Above 80 psi static, plan a PRV. Leave a max-hold gauge on overnight to catch the night peak, when street pressure often rises.",
 glance=T("High water pressure at a glance, United States homes", ["Reading or sign", "Meaning", "Next step"],
  [["Static pressure above 80 psi", "Over the model code ceiling", "Plan an approved PRV"],
   ["Banging pipes, water hammer", "Pressure and fast-closing valves", "Measure, then control pressure"],
   ["Toilet parts fail often", "Seals stressed by pressure", "Check static pressure"],
   ["Relief valve drips at heater", "Thermal expansion, closed system", "Expansion tank check"],
   ["Hose or connector bursts", "Weak point found by pressure", "Replace hose, control pressure"]]),
 sections=[
  S("Static pressure, explained plainly", [
    "Static pressure is pressure with nothing flowing. Dynamic pressure is what remains while water runs. Codes limit static pressure because fixtures, hoses and seals sit under it all night, every night.",
    "The International Plumbing Code, IPC Section 604.8, requires an approved PRV where pressure within a building exceeds 80 psi static. The valve must conform to ASSE 1003 or CSA B356 and be installed with a strainer. The Uniform Plumbing Code, UPC Section 608.2, sets the same 80 psi ceiling. Your city adopts an edition with amendments, so local rules govern."]),
  S("Measure before you buy anything", [
    "A hose-bib gauge is a small dial that screws onto an outdoor faucet or laundry tap. Close every fixture. Open the faucet fully. Read the dial. That is your static pressure at that point.",
    "Street pressure changes through the day. It often peaks at night when neighbourhood demand falls. A gauge with a max-hold needle left on overnight records the true peak. One daytime reading can miss the problem."],
    bullets=["Gauge on an outdoor faucet or washer tap.",
             "All fixtures closed for the static reading.",
             "Max-hold needle left overnight for the peak.",
             "Note date, time and reading in a home log.",
             "Repeat after any PRV adjustment."]),
  S("Symptoms pressure leaves behind", [
    "Water hammer bangs when washing machines and dishwashers snap valves shut. Toilet fill valves and flappers wear early. Faucet cartridges drip sooner. Supply hoses bulge and, in the worst case, burst while the house is empty.",
    "None of these symptoms proves high pressure alone. Each has other causes. That is why the gauge reading comes first. Symptoms plus a reading above 80 psi make the case clearly."],
    T("Symptom or test", ["What you see", "Pressure link", "Confirm by"],
     [["Banging on valve shutoff", "Strong", "Static and overnight readings"],
      ["Frequent toilet part failure", "Moderate", "Static reading at hose bib"],
      ["Heater relief valve dripping", "Expansion in closed system", "Pressure plus expansion check"],
      ["Short hose and seal life", "Moderate", "Static reading, hose age"],
      ["No symptoms, reading 95 psi", "Silent over-pressure", "Gauge is the evidence"]])),
  S("What a PRV does and where it sits", [
    "A PRV is a spring-loaded valve on the incoming water service. It holds downstream pressure at a set point, whatever the street supplies. Many models leave the factory set near 50 psi, about 345 kPa, adjustable within a stated range.",
    "Placement matters. The valve belongs where it protects the whole house, with a strainer, shutoff valves and access for service. Outdoor hose lines are sometimes left unreduced where code allows. A qualified plumber sizes the valve to your flow needs, not just pipe diameter."]),
  S("The expansion tank connection", [
    "A PRV generally stops water flowing back to the street. Your home becomes a closed system. When the water heater heats a tank of water, that water expands. With nowhere to go, pressure spikes until something relieves it.",
    "That something is often the heater relief valve, dripping after each heating cycle. An expansion tank on the cold line absorbs the growth. IPC Section 607.3 requires thermal expansion control where a PRV, check valve or backflow preventer closes the system. Plan both devices in one visit."]),
  S("Setting and checking the result", [
    "After fitting, measure downstream static pressure at a hose bib or laundry tap. Confirm the set point holds overnight with a max-hold gauge. Run several fixtures together and watch dynamic pressure. A valve set too low or sized too small starves showers when laundry runs.",
    "Record the set point, valve model and date. PRVs age. Seats wear and pressure can creep upward over years. A yearly gauge check catches creep before hoses do."]),
  S("When to call a professional", [
    "Cutting into the main service, soldering or pressing large fittings, and setting pressure for the whole house is professional work in most homes. So is diagnosing relief valve discharge, which can also signal a failed valve or overheating.",
    "Call promptly if a hose has burst, pressure reads far above 80 psi, or the relief valve discharges heavily. Close the main shutoff if water is uncontrolled. This site gives information only and claims no emergency availability."]),
 ],
 example="Illustrative example only: your overnight max-hold gauge reads 105 psi, about 724 kPa. The ceiling is 80 psi. Excess is 25 psi, about 31 percent over the limit. A PRV set near 55 psi would cut static pressure by 50 psi. Your real numbers come from your own gauge readings.",
 sources=[("IPC Section 604.8, pressure-reducing valve requirement, checked 2 January 2027", "https://codes.iccsafe.org/s/IPFGC2021P1/chapter-6-water-supply-and-distribution/IPFGC2021P1-Pt02-Ch06-Sec604.8"),
          ("PRV code comparison, IPC and UPC, checked 2 January 2027", "https://expertce.com/learn-articles/pressure-reducing-valve/")],
 links=[("water-systems/water-pressure-solutions", "Water pressure solutions"), ("guides/articles/what-causes-low-water-pressure", "What causes low water pressure"), ("guides/articles/how-to-find-main-water-shutoff-valve", "Find your main shutoff valve")],
 faqs=[("What water pressure is too high for a house?", "Above 80 psi static, about 552 kPa, exceeds US model code ceilings. Measure with a hose-bib gauge, including an overnight peak reading."),
       ("What does a pressure-reducing valve do?", "It holds house pressure at a set point regardless of street pressure. Many ship set near 50 psi and adjust within a stated range."),
       ("Why did my relief valve start dripping after a PRV?", "The PRV closes the system. Heated water expands with nowhere to go. An expansion tank absorbs that growth."),
       ("Can high pressure burst washing machine hoses?", "Yes. Hoses and seals sit under static pressure constantly. Age plus over-pressure is a common burst combination."),
       ("Where do I measure home water pressure?", "On an outdoor faucet or laundry tap with a hose-bib gauge, all fixtures closed. Leave a max-hold gauge overnight for the peak."),
       ("How often should a PRV be checked?", "Check downstream pressure yearly with a gauge. Seats wear and set pressure can creep upward over time.")],
))

ARTICLES.append(A(
 slug="hard-water-softener-vs-conditioner", cat="Water Systems", img="faucet_droplets",
 title="Hard Water Explained: Softener vs Conditioner, and How to Read Your Number",
 seo="Hard Water: Softener vs Conditioner",
 meta="USGS classes water hard above 120 mg/L. A softener removes hardness minerals. A conditioner only changes scale behaviour. Read your number first.",
 alt="Illustration of hard water scale in a kettle beside a softener tank and hardness test",
 intro="Hard water carries dissolved calcium and magnesium. It spots glass, scales kettles and heater elements, and fights soap. It is a nuisance, not a health hazard, and no federal limit sets a hardness level. The right treatment depends on your measured number, not a sales demonstration.",
 quick="Get your hardness number first, from your utility report or a lab test. USGS classes 121 to 180 mg/L as hard and above 180 as very hard. A salt softener removes the minerals. A salt-free conditioner leaves them in and only changes how scale forms.",
 glance=T("Hard water at a glance, United States", ["USGS class", "mg/L as calcium carbonate", "Grains per gallon"],
  [["Soft", "0 to 60", "0 to about 3.5"],
   ["Moderately hard", "61 to 120", "About 3.6 to 7.0"],
   ["Hard", "121 to 180", "About 7.1 to 10.5"],
   ["Very hard", "Above 180", "Above about 10.5"]]),
 sections=[
  S("Reading your hardness number", [
    "Reports use milligrams per litre, mg/L, which equals parts per million, ppm, for hardness. Softener makers use grains per gallon, gpg. Divide mg/L by 17.1 to get gpg. Multiply gpg by 17.1 to get mg/L.",
    "The US Geological Survey, USGS, classes 0 to 60 mg/L as soft. It classes 61 to 120 as moderately hard, 121 to 180 as hard, and above 180 as very hard. EPA WaterSense guidance says water above 120 mg/L may benefit from softening, and softeners are often recommended above 180 mg/L."]),
  S("What hard water does in a home", [
    "Heated hard water drops scale on elements, heat exchangers and shower heads. Soap forms scum instead of lather. Glass spots as droplets dry. Appliances work harder through insulated scale layers.",
    "Scale is the real cost driver, not drinking quality. Tankless heaters and boilers are especially sensitive because narrow passages clog. Annual descaling duties in maker manuals exist largely because of hardness."],
    bullets=["White scale on kettles, heads and aerators.",
             "Soap scum and dull laundry despite detergent.",
             "Spotted glassware after dishwasher cycles.",
             "Rumbling or slow recovery in water heaters.",
             "Reduced flow at shower heads over time."]),
  S("Salt softeners: true removal", [
    "An ion-exchange softener swaps calcium and magnesium for sodium or potassium on a resin bed. When the resin fills, the unit regenerates with brine and flushes hardness to a drain. The water leaving is genuinely soft.",
    "Trade-offs are real. The unit needs salt, a drain, power for the control valve, and space. It adds a small amount of sodium to water. It does not treat other contaminants. Look for NSF/ANSI 44 certification for hardness reduction claims."]),
  S("Salt-free conditioners: scale behaviour only", [
    "Conditioners, often template-assisted crystallisation, change how minerals form crystals. Scale sticks less readily. The calcium and magnesium remain in the water. Tests still read hard, soap behaviour changes little, and spotting can continue.",
    "That can still suit homes that want less scale without salt, drain or regeneration water. Maker limits on iron, manganese, pH and hardness are strict. Match the specification sheet to your lab report before believing any claim."],
    T("Softener versus conditioner", ["Question", "Salt softener", "Salt-free conditioner"],
     [["Removes hardness minerals", "Yes", "No"],
      ["Soap lather improves", "Yes", "Little change"],
      ["Needs salt and drain", "Yes", "No"],
      ["Scale reduction", "Strong, by removal", "Behaviour change, varies"],
      ["Test reads soft after", "Yes", "No, still hard"]])),
  S("Sizing from grains, not guesswork", [
    "Softener capacity is rated in grains removed before regeneration. Daily load is hardness in gpg multiplied by gallons used per day. Household size and habits set the gallons. Iron in well water adds load and can foul resin.",
    "Undersized units regenerate constantly and waste salt and water. Oversized units waste money and space. A lab report covering hardness, iron, manganese and pH is the honest starting point, especially on private wells."]),
  S("Where softened water should and should not go", [
    "Many homes soften indoor water and leave outdoor hose lines unsoftened. Gardens do not need soft water, and salt load on soil is unwelcome. A separate unsoftened kitchen tap suits people watching sodium intake.",
    "Check appliance maker guidance before softening everything. Some equipment prefers a minimum mineral content. A qualified installer plans bypass valves so the system can be serviced without shutting down the house."]),
  S("When to call a professional", [
    "Well water with iron, manganese, acidity or bacteria needs treatment design in the right order. Softener resin fouls quickly when iron is untreated. Pressure loss, drain routing and backflow rules also need local knowledge.",
    "Test first, then design. Any seller who will not work from your lab numbers is selling equipment, not solving water. Keep the report and settings record with your home documents."]),
 ],
 example="Illustrative example only: your report says 205 mg/L. Divide by 17.1 to get about 12.0 gpg, very hard on the USGS scale. At an illustrative 240 gallons a day, daily load is 12 times 240, which is 2,880 grains a day. Sizing starts from that load, not from house size alone.",
 sources=[("USGS hardness classes and conversion summary, checked 2 January 2027", "https://hardnessplan.com/calculators/water-hardness-converter/"),
          ("Hard water treatment comparison summary, checked 2 January 2027", "https://filterbrief.com/what-is-hard-water/")],
 links=[("water-systems/water-filtration", "Water filtration options"), ("guides/articles/how-often-to-flush-water-heater-anode-rod", "Water heater flushing and anode rods"), ("guides/articles/why-is-my-faucet-dripping", "Why is my faucet dripping")],
 faqs=[("What hardness level needs a softener?", "It is a choice, not a rule. EPA guidance says above 120 mg/L may benefit, and softeners are often recommended above 180 mg/L."),
       ("Is hard water bad for health?", "Hardness is calcium and magnesium. EPA and USGS treat it as a nuisance, not a health concern, with no federal hardness limit."),
       ("Does a salt-free conditioner soften water?", "No. It changes scale behaviour while minerals remain. Tests still read hard and soap lather changes little."),
       ("How do I convert mg/L to grains per gallon?", "Divide mg/L by 17.1. For example, 171 mg/L is 10 grains per gallon, hard on the USGS scale."),
       ("Does a softener remove other contaminants?", "No. It treats hardness. Other concerns need testing and treatment designed for that contaminant."),
       ("Should outdoor taps be softened?", "Usually not. Gardens do not need soft water. Many homes keep hose lines unsoftened and soften indoor supply only.")],
))

ARTICLES.append(A(
 slug="garbage-disposal-humming-jammed-reset", cat="Plumbing Services", img="kitchen_sink_black",
 title="Garbage Disposal Humming but Not Spinning? Jam, Reset and Safe Checks",
 seo="Disposal Humming: Jam and Reset Fix",
 meta="A humming disposal is usually jammed, not dead. Cut power, free the flywheel with the hex wrench, clear the jam safely, then reset. Never reach inside.",
 alt="Illustration of a garbage disposal unit under a sink with reset button and hex wrench",
 intro="A garbage disposal that hums but does not spin is usually jammed. A bone fragment, fruit stone, bottle cap or utensil has wedged the grinding plate. The motor strains, the thermal overload trips, and the unit goes silent. Most jams clear in minutes with power off and the right wrench.",
 quick="Switch the disposal off. Unplug it or switch off its breaker. Turn the flywheel from below with the hex wrench in the bottom socket. Remove the object with tongs, never fingers. Press the red reset button, restore power, run cold water and test.",
 glance=T("Disposal symptoms at a glance", ["Symptom", "Likely cause", "First move"],
  [["Hums, does not spin", "Jammed grinding plate", "Power off, hex wrench below"],
   ["Silent, no hum", "Overload tripped or no power", "Check reset, plug and breaker"],
   ["Spins, drains slowly", "Partial clog in trap or branch", "Clear trap, check drain line"],
   ["Leaks under sink", "Flange, gasket or hose fault", "Dry, watch, identify source"],
   ["Grinds with loud rattling", "Hard object inside chamber", "Power off, remove with tongs"]]),
 sections=[
  S("Safety rules that never bend", [
    "Never put a hand into a disposal chamber. The grinding plate has sharp impellers, and a jam can release suddenly. Use tongs, pliers or a flashlight and patience instead.",
    "Power isolation comes before any tool. Unplug the unit under the sink. If it is hardwired, switch off the breaker and confirm the switch does nothing. Keep the wall switch off while you work below."],
    bullets=["Power off and unplugged, or breaker off.",
             "No hands inside the chamber, ever.",
             "Tongs or pliers for objects, flashlight to see.",
             "Hex wrench from below to free the plate.",
             "Cold water running during any test grind."]),
  S("Free the jam from below", [
    "Most disposals have a hex socket in the centre of the bottom housing. Insert the offset hex wrench supplied with the unit, commonly 1/4 inch. Work it back and forth. The grinding plate should break free and turn a full circle both ways.",
    "If no wrench came with the unit, a standard hex key of the right size fits many models. Check your maker manual for size. Forcing the wrong tool rounds the socket and turns a small job into a replacement."]),
  S("Remove the object from above", [
    "With power still off, shine a flashlight into the chamber. Grip the object with tongs or long pliers and lift it out. Bones, stones, caps, glass and cutlery are the usual culprits.",
    "Turn the plate again from below after removal. It should rotate freely with no scraping catch. A plate that still binds may have a bent impeller or damaged bearing. That is professional or replacement territory."]),
  S("Reset, restore and test", [
    "The reset button sits on the bottom housing, usually red. Press it firmly. It clicks if the overload had tripped. Restore power, run cold water, then switch the disposal on for a few seconds.",
    "Cold water matters during grinding. It solidifies fats so they chop and flush instead of coating the drain. Run water a few seconds after grinding stops to clear the branch line."],
    T("Reset outcomes", ["Result", "Meaning", "Next step"],
     [["Runs and drains freely", "Jam cleared", "Resume normal use, cold water"],
      ["Hums again at once", "Jam remains or motor fault", "Power off, recheck plate freedom"],
      ["Trips reset repeatedly", "Overload, damage or wiring", "Professional diagnosis"],
      ["Runs but leaks", "Seal or connection fault", "Identify leak source dry"],
      ["Silent after reset", "Power or motor failure", "Check plug, breaker, then pro"]])),
  S("What should never go down a disposal", [
    "Grease and cooking fat coat drain walls and cause clogs beyond the unit. Fibrous waste like celery, corn husks and onion skins wraps impellers. Expandable foods like rice and pasta swell in traps. Coffee grounds pack into sludge.",
    "Bones, fruit stones, shells and glass damage the plate and chamber. A disposal handles soft food scraps with cold water. It is not a trash compactor, and treating it as one shortens its life sharply."]),
  S("Slow draining is a different fault", [
    "A disposal that spins freely but drains slowly points downstream. The trap under the sink, the branch line, or a shared kitchen drain may be partly clogged with fat and food sludge.",
    "Clearing the trap is homeowner work with a bucket, towels and care for slip-joint washers. Recurring slow drains across several fixtures point deeper, to branch or main line problems that need professional equipment."]),
  S("When to call a professional", [
    "Call a qualified plumber or appliance professional if the plate will not free. Do the same if the reset trips repeatedly, the housing leaks, or wiring is damaged. A cracked or corroded chamber means replacement, not repair.",
    "Age matters too. A unit that jams weekly, rattles loudly and leaks at seals is telling its story. Replacement during a planned visit beats a flooded cabinet during a dinner party."]),
 ],
 example="Illustrative example only: the disposal hums, then trips silent. Power off, hex wrench turns the plate a quarter turn, then it frees with a click. Tongs lift out a bottle cap. Reset pressed, cold water running, the unit grinds cleanly. Total hands-on time is about ten minutes, and no hand entered the chamber.",
 sources=[("Maker jam-clearing method summary, InSinkErator instructions, checked 2 January 2027", "https://sinkmend.com/guides/garbage-disposal-not-working-reset-unjam/")],
 links=[("services/kitchen-plumbing", "Kitchen plumbing options"), ("guides/articles/why-are-your-drains-clogging", "Why are your drains clogging"), ("drainage-sewer/drain-cleaning", "Drain cleaning methods")],
 faqs=[("Why does my garbage disposal hum but not spin?", "The grinding plate is usually jammed by a hard object. Power off, free it with the hex wrench below, remove the object with tongs."),
       ("Where is the disposal reset button?", "On the bottom housing, usually red. Press it after clearing a jam. Repeated tripping means a deeper fault."),
       ("Can I reach in to clear a jam?", "Never. Impellers are sharp and jams release suddenly. Use tongs or pliers with power isolated."),
       ("Why run cold water when grinding?", "Cold water solidifies fats so they chop and flush. Hot water melts fat that coats drain walls downstream."),
       ("What foods damage a disposal?", "Bones, stones, shells, glass, fibrous waste, expandable rice and pasta, coffee grounds and poured grease."),
       ("When should a disposal be replaced?", "Cracked or leaking housing, repeated jams and trips, loud bearing noise, or a plate that will not free all point to replacement.")],
))

ARTICLES.append(A(
 slug="low-shower-pressure-one-shower", cat="Plumbing Services", img="shower_glass",
 title="Low Shower Pressure in One Shower Only: Head, Cartridge or Valve?",
 seo="Low Shower Pressure, One Shower",
 meta="One weak shower with strong taps elsewhere points to the shower head, cartridge or stops. Test in order before opening walls or blaming the supply.",
 alt="Illustration of a shower head, cartridge and isolation stops causing low shower pressure",
 intro="When one shower runs weak but every other tap is strong, the house supply is rarely the problem. The fault sits in that shower: a scaled head, a clogged cartridge, partly closed stops, or a kinked hose. Testing in order finds it without opening walls.",
 quick="Remove the shower head and run the open pipe. Strong flow means the head is scaled or restricted. Weak flow means look at the cartridge, stops and supply to that valve. That single test splits the problem in half.",
 glance=T("One weak shower at a glance", ["Test result", "Likely cause", "Next step"],
  [["Strong flow, head removed", "Scaled or restricted head", "Descale or replace head"],
   ["Weak flow, head removed", "Cartridge, stops or supply", "Check stops, then cartridge"],
   ["Hot weak, cold strong", "Hot side restriction or heater", "Check hot stop and cartridge"],
   ["Pressure drops when others run", "Supply or sizing limit", "Whole-house pressure check"],
   ["Weak since remodel", "Debris, reversed or wrong parts", "Flush lines, verify cartridge"]]),
 sections=[
  S("The head-off test that splits the problem", [
    "Unscrew the shower head by hand or with a protected wrench. Point the open arm into the tub or shower tray. Open the valve fully. A strong, full stream clears the supply and valve. The head was the restriction.",
    "A weak stream with the head off clears the head. Attention moves to the valve cartridge, integral stops, and the pipework feeding that shower. Two minutes of testing saves buying the wrong part."]),
  S("Scaled heads and flow restrictors", [
    "Hard water scale blocks the small nozzles of modern heads. Flow falls gradually, spray patterns distort, and some jets stop entirely. Soaking the head in vinegar or a maker-approved descaler dissolves light scale. Rubbing flexible nozzles clears deposits by hand.",
    "Flow restrictors are fitted by design to save water. Removing them may break local rules and usually disappoints if scale is the real fault. A head that stays weak after descaling, with strong open-pipe flow, is a replacement candidate."],
    bullets=["Descale head, then retest spray pattern.",
             "Check the small inlet screen for grit.",
             "Inspect handheld hose for kinks and crushed lining.",
             "Confirm diverter fully switches to shower.",
             "Compare with a known-good head if available."]),
  S("Cartridges, screens and pressure balance", [
    "Shower cartridges meter hot and cold through small ports. Grit after plumbing work, scale, and worn seals restrict those ports. Many cartridges have inlet screens that clog first. Cleaning or replacing the cartridge restores flow when the head test points inward.",
    "Pressure-balance cartridges also react to supply differences. If hot pressure is far lower than cold, the spool shifts and cuts flow. That behaviour protects against scalding but can feel like a fault. Measure both sides before condemning the valve."]),
  S("Stops, valves and hidden restrictions", [
    "Many shower valves have integral stops behind the trim, small screwdriver valves on hot and cold inlets. A stop left half closed after service starves one side. Remodel debris, solder blobs and kinked flexible connectors do the same.",
    "Access decides the route. Trim removal is homeowner work with care. Opening tiled walls is not. Exhaust head, screen, stop and cartridge checks before anyone reaches for a saw."],
    T("Order of checks", ["Step", "Check", "Tools"],
     [["1", "Head-off flow test", "Hand or protected wrench"],
      ["2", "Head descale and inlet screen", "Vinegar soak, soft brush"],
      ["3", "Diverter and hose inspection", "Flashlight, hands"],
      ["4", "Integral stops fully open", "Screwdriver, trim removal"],
      ["5", "Cartridge screens and cartridge", "Maker instructions, isolation"]])),
  S("Hot-only weakness", [
    "Weak hot with strong cold at one shower points to the hot path. Suspects are a partly closed hot stop, a clogged hot screen, or a heater problem. If every hot tap is weak, look at the water heater, its valves and any mixing valve instead.",
    "Tankless heaters add a twist. Low flow may fail to trigger heating, giving cold weak showers. Scale in the heat exchanger restricts flow further. Maker descaling schedules exist for exactly this failure."]),
  S("Worked example: reading the tests", [
    "Illustrative example only. A shower fills a bucket slowly. Head removed, the open arm fills the same bucket three times faster. The valve and supply are healthy. The head, scaled white at the nozzles, is the restriction.",
    "Descaling restores most jets. Two nozzles stay blocked and the spray still skews. Replacement head fitted, flow matches the open-pipe test. No wall was opened, and no cartridge was bought on a guess."]),
  S("When to call a professional", [
    "Call a qualified plumber if flow stays weak with the head off and stops open. Do the same if the cartridge is seized or walls must open. Scald protection settings and local code also belong in professional hands.",
    "Sudden pressure loss across the whole house is a different problem. Check the main valve, pressure-reducing valve and meter area, and read the whole-house pressure guide linked below."]),
 ],
 example="Illustrative example only: bucket test at the shower head takes 60 seconds to reach a marked line. Head removed, the open arm reaches the same line in 20 seconds. Flow at the pipe is about three times the flow through the head. The head, not the house supply, is the restriction.",
 sources=[("US EPA WaterSense showerheads, 2.0 gpm label limit, checked 2 January 2027", "https://www.epa.gov/watersense/showerheads")],
 links=[("guides/articles/what-causes-low-water-pressure", "What causes low water pressure"), ("services/shower-installation", "Shower installation options"), ("guides/articles/hard-water-softener-vs-conditioner", "Hard water: softener vs conditioner")],
 faqs=[("Why is only one shower weak?", "The fault is local: scaled head, clogged cartridge screens, partly closed stops or a kinked hose. Strong taps elsewhere clear the house supply."),
       ("How do I test a shower head?", "Remove it and run the open pipe. Strong flow condemns the head. Weak flow points to cartridge, stops or supply."),
       ("Does hard water reduce shower pressure?", "Yes. Scale blocks head nozzles and cartridge ports gradually. Descaling restores light cases; heavy scale may need replacement."),
       ("Why is hot water weak but cold strong in my shower?", "A hot-side restriction: partly closed stop, clogged screen, cartridge fault, or heater and mixing valve issues."),
       ("Should I remove the flow restrictor?", "Usually no. It may break local rules and rarely fixes scale or cartridge faults. Find the real restriction first."),
       ("When does a weak shower need a plumber?", "Weak flow with head off and stops open, seized cartridge, or any fix needing tiled walls opened.")],
))

ARTICLES.append(A(
 slug="toilet-flush-weak-rim-jets-water-level", cat="Plumbing Services", img="toilet_small",
 title="Toilet Flushes Weakly but Does Not Clog: Rim Jets, Water Level and Flapper Timing",
 seo="Weak Toilet Flush: Causes and Fixes",
 meta="A weak flush with no clog usually means low tank level, blocked rim jets or a flapper closing early. Check all three before replacing the toilet.",
 alt="Illustration of a toilet tank water level, rim jets and flapper timing during a weak flush",
 intro="A toilet that flushes weakly, swirls slowly and needs two attempts is not always clogged. Often the tank delivers too little water, too slowly. Low water level, blocked rim jets and a flapper that drops early are the usual causes. Each is checkable in minutes.",
 quick="Check tank water level against the mark inside the tank. Watch one flush with the lid off. The flapper should stay up until most water leaves. Clean rim jets under the bowl rim. Those three checks explain most weak flushes.",
 glance=T("Weak flush at a glance", ["What you see", "Likely cause", "First check"],
  [["Tank level below mark", "Float set low or fill fault", "Adjust float to marked line"],
   ["Flapper drops at once", "Chain or flapper timing fault", "Watch flush, lid off"],
   ["Swirl weak, jets uneven", "Rim jets scaled or blocked", "Clean jets under rim"],
   ["Bowl level low at rest", "Refill tube or trap issue", "Check refill tube clip"],
   ["Gurgles, other drains slow", "Drain or vent problem", "Professional drain diagnosis"]]),
 sections=[
  S("How a flush gets its power", [
    "Flush power is volume delivered fast. Tank water rushes through the flush valve into the bowl. Rim jets push water around the bowl wall. A jet at the bottom, on many designs, pushes waste toward the trap. The siphon then empties the bowl.",
    "Starve any part and the flush weakens. Too little tank water, a flapper closing early, or blocked jets all cut the surge. A partial drain clog can mimic the same symptom, which is why checks run in order."]),
  S("Tank water level: the first check", [
    "Most tanks carry a marked water line inside. Resting level should sit at that mark, below the overflow tube top. A float set low, a sticking fill valve, or a slow leak past the flapper leaves the tank short before the flush even starts.",
    "Adjust the float by its maker method, a screw, clip or float arm bend on older valves. Raise in small steps and test. Level above the overflow top wastes water constantly, so the mark is the target, not maximum."],
    bullets=["Resting level at the marked line.",
             "Level below overflow tube top.",
             "Refill tube clipped at overflow, not pushed deep.",
             "Bowl refills to its normal resting level.",
             "No ghost refilling between flushes."]),
  S("Flapper timing: staying up long enough", [
    "The flapper must float open while the tank empties. A waterlogged flapper, a chain that is too long and tangles, or a handle held and released oddly can drop it early. The flush then delivers half a tank and stalls.",
    "Watch one flush with the lid off. Note how far the tank level falls before the flapper seats. Replace a stiff, warped or sinking flapper. Match the flush valve size, commonly 2 inch or 3 inch, about 51 or 76 mm."]),
  S("Rim jets and the bowl water path", [
    "Rim jets are the small holes under the bowl rim. Hard water scale narrows them. Flow that should swirl strongly dribbles instead. A small mirror and flashlight reveal white scale rings around jet openings.",
    "Clean jets gently with a suitable brush or pick, following maker guidance. Avoid harsh chemicals in the tank, which damage seals. Severe scale inside the rim channel may need professional descaling or, in old bowls, replacement."],
    T("Weak flush checks in order", ["Check", "Pass sign", "Fix if failed"],
     [["Tank level", "At marked line", "Adjust float, repair fill valve"],
      ["Flapper timing", "Stays up as tank empties", "Chain slack, new flapper"],
      ["Rim jets", "Even strong swirl", "Descale jets gently"],
      ["Bowl refill", "Normal resting bowl level", "Refill tube position"],
      ["Drain behaviour", "No gurgle, others drain well", "Drain or vent diagnosis"]])),
  S("Bowl level and the refill tube", [
    "After flushing, the refill tube tops the bowl back to its trap level. A tube clipped wrongly, kinked, or pushed deep into the overflow can siphon tank water or underfill the bowl. A low bowl level weakens the next flush start.",
    "Clip the tube at the top of the overflow tube as the maker directs. Watch a full cycle. Bowl level should return to the same resting point every time."]),
  S("Worked example: half a tank, half a flush", [
    "Illustrative example only. A tank holds about 1.6 gallons per flush by design, about 6 litres. The flapper drops when the level has fallen only halfway. Delivered volume is roughly 0.8 gallons, about 3 litres, at falling speed.",
    "That half-delivery explains the lazy swirl and second flush. A new correctly sized flapper stays up for the full drop. Same toilet, same drain, full flush restored. Timing, not the bowl, was the fault."]),
  S("When the drain is the real problem", [
    "Gurgling, rising bowl water, slow drains elsewhere, or weakness that worsens with paper point beyond the tank. A partial clog in the toilet trap, branch drain or vent system needs proper clearing equipment.",
    "Call a qualified plumber if plunging fails, sewage appears, the toilet rocks, or water reaches the floor. Wax ring and flange faults hide under the base and damage subfloors quietly."]),
 ],
 example="Illustrative example only: tank level sits 1 inch, about 25 mm, below the mark, and the flapper drops at half-empty. Two small faults stack into one weak flush. Float adjusted to the mark and a new flapper fitted, the same toilet clears in one flush. Check level and timing before pricing a new toilet.",
 sources=[("US EPA WaterSense, residential toilets, checked 1 January 2027", "https://www.epa.gov/watersense/residential-toilets")],
 links=[("guides/articles/why-does-my-toilet-keep-running", "Why does my toilet keep running"), ("services/toilet-installation", "Toilet installation options"), ("guides/articles/hard-water-softener-vs-conditioner", "Hard water and scale explained")],
 faqs=[("Why does my toilet flush weakly but not clog?", "Usually low tank level, blocked rim jets, or a flapper closing early. The tank delivers too little water, too slowly."),
       ("How high should tank water be?", "At the marked line inside the tank, below the overflow tube top. Adjust the float in small steps and test."),
       ("How do I clean toilet rim jets?", "Gently, with a brush or pick under the rim, following maker guidance. Avoid harsh in-tank chemicals that damage seals."),
       ("Can a flapper cause a weak flush?", "Yes. A waterlogged or wrong-size flapper drops early and halves delivered volume. Watch one flush with the lid off."),
       ("Why is bowl water level low?", "Refill tube position, a siphoning tube pushed into the overflow, or trap issues. Clip the tube at the overflow top."),
       ("When is a weak flush a drain problem?", "Gurgling, rising water, slow drains elsewhere, or worsening with paper point to clog or vent faults needing professional clearing.")],
))

ARTICLES.append(A(
 slug="frozen-pipes-prevention-thaw-safely", cat="Plumbing Services", img="pipes_wall",
 title="Frozen Pipes: Prevention Before the Cold Snap and Safe Thawing After",
 seo="Frozen Pipes: Prevent and Thaw Safely",
 meta="Insulate exposed pipes, drip faucets in hard cold, keep heat at 55F or above when away. Thaw with gentle electric heat, never open flame. Red Cross method.",
 alt="Illustration of an insulated pipe, dripping faucet and thermometer during freezing weather",
 intro="Pipes freeze where cold air reaches them: exterior walls, crawl spaces, garages and hose bib lines. Ice blocks flow first. The burst often happens elsewhere, where pressure builds between ice and a closed valve. Prevention is cheap. Thawing safely is mostly patience and gentle heat.",
 quick="Before cold weather, insulate exposed pipes, drain hoses, seal air leaks and know your shutoff. During hard cold, drip faucets on exposed lines and open cabinet doors. If a pipe freezes, keep the faucet open and apply gentle electric heat. Never use open flame.",
 glance=T("Frozen pipes at a glance, United States", ["Stage", "Action", "Why"],
  [["Before winter", "Insulate, seal leaks, drain hoses", "Cold air is the enemy"],
   ["Hard cold nights", "Drip exposed-line faucets", "Moving water resists freezing"],
   ["Away from home", "Heat at 55F, about 13C, or drain", "Empty cold houses burst pipes"],
   ["Trickle at faucet", "Suspect frozen pipe", "Keep faucet open, thaw gently"],
   ["Spraying water", "Burst pipe", "Main shutoff first, then help"]]),
 sections=[
  S("Which pipes freeze first", [
    "The American Red Cross names the high-risk lines: pipes in exterior walls, unheated crawl spaces and attics, garage runs, and outdoor hose bib supplies. Wind through gaps chills pipes faster than still cold air.",
    "A faucet that only trickles during a cold snap is the classic warning. Check other faucets too. Several frozen lines can hide behind one symptom, and each needs the same careful thaw."]),
  S("Prevention before the cold arrives", [
    "Fit insulation sleeves on exposed pipes. Seal holes where pipes pass through walls and floors. Remove, drain and store outdoor hoses. Close inside valves to hose bibs, open the outside bib to drain, and leave it open so remaining water can expand safely.",
    "Heat tape or heat cable, listed for the purpose and installed exactly as directed, protects stubborn runs. It is not a substitute for sealing the cold air path. Inspect it before each winter."],
    bullets=["Insulate pipes in crawl spaces, garages, attics.",
             "Seal air leaks around pipe penetrations.",
             "Drain hoses, close inside bib valves, open outside bibs.",
             "Keep garage doors closed if pipes run there.",
             "Know and label the main shutoff before winter."]),
  S("During hard cold", [
    "Open kitchen and bathroom cabinet doors so warm room air reaches pipes on exterior walls. Let cold water drip from faucets served by exposed lines. Even a trickle moves warmer water through the pipe.",
    "Hold the thermostat steady day and night during severe cold. Night setback saves little against a burst pipe. If you travel, leave heat on at no lower than 55 degrees Fahrenheit, about 13 degrees Celsius, or drain the system properly."],
    T("Cold snap routine", ["Situation", "Do", "Avoid"],
     [["Exterior wall sink", "Cabinet doors open, drip faucet", "Closing off the room heat"],
      ["Garage pipe run", "Doors closed, insulate line", "Space heater near flammables"],
      ["Away for a week", "Heat at 55F or system drained", "Heat off to save money"],
      ["Hose bib line", "Inside valve closed, bib open", "Hose left connected all winter"]])),
  S("Thawing safely, the Red Cross method", [
    "Keep the faucet the frozen pipe feeds open. As ice melts, water flows and helps melt the rest. The open faucet also relieves pressure. Apply gentle heat: an electric heating pad, a hair dryer moved slowly, a space heater kept away from flammables, or towels soaked in hot water.",
    "Start near the faucet end and work toward the frozen section, so freed water always has an exit. Continue until full pressure returns. Then watch the line closely for leaks as pressure normalises."]),
  S("What never touches a frozen pipe", [
    "Never use a blowtorch, propane or kerosene heater, charcoal stove or any open flame. Flame can boil water inside the pipe, burst it, ignite nearby material, and damage plastic pipe and solder joints.",
    "Electric heat near water needs dry footing and intact cords. Keep heaters away from curtains, insulation and stored chemicals. If the frozen section is inside a wall you cannot reach, stop and call a professional."]),
  S("Worked example: the trickle test", [
    "Illustrative example only. A kitchen faucet on an exterior wall trickles on a 10 degree Fahrenheit morning, about minus 12 Celsius. Other faucets run normally. The frozen section is likely in that wall run.",
    "Faucet left open, cabinet doors opened, hair dryer worked slowly along the accessible pipe. Flow sputters, then strengthens, then runs full. The line is watched for ten minutes. No leak appears. Insulation and air sealing join the spring job list."]),
  S("If a pipe has burst", [
    "Close the main shutoff at once. Open faucets to drain pressure. Keep people away from water near electrics. Photograph damage for insurance before cleanup, where safe.",
    "Call a qualified plumber for repair. This site gives first-step information only and claims no emergency availability. A burst that soaked walls or ceilings may also need drying specialists to prevent mould."]),
 ],
 example="Illustrative example only: heat left at 55F, about 13C, during a week away costs some fuel. A burst pipe in an empty house can release water for days. The Red Cross 55F floor, or a properly drained system, is cheap insurance by comparison. Your real choice depends on your house and climate.",
 sources=[("American Red Cross frozen pipe guidance, county fact sheet copy, checked 2 January 2027", "https://www.outagamie.gov/files/assets/county/v/1/hhs-ph/documents/preventing-and-thawing-frozen-pipes.pdf")],
 links=[("services/frozen-pipe-solutions", "Frozen pipe solutions"), ("guides/articles/how-to-recognize-a-burst-pipe", "How to recognize a burst pipe"), ("guides/articles/how-to-find-main-water-shutoff-valve", "Find your main shutoff valve")],
 faqs=[("How do I know a pipe is frozen?", "A faucet that only trickles or stops during hard cold, especially on an exterior wall line. Check other faucets for more frozen lines."),
       ("What temperature should I leave heat at when away?", "Red Cross guidance says no lower than 55 degrees Fahrenheit, about 13 Celsius, or drain the system properly."),
       ("Does dripping a faucet prevent freezing?", "It helps. Moving water through exposed lines resists freezing. Drip the faucets served by at-risk pipes during hard cold."),
       ("How do I thaw a frozen pipe safely?", "Keep the faucet open and apply gentle electric heat or hot towels. Start near the faucet and work toward the freeze."),
       ("Can I use a blowtorch to thaw a pipe?", "Never. Open flame can burst the pipe, start fires and damage joints. Use electric heat or hot towels only."),
       ("What if water is spraying?", "Close the main shutoff first, drain pressure at faucets, keep clear of electrics, then call a qualified plumber.")],
))

ARTICLES.append(A(
 slug="water-heater-expansion-tank-purpose", cat="Water Heaters", img="valves_gauges",
 title="Water Heater Expansion Tank: Why Closed Systems Need One",
 seo="Expansion Tank: Why Heaters Need One",
 meta="Heated water expands. In a closed system with a PRV or check valve, an expansion tank absorbs that growth and stops relief valve dripping and pressure spikes.",
 alt="Illustration of a water heater with expansion tank, pressure-reducing valve and relief valve",
 intro="Water expands when heated. In an open system, that growth pushes back toward the street main. In a closed system, a pressure-reducing valve, check valve or backflow preventer blocks the path. Pressure then spikes with every heating cycle unless an expansion tank absorbs the growth.",
 quick="If your home has a PRV, check valve or backflow preventer, your water heater needs thermal expansion control. An expansion tank on the cold line, sized and pre-charged correctly, absorbs heated water growth and protects valves, hoses and the heater itself.",
 glance=T("Expansion tank at a glance", ["Sign", "Meaning", "Check"],
  [["Relief valve drips after heating", "Expansion with nowhere to go", "Closed system, tank presence"],
   ["Pressure spikes overnight", "Heating cycles in closed system", "Max-hold gauge reading"],
   ["Tank sounds solid, full of water", "Bladder failed, waterlogged", "Professional tank test"],
   ["New PRV fitted, dripping starts", "System just became closed", "Add expansion control"],
   ["No PRV or check valve", "Open system, expansion to street", "Confirm with plumber"]]),
 sections=[
  S("The physics, in plain terms", [
    "Heat a full tank of water and it tries to occupy more volume. The increase is small in percentage terms but water barely compresses. In rigid pipework, small volume growth becomes large pressure growth.",
    "An expansion tank is a small steel vessel split by a rubber bladder. One side holds air at a set pressure. The other accepts expanded water. Air compresses easily, so pressure stays near normal through the heating cycle."]),
  S("Closed systems: how homes become one", [
    "A pressure-reducing valve, PRV, generally prevents flow back to the street. Check valves and backflow preventers do the same by design. Fitting any of them converts the house to a closed system, often without the homeowner noticing.",
    "The International Plumbing Code, IPC Section 607.3, requires thermal expansion control where a storage heater supply passes through such devices. The control connects to the heater cold supply, downstream of the closing device. Local code editions govern details."],
    bullets=["PRV on the water service.",
             "Check valve at meter or heater.",
             "Backflow preventer on the supply.",
             "Relief valve dripping after heating cycles.",
             "Pressure gauge spiking with no water use."]),
  S("Sizing and pre-charge decide success", [
    "Tank size follows heater capacity, temperature rise and house pressure. Maker sizing charts use those inputs. An undersized tank fills early in the cycle and pressure spikes anyway.",
    "Air pre-charge must match house static pressure, set with the water side depressurised. A tank charged far from house pressure accepts little water. Fitting without checking charge is fitting a decoration. A qualified plumber sizes, charges and supports the tank properly."]),
  S("Where it connects and how it is supported", [
    "The tank connects to the cold line feeding the heater. It sits downstream of any PRV or check valve, with no closed valve isolating it. It must stay in open communication with the tank it protects.",
    "A water-filled failed tank is heavy. Straps or brackets support it, not the pipe alone. Position allows inspection and replacement. The air valve stays accessible for pressure checks during heater service."],
    T("Expansion control checks", ["Item", "Correct state", "Fault sign"],
     [["System type", "Closed system identified", "PRV fitted, no expansion tank"],
      ["Tank size", "Matched to heater and pressure", "Spikes continue after fitting"],
      ["Pre-charge", "Equal to house static pressure", "Tank accepts little water"],
      ["Connection", "Cold line, downstream of PRV", "Isolated by a closed valve"],
      ["Support", "Straps or bracket fitted", "Tank hanging on pipework"]])),
  S("Failed tanks and relief valve warnings", [
    "Bladders fail with age. The tank waterlogs, sounds solid when tapped, and stops absorbing expansion. Relief valve dripping returns. Tapping is a clue, not a test. Pressure checking at the air valve, done correctly, confirms the state.",
    "A relief valve that discharges heavily, or a heater rumbling and overheating, is a safety issue beyond expansion. Do not cap or plug a relief valve, ever. Call a qualified professional promptly."]),
  S("Worked example: pressure through one heating cycle", [
    "Illustrative example only. House static pressure reads 55 psi, about 379 kPa. Overnight max-hold gauge, with no water use, records 110 psi after heater cycles. The doubling with closed fixtures points to thermal expansion in a closed system.",
    "An expansion tank sized for the heater and pre-charged to 55 psi is fitted on the cold line. The next overnight peak reads near 60 psi. Same heater, same PRV. The tank absorbed what the pipes could not."]),
  S("When to call a professional", [
    "Sizing, charging, supporting and connecting expansion tanks, and diagnosing relief discharge, belong with qualified plumbers. Gas and electric heater work adds its own safety rules.",
    "Book the check when a PRV is fitted, when a heater is replaced, and at annual heater service. Expansion control is cheapest when planned with those visits, not after a relief valve floods a cupboard."]),
 ],
 example="Illustrative example only: static pressure 55 psi, overnight peak 110 psi with no water use. That 55 psi rise during heating cycles is the expansion signature. After a correctly sized and charged tank, the peak sits near 60 psi. Measure your own peak with a max-hold gauge before and after.",
 sources=[("IPC thermal expansion control context, checked 2 January 2027", "https://expertce.com/learn-articles/pressure-reducing-valve/"),
          ("IPC Section 604.8, pressure-reducing valve requirement, checked 2 January 2027", "https://codes.iccsafe.org/s/IPFGC2021P1/chapter-6-water-supply-and-distribution/IPFGC2021P1-Pt02-Ch06-Sec604.8")],
 links=[("guides/articles/high-water-pressure-pressure-reducing-valve", "High water pressure and PRVs"), ("services/water-heater-maintenance", "Water heater maintenance"), ("guides/articles/water-heater-temperature-120-vs-140", "Water heater temperature guide")],
 faqs=[("What does an expansion tank do?", "It absorbs water growth as the heater heats, holding pressure near normal in a closed system."),
       ("Do I need one if I have a PRV?", "Yes, in model code terms. A PRV closes the system, and IPC 607.3 requires thermal expansion control."),
       ("Why does my relief valve drip after showers?", "Heating cycles expand water with nowhere to go. The relief valve weeps the excess. Expansion control is the fix to check."),
       ("How is an expansion tank sized?", "By heater capacity, temperature rise and house pressure, using maker charts. Pre-charge must match static pressure."),
       ("How long does an expansion tank last?", "Bladders age and waterlog over years. Check charge at heater service and replace failed tanks."),
       ("Can I cap a dripping relief valve?", "Never. It is a safety device. Diagnose expansion, pressure and heater control with a qualified professional.")],
))

ARTICLES.append(A(
 slug="backwater-valve-sewer-backup-prevention", cat="Drainage & Sewer", img="pipe_network_valves",
 title="Backwater Valves: Stopping Sewer Backups Before They Reach Your Floor",
 seo="Backwater Valve: Sewer Backup Guard",
 meta="A backwater valve closes when the street sewer surcharges, protecting basement fixtures. Learn types, placement, maintenance and honest limits.",
 alt="Illustration of a backwater valve in a sewer line protecting basement fixtures from backup",
 intro="When a street sewer surcharges in heavy rain, flow can reverse toward the lowest fixtures in your home. Basement toilets, floor drains and laundry tubs flood with sewage first. A backwater valve in the building drain closes against that reverse flow. It is protection, not magic, and it needs maintenance.",
 quick="Homes with fixtures below street sewer level, or a history of backups in heavy rain, are backwater valve candidates. The valve sits in the building drain with access for cleaning. While it is closed against a surcharge, limit water use indoors, because your own drainage is also blocked.",
 glance=T("Backwater valve at a glance", ["Question", "Answer", "Note"],
  [["What it stops", "Reverse flow from street sewer", "Surcharges in heavy rain"],
   ["Where it sits", "Building drain, accessible pit", "Local code placement rules"],
   ["Main limit", "House drainage blocked while closed", "Limit water use during surcharge"],
   ["Maintenance", "Clean flap and seat regularly", "Debris defeats the seal"],
   ["Alarm option", "Warns when valve closes", "Useful in finished basements"]]),
 sections=[
  S("How sewer backups happen", [
    "Combined and sanitary sewers surcharge when storm inflow overwhelms capacity. Water level in the street main rises above your building drain connection. Flow then seeks the lowest outlets, which are inside your basement.",
    "Roots, grease and partial blockages in your own lateral make matters worse. A backup during dry weather points to your line. A backup only in heavy rain, shared by neighbours, points to the street system. The pattern decides the remedy."]),
  S("How a backwater valve works", [
    "Inside the valve body, a hinged flap or float gate rests open for normal drainage. Reverse flow pushes it shut against a seat. When street levels fall, normal flow reopens it. Some models add an alarm that signals closure.",
    "Placement follows local code, commonly in the building drain before fixtures branch, or protecting only below-grade fixtures. Protecting the whole house versus the basement branch is a design choice with trade-offs a plumber should explain."],
    bullets=["Fixtures below street sewer level protected.",
             "Access pit or cover kept reachable, never buried.",
             "Flap and seat cleaned on schedule.",
             "Alarm considered for finished basements.",
             "Local permit and inspection rules followed."]),
  S("The honest limits", [
    "While the valve is closed, your own wastewater cannot leave. Flushing, laundry and showers during a surcharge fill your own pipes and can flood from inside. Limit water use until the street level falls and the valve reopens.",
    "Debris on the seat defeats the seal. A valve never inspected is a hope, not protection. Groundwater flooding, sump failure and surface water entry are separate problems needing separate defences."],
    T("Backup source versus remedy", ["Pattern", "Likely source", "Remedy route"],
     [["Heavy rain only, neighbours too", "Street sewer surcharge", "Backwater valve, city programme"],
      ["Dry weather backups", "Your lateral: roots or grease", "Camera inspection, cleaning, repair"],
      ["One fixture only", "Local branch clog", "Clear branch, check trap"],
      ["Floor drain in storms, no sewage", "Groundwater or storm entry", "Sump and drainage design"],
      ["Repeated, worsening over years", "Lateral deterioration", "Camera evidence, renewal options"]])),
  S("Maintenance that keeps the seal honest", [
    "Open the access cover on the maker schedule, commonly at least yearly. Clear grit, wipes and grease from flap and seat. Confirm the flap swings freely and seats fully. Photograph condition with dates.",
    "Never flush wipes, grease or sanitary products into a line protected by a backwater valve. The same debris that clogs drains holds flaps open. Household habits are part of the protection system."]),
  S("City programmes and permits", [
    "Many United States cities run backwater valve subsidy or rebate programmes in flood-prone areas. Rules, approved models and inspection steps vary by city. Ask your public works department before buying hardware.",
    "Installation usually needs a permit and inspection because it alters the building drain. Records of model, location and maintenance help future buyers and insurers understand the protection in place."]),
  S("Worked example: reading a backup history", [
    "Illustrative example only. A basement floor drain backs up in two heavy storms. Neighbours report the same nights. Dry-weather drainage is normal. Camera inspection shows a sound lateral. The pattern fits street surcharge, not a house clog.",
    "A backwater valve protecting below-grade fixtures, with an alarm, matches the evidence. The household also agrees a storm rule: no laundry or long showers while the alarm sounds. Device plus behaviour closes the loop."]),
  S("When to call a professional", [
    "Sewage in living space is a health hazard. Keep people and pets away, avoid contact, and call a qualified plumber. Cleanup of contaminated material follows local health guidance.",
    "Design and installation of backwater protection, camera diagnosis of laterals, and permit work belong with qualified professionals. This site gives information only and claims no emergency availability."]),
 ],
 example="Illustrative example only: backups happen only in heavy rain, neighbours share the problem, and a camera shows your lateral is sound. That evidence points to street surcharge. A maintained backwater valve plus a no-laundry-during-alarm rule addresses the actual source. Dry-weather backups would point the other way.",
 sources=[("City of Corvallis backwater valve programme, checked 2 January 2027", "https://www.corvallisoregon.gov/publicworks/page/backwater-valve-program")],
 links=[("drainage-sewer/sewer-inspection", "Sewer camera inspection"), ("guides/articles/sewer-smell-in-the-house-causes", "Sewer smell causes"), ("guides/articles/what-homeowners-should-know-about-sewer-lines", "Sewer lines for homeowners")],
 faqs=[("What does a backwater valve do?", "It closes against reverse flow when the street sewer surcharges, protecting low fixtures from sewage backup."),
       ("Can I use water while the valve is closed?", "Limit use sharply. Your drainage is blocked too, so flushing and laundry can flood from inside during a surcharge."),
       ("Does a backwater valve need maintenance?", "Yes. Clean flap and seat on the maker schedule, commonly yearly. Debris on the seat defeats the seal."),
       ("Will it stop all basement flooding?", "No. It stops sewer reverse flow only. Groundwater, sump failure and surface water need separate defences."),
       ("Do cities help pay for backwater valves?", "Many run subsidy programmes in flood areas. Rules vary by city. Ask public works before buying."),
       ("My backup happens in dry weather. Is a valve the fix?", "Probably not first. Dry-weather backups point to your lateral. Camera inspection finds roots, grease or damage.")],
))

ARTICLES.append(A(
 slug="air-admittance-valve-vs-vent-stack", cat="Drainage & Sewer", img="exposed_pipes",
 title="Air Admittance Valves vs Vent Stacks: How Drains Breathe",
 seo="AAV vs Vent Stack Explained",
 meta="Drains need air to flow and protect trap seals. Compare roof vent stacks with air admittance valves, where codes allow each, and failure signs.",
 alt="Illustration of a drain trap, vent stack through a roof and an air admittance valve under a sink",
 intro="Every drain needs air. Without venting, flowing water siphons trap seals dry, drains gurgle and slow, and sewer gas enters rooms. The classic solution is a vent stack through the roof. The modern alternative, an air admittance valve or AAV, lets air in but never out. Codes decide where each belongs.",
 quick="A vent stack vents both ways, all the time, through the roof. An AAV opens only under negative pressure to admit air, then seals shut. AAVs suit island sinks and remodels where roof venting is impractical, where local code allows them, with access for replacement.",
 glance=T("Vent options at a glance", ["Feature", "Vent stack", "Air admittance valve"],
  [["Air direction", "In and out, continuous", "In only, on demand"],
   ["Moving parts", "None", "Seal that ages and can fail"],
   ["Access needed", "Roof terminal checks", "Must stay accessible, ventilated"],
   ["Sewer gas path", "Out through roof", "Sealed shut when healthy"],
   ["Typical use", "Whole-house venting backbone", "Island sinks, remodel branches"]]),
 sections=[
  S("Why traps need vent protection", [
    "A trap holds a plug of water that blocks sewer gas. When a slug of wastewater rushes past a branch, pressure drops behind it. Without vent air, that suction pulls trap water out. The seal breaks and gas enters.",
    "Venting also lets air escape ahead of flow. Drains run smoothly, toilets flush without gurgling neighbours, and traps keep their seals. Slow, noisy drainage is often an air problem wearing a clog costume."]),
  S("The vent stack: passive and permanent", [
    "Vent pipes rise from drain branches through the roof. They admit air under suction and release gas and pressure under positive surges. No moving parts means decades of service with only terminal checks for nests, leaves and frost closure.",
    "Stacks need correct sizing, slope back to the drain, and terminal placement away from windows and intakes per code. A blocked or frost-closed terminal shows up as gurgling, slow drains and sewer smell after heavy use."]),
  S("The AAV: a one-way air door", [
    "An air admittance valve contains a seal that lifts when pipe pressure drops below room pressure. Air rushes in, protecting the trap. When pressure equalises, the seal drops shut and blocks gas escape.",
    "AAVs shine at island sinks, basement bathrooms and remodels where a roof path means major demolition. They must remain accessible and ventilated, never sealed inside a wall. The seal ages, so replacement access is part of the design, not an afterthought."],
    bullets=["Accessible location, never buried in walls.",
             "Ventilated space around the valve.",
             "Installed upright, above trap arm level per maker.",
             "Listed model approved by local code.",
             "Replacement planned when seal ages."]),
  S("Where codes allow each", [
    "Model codes differ. The International Plumbing Code allows AAVs under stated conditions. Location limits apply. The building must still have at least one vent stack to outdoors. The Uniform Plumbing Code is more restrictive in many adoptions.",
    "Local amendments govern. Ask your building department before designing around an AAV. An unapproved valve discovered at sale or inspection becomes removal and rework."],
    T("Choosing the vent route", ["Situation", "Better route", "Reason"],
     [["New build, open walls", "Vent stack", "Permanent, passive, code-simple"],
      ["Island sink, no wall path", "AAV if code allows", "Avoids floor demolition"],
      ["Basement bathroom add", "Stack if reachable, else AAV", "Access and code decide"],
      ["Whole house, no roof vent", "Stack required", "AAVs do not replace backbone"],
      ["Sewer smell under sink", "Test AAV seal first", "Failed seal leaks gas"]])),
  S("Failure signs and simple tests", [
    "A failed AAV seal lets sewer smell into the cabinet, often after drains run. A stuck-closed valve causes gurgling and slow drainage at its fixture. Swapping in a new listed valve, same thread, is a quick diagnostic where access allows.",
    "Stack faults spread wider: several fixtures gurgle, traps lose seals, smell comes and goes with wind and use. Roof terminal inspection belongs to professionals with safe access. Never climb onto the roof to check a vent."]),
  S("Worked example: the island sink decision", [
    "Illustrative example only. A kitchen island sink sits far from any wall. A conventional vent needs a loop vent in the floor structure or a new roof path through finished rooms. Local code allows listed AAVs and the house already has a main stack.",
    "An accessible AAV under the island cabinet, ventilated and upright, protects the trap with modest work. The decision records code approval, model and access location. If code had refused, the loop vent would be the honest route."]),
  S("When to call a professional", [
    "Vent design, stack alterations and drain diagnosis belong with qualified plumbers, especially where permits and inspections apply. Sewer gas smell that persists after trap refills needs source hunting, not air fresheners.",
    "Keep records of AAV model, location and install date. Future owners and plumbers need to find the valve before blaming the drain. Hidden, undocumented valves cause repeat misdiagnosis."]),
 ],
 example="Illustrative example only: one island sink gurgles and its trap seal drops after dishwasher cycles. Other fixtures behave. The AAV under the island is eight years old and its seal no longer seats. A new listed valve restores quiet drainage. One fixture, one valve, no wall opened.",
 sources=[("IPC Section 918 air admittance valve rules summary, checked 2 January 2027", "https://expertce.com/learn-articles/air-admittance-valve/")],
 links=[("guides/articles/sewer-smell-in-the-house-causes", "Sewer smell causes"), ("drainage-sewer/drain-cleaning", "Drain cleaning methods"), ("guides/articles/why-are-your-drains-clogging", "Why are your drains clogging")],
 faqs=[("What does an air admittance valve do?", "It admits air into drain pipework under suction, protecting trap seals, then seals shut against sewer gas."),
       ("Can an AAV replace a vent stack?", "No. Model codes require at least one stack to outdoors. AAVs serve branches where stack venting is impractical, where allowed."),
       ("Why does my cabinet smell like sewer?", "A failed AAV seal, dry trap, or leaking trap joint. Refill traps first, then test or replace the AAV."),
       ("Where can an AAV be installed?", "Accessible, ventilated, upright, above the trap arm per maker and code. Never sealed inside a wall."),
       ("How long does an AAV last?", "Seals age over years. Gurgling, slow drainage or cabinet smell at one fixture suggests testing or replacement."),
       ("Why do drains gurgle without venting?", "Flowing water creates suction that pulls at trap seals. Vent air breaks the suction so drains run quietly.")],
))

ARTICLES.append(A(
 slug="how-to-identify-lead-pipe-service-line", cat="Water Systems", img="rusty_pipes_hand",
 title="How to Tell If Your Water Service Line Is Lead: Scratch, Magnet and Records",
 seo="Lead Pipe Check: Scratch and Magnet",
 meta="EPA method: scratch the incoming pipe and test with a magnet. Shiny silver and non-magnetic may be lead. Confirm with your utility inventory and water test.",
 alt="Illustration of a water service line entering a house with scratch test and magnet check",
 intro="Lead service lines still carry water into many older United States homes. The pipe from street main to house may be lead even when indoor plumbing is copper. EPA publishes a simple homeowner check: find the line where it enters, scratch it gently, and test with a magnet. Records and water testing complete the picture.",
 quick="Find where water enters, near the meter and main shutoff. Gently scratch the pipe with a key or coin. Shiny silver, soft metal that a magnet will not stick to may be lead. Orange means copper. Hard grey that grabs a magnet is galvanized steel. Confirm with your utility.",
 glance=T("Pipe material at a glance, EPA method", ["Material", "Scratch result", "Magnet"],
  [["Lead", "Soft, shiny silver scratch", "Does not stick"],
   ["Copper", "Orange, penny colour", "Does not stick"],
   ["Galvanized steel", "Hard, stays dull grey", "Sticks firmly"],
   ["Plastic, PEX or PVC", "Obviously plastic, coloured", "Does not stick"]]),
 sections=[
  S("Why lead lines matter", [
    "EPA states that where a lead service line serves a home, that line is the most significant source of lead in drinking water. Lead exposure harms health, especially for children. There is no safe level of lead exposure for children.",
    "Homes built before 1986 are more likely to have lead plumbing, the year federal law banned new lead pipe installation. Older cities and neighbourhoods carry higher odds. Age raises suspicion. Testing settles it."]),
  S("Find the service line", [
    "The service line enters through a basement wall, crawl space floor or utility closet, near the water meter and main shutoff valve. Test the short stretch between the entry point and the first valve or meter.",
    "If the meter sits outside, the line usually enters the house at the closest wall. Painted or crusted pipe needs a small cleaned spot. Sand gently, thumbnail size, to expose bare metal. Do not gouge or puncture the pipe."],
    bullets=["Locate meter and main shutoff first.",
             "Test between wall entry and first valve.",
             "Clean a thumbnail spot if painted.",
             "Key or coin for scratch, strong magnet for test.",
             "Wash hands after handling scraped metal."]),
  S("Scratch and magnet, read together", [
    "Scratch gently with a key or coin. Lead is soft and scratches to bright shiny silver. Copper scratches orange like a new penny. Galvanized steel is hard to scratch and stays dull grey.",
    "Then hold a magnet to the pipe. It sticks to galvanized steel only. Lead and copper ignore it. Read both results together: soft, shiny silver, non-magnetic means the pipe may be lead. EPA wording is careful, and confirmation steps follow."],
    T("Reading the two tests", ["Scratch", "Magnet sticks", "Likely material"],
     [["Shiny silver, soft", "No", "Lead, confirm with utility"],
      ["Orange penny colour", "No", "Copper"],
      ["Dull grey, hard", "Yes", "Galvanized steel"],
      ["Coloured plastic", "No", "PEX, PVC or CPVC"]])),
  S("Check the utility inventory", [
    "Water utilities were required to publish service line inventories under EPA lead rules. Many offer an address lookup showing lead, galvanized requiring replacement, non-lead, or unknown. Search your utility name plus service line inventory.",
    "Unknown means records are incomplete, not that the line is safe. Many utilities accept homeowner photos from the scratch test to update records. Galvanized lines downstream of lead can trap and release lead particles, so they are treated seriously too."]),
  S("Test the water, not just the pipe", [
    "Pipe material tells you risk. A certified lab water test tells you lead at the tap. Collect a first-draw sample: cold kitchen water after at least six hours of no use, before flushing. Follow lab instructions exactly.",
    "Until results are clear, use cold water for drinking and cooking. Flush lines after stagnation as your utility advises. Consider a filter certified for lead reduction. Boiling does not remove lead. It concentrates it."]),
  S("Worked example: one basement check", [
    "Illustrative example only. A 1940s house has a dull grey pipe entering the basement wall. A coin scratch shines bright silver. A strong magnet slides off. Age, scratch and magnet agree: the line may be lead.",
    "The utility lookup says unknown. The homeowner submits photos, requests a lab test, and uses a certified lead filter meanwhile. Replacement programme options come from the utility. Evidence, not panic, drives each step."]),
  S("Replacement and professional limits", [
    "Service line replacement involves excavation, permits, utility coordination and licensed plumbing work. Partial replacement, leaving part of a lead line, can disturb scale and spike lead release. Full replacement is the goal in modern programmes.",
    "Ask your utility about replacement plans, cost sharing and timelines for your address. Keep test results, inventory printouts and correspondence in one file. This guide identifies risk. It does not replace utility or lab confirmation."]),
 ],
 example="Illustrative example only: scratch shines silver, magnet does not stick, house built in 1948. Three clues align toward lead. The utility inventory says unknown, so photos and a first-draw lab sample follow. Until results return, cold water only for drinking, plus a filter certified for lead reduction.",
 sources=[("EPA lead pipe identification summary, checked 2 January 2027", "https://leadpipehelp.org/is-my-pipe-lead/"),
          ("Utility service line inventory guidance example, checked 2 January 2027", "https://ci.shelton.wa.us/government/departments/public_works/water/water_service_line_inventory_project.php")],
 links=[("guides/articles/how-to-find-main-water-shutoff-valve", "Find your main shutoff valve"), ("drainage-sewer/main-water-line-services", "Main water line services"), ("water-systems/water-filtration", "Water filtration options")],
 faqs=[("How do I test if my pipe is lead?", "Scratch gently with a key or coin and test with a magnet. Soft shiny silver that ignores the magnet may be lead, per EPA."),
       ("Which homes likely have lead lines?", "Older homes, especially built before 1986, and older city neighbourhoods. Age raises odds; testing settles it."),
       ("What does unknown mean in the utility inventory?", "Records are incomplete. It does not mean safe. Submit photos and test water to resolve it."),
       ("Does boiling remove lead from water?", "No. Boiling concentrates lead. Use cold water, flushing guidance and filters certified for lead reduction."),
       ("Is galvanized pipe a lead risk?", "Galvanized lines downstream of lead can trap and release lead particles. Utilities class them as requiring replacement."),
       ("Who replaces a lead service line?", "Licensed professionals with utility coordination and permits. Ask your utility about programmes for your address.")],
))

# Depth supplement: one extra decision section per article, 2 Jan 2027.
_EXTRA = {
"high-water-pressure-pressure-reducing-valve": S("Keeping a pressure log", [
  "Record static and overnight peak readings with dates, before and after any PRV work. Note symptoms beside readings: hammer, dripping relief valve, toilet part failures. Patterns prove whether pressure control solved the problem.",
  "Recheck yearly. Street pressure changes with city work, and PRV seats wear. A two-minute gauge check protects hoses and valves that sit under pressure every hour of the year."]),
"hard-water-softener-vs-conditioner": S("Questions to ask any water seller", [
  "Ask for the lab numbers behind the recommendation: hardness, iron, manganese and pH. Ask whether the unit removes hardness or only conditions scale. Ask for certification, drain and salt needs, and bypass arrangements in writing.",
  "Ask what happens to outdoor taps, sodium intake and appliance maker requirements. A seller working from your water report is designing. A seller working from a demonstration kit is selling."]),
"garbage-disposal-humming-jammed-reset": S("Model differences that matter", [
  "Not every disposal has a bottom hex socket. Some models free from above by maker method only. Reset buttons vary in place and colour, and some newer units reset automatically after cooling. Your manual governs your model.",
  "Read the jam page before you need it and keep the wrench under the sink. Ten calm minutes with the right method beats force with the wrong tool. When the manual gives no homeowner method, call a professional."]),
"low-shower-pressure-one-shower": S("Measuring flow with a bucket", [
  "Time how long the shower takes to fill a marked bucket. Repeat with the head removed. The ratio tells you where restriction lives. EPA WaterSense labelled heads flow at no more than 2.0 gallons per minute, about 7.6 litres.",
  "A healthy head near its rated flow with weak feel may be spray pattern, not pressure. A head far below rating with strong open-pipe flow is scaled or blocked. Numbers end arguments."]),
"toilet-flush-weak-rim-jets-water-level": S("Keeping a flush health record", [
  "Note tank level, flapper age, jet condition and flush behaviour with dates. Photograph the tank mark and resting level. When weakness returns, the record shows what changed.",
  "Replace flappers before they fail, commonly within about five years, and keep the correct size noted. Small dated records turn toilet troubleshooting from guesswork into comparison."]),
"frozen-pipes-prevention-thaw-safely": S("Preparing the house before travel", [
  "Before winter travel, label the main shutoff and show a neighbour or house sitter where it is. Leave heat at 55 degrees Fahrenheit or above, or drain the system properly. Open cabinet doors on exterior walls.",
  "A burst pipe in an empty house runs until someone notices. The shutoff location, shared in advance, is the cheapest damage limit you own. Photograph it and send the photo before you leave."]),
"water-heater-expansion-tank-purpose": S("Checking expansion control at heater service", [
  "At annual heater service, ask for expansion tank charge to be checked against house static pressure. Confirm the tank is supported, accessible and connected downstream of any PRV or check valve.",
  "Record tank size, charge pressure and date on the heater label area or home log. Relief valve dripping after service then has a baseline to compare against, not a mystery."]),
"backwater-valve-sewer-backup-prevention": S("Household storm rules", [
  "Agree the rules before the storm. When the alarm sounds or neighbours report backups, stop laundry, dishwashers and long showers. Limit flushing. Move valuables off the basement floor in flood-prone homes.",
  "After water falls, confirm the valve has reopened and drains run freely. Clean the flap and seat after any surcharge event. Device, maintenance and behaviour together form the protection."]),
"air-admittance-valve-vs-vent-stack": S("Recording valve locations", [
  "Note every AAV model, location and install date in your home records. Label the cabinet or access panel. Future plumbers and buyers need to find valves before diagnosing drains.",
  "IPC rules require AAVs to stay accessible and able to draw air, at least 4 inches above the drain they vent. A hidden, undocumented valve breaks both the rule and the next diagnosis."]),
"how-to-identify-lead-pipe-service-line": S("Keeping your lead evidence file", [
  "File scratch and magnet photos, utility inventory printouts, lab results and correspondence together. Note sample dates, first-draw conditions and filter model and cartridge dates.",
  "That file supports replacement programme applications and protects future buyers. Lead decisions deserve documents, not memory. Update it whenever the utility or lab sends new information."]),
}
for _a in ARTICLES:
    _a["sections"].append(_EXTRA[_a["slug"]])
