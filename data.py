# Plumbing & Water Systems: content data.
# Images are remote-referenced Pexels photos. Every ID below was HTTP-checked
# (HEAD request, 200) on 2027-01-01 before being added. Alt text describes the
# actual photo subject as listed on Pexels search results.

def img(pid, alt):
    return (pid, alt)

IMAGES = {
    "hero_bath": img(8082195, "Elegant modern bathroom with marble tiles, large mirror and modern plumbing fixtures"),
    "bath_round": img(6957081, "Contemporary bathroom with a round ceramic bathtub, sink and wooden cabinet"),
    "bath_tub": img(7031840, "White bathtub with tap beside a sink, mirrors and a glass shower cabin"),
    "shower_glass": img(7005268, "Glass shower cabin beside a mirror above a sink in a minimalist bathroom"),
    "toilet_bath": img(6903210, "Contemporary bathroom with a modern toilet, bathtub and mirror above the sink"),
    "toilet_small": img(6890406, "Small modern bathroom with a ceramic toilet bowl and sink under an illuminated mirror"),
    "bath_window": img(27626183, "Contemporary bathroom with luxury fittings and a large scenic window"),
    "bath_mosaic": img(19666087, "Elegant bathroom with mosaic tiles, a large mirror and a minimalist sink"),
    "shower_room": img(6980656, "Shower room beside a washbasin and mirror with shelves in a bathroom"),
    "bath_glass_shower": img(27359993, "Contemporary bathroom with a glass shower and sleek fixtures"),
    "bath_toilet_tub": img(7018379, "Bathroom interior with a toilet bowl beside a bathtub and tiled walls"),
    "bath_minimal_shower": img(7534282, "Modern minimalist bathroom with a glass shower cabin and mirror above the sink"),
    "bath_plant": img(6636254, "Light modern bathroom with a potted plant on the cabinet under the mirror"),
    "bath_sink_window": img(7045849, "Modern master bathroom with a ceramic sink, mirror and plant near the window"),
    "bath_pendant_sink": img(8089092, "Sleek modern bathroom with pendant lighting and a contemporary sink"),
    "bath_white": img(7045908, "Minimalist modern bathroom with a white sink, bath and mirrored cabinet"),
    "bath_bidet": img(6585765, "Glass shower cabin, ceramic sink, toilet bowl and bidet in a spacious bathroom"),
    "shower_toilet": img(7005476, "Shower room with glass walls beside a toilet bowl and washbasin"),
    "bath_sink_tap": img(7227647, "Sink with tap and mirror in a bathroom with a toilet and glass shower cabin"),
    "bath_double_sink": img(6587859, "Modern bathroom with clean white sinks and a toilet under a chandelier"),
    "double_vessel": img(6238612, "Stylish bathroom with a mirror over a double vessel sink and towel warmer"),
    "bath_timber": img(6908370, "Contemporary bathroom with timber furniture and a white sink near the mirror"),
    "bath_wood_marble": img(7045352, "Sleek modern bathroom with wood paneling, marble accents, a white basin and bathtub"),
    "kitchen_sink_white": img(19836790, "Minimalist kitchen with a stainless steel sink and white cabinets"),
    "faucet_gold_hands": img(6593606, "Hands washing an apple under a gold kitchen faucet"),
    "faucet_black": img(6253786, "Sleek black faucet on a white countertop in a modern kitchen"),
    "kitchen_faucet_steel": img(34295403, "Stainless steel kitchen sink and faucet against a marble backsplash"),
    "faucet_running": img(34295401, "Chrome faucet with running water in a modern kitchen with a marble countertop"),
    "kitchen_double_rustic": img(9551374, "Kitchen interior with a rustic double sink and decorative brick wall"),
    "kitchen_sink_window": img(37468213, "Bright kitchen interior with a sleek faucet, sink and window view"),
    "faucets_hot_cold": img(12040632, "Chrome sink faucets with classic hot and cold labels in a kitchen"),
    "kitchen_black_brick": img(19836840, "Modern kitchen with a black faucet and brick wall"),
    "faucet_drip": img(34295402, "Modern kitchen sink with a chrome faucet and dripping water"),
    "kitchen_sink_black": img(3847553, "Black kitchen sink with a stainless steel faucet on a minimalist countertop"),
    "faucet_droplets": img(3787025, "Close-up of a kitchen faucet with water droplets falling into the sink"),
    "kitchen_sink_plants": img(27459830, "Kitchen sink with a chrome faucet and potted plants on a tiled backsplash"),
    "under_sink": img(7533889, "View from below of a kitchen sink over white cupboards and a tiled wall"),
    "faucet_flow_steel": img(861414, "Water flowing from a steel faucet in close-up"),
    "kitchen_faucet_chrome": img(10117701, "Stylish chrome kitchen faucet and sink in natural light"),
    "kitchen_sink_soap": img(3847579, "Modern kitchen sink with a stainless steel faucet and soap dispenser"),
    "kitchen_sink_sunlit": img(41340983, "Kitchen sink with sunlight reflections and classic tiles"),
    "kitchen_sink_marble_black": img(36740615, "Kitchen sink with a marble backsplash and black faucet"),
    "kitchen_minimal_chrome": img(31287022, "Minimalist kitchen interior with a chrome faucet"),
    "boiler_bathroom": img(8142983, "White bathroom featuring a washing machine, sink and boiler"),
    "water_heater_bath": img(6436774, "Modern bathroom washbasin and tap under a mirror reflecting a water heater"),
    "laundry_heater": img(28479466, "Laundry room with a washer, dryer and water heater on tiled flooring"),
    "bath_washer": img(8142971, "Bright minimalist bathroom with a washing machine and modern fixtures"),
    "radiator": img(12034871, "Classic white metal radiator on a plain wall"),
    "plumber_wrench": img(8486978, "Plumber wearing safety gear and holding a pipe wrench indoors"),
    "wrench_closeup": img(8488058, "Close-up of a metal pipe wrench on a wooden surface"),
    "plumber_ready": img(8486975, "Professional plumber wearing protective gear, ready for work indoors"),
    "worker_wrench_ppe": img(8486923, "Worker wearing protective equipment and holding a wrench indoors"),
    "boiler_hands": img(7859953, "Hands adjusting a boiler system with instrumentation during maintenance"),
    "water_pump_tech": img(35290675, "Technician adjusting a water pump indoors"),
    "pipe_repair_wrench": img(32588548, "Plumber in blue uniform working on a pipe repair with a wrench"),
    "pipes_wall": img(12142829, "Interconnected gray metal pipes on an outdoor wall"),
    "install_steel_pipes": img(6419128, "Plumber hands installing steel pipes indoors"),
    "radiator_pipe_install": img(29226620, "Plumber installing a radiator pipe using specialist tools"),
    "spanner_pipes": img(16509869, "Worker fixing pipes with a spanner in an indoor environment"),
    "faucet_wall_bw": img(36282872, "Minimalist metal faucet on a wall in black and white"),
    "pipes_urban": img(1029635, "Pipes and machinery against an urban building wall"),
    "copper_pipe_bend": img(39885416, "Plumber bending a copper pipe with a pipe bender in a workshop"),
    "pipes_tiled": img(9658236, "Vertical industrial pipes against a tiled wall"),
    "pipes_pattern": img(14845870, "Industrial pipes forming a pattern on a building exterior wall"),
    "exposed_pipes": img(8488035, "Exposed plumbing pipes with rustic textures on a construction site wall"),
    "manifold_gauges": img(7937299, "Industrial manifold with pressure gauges and connected steel pipes"),
    "stainless_pipes": img(2310904, "Complex stainless steel pipes in an industrial setting"),
    "valves_gauges": img(4494653, "Industrial setup with gauges, valves and pipes"),
    "pipes_urban_wall": img(12778827, "Industrial pipes on an urban building wall"),
    "pipe_network_valves": img(7937292, "Network of pipes with valves in a metal framework"),
    "white_pipes": img(11851260, "White industrial pipes on a wall in a minimalist design"),
    "colorful_valves": img(29248902, "Industrial pipes with colorful valves on a textured wall"),
    "water_meters": img(4494656, "Multiple water meters connected by pipes"),
    "pipe_construction": img(29274530, "Pipe installation at a construction site with pipes and materials"),
    "pvc_pipes": img(29301874, "Gray PVC pipes stacked at an outdoor construction site"),
    "sink_drain_chrome": img(220612, "Chrome sink drain with water droplets and a metallic finish"),
    "workers_pipe_outdoor": img(12880833, "Construction workers fixing a water pipe outdoors"),
    "rusty_pipes_hand": img(10246156, "Hand adjusting rusty metal pipes against a concrete wall indoors"),
}

PAGES = []

def P(path, title, cat, imgkey, intro, signs, options, faqs, kind="service", desc=None):
    PAGES.append(dict(path=path, title=title, cat=cat, img=imgkey, intro=intro,
                      signs=signs, options=options, faqs=faqs, kind=kind, desc=desc))

# ---------- Plumbing services: pipe services (6) ----------
P("services/pipe-repair", "Pipe Repair", "Pipe Services", "pipe_repair_wrench",
  "Pipe repair covers finding and fixing damaged water supply and drainage pipes before a small defect becomes water damage. The right fix depends on the pipe material, where the damage sits, and whether the surrounding pipework is still sound.",
  ["Visible drips, damp patches or staining below or around a pipe run", "A drop in water pressure at one fixture or across the home", "Hissing, banging or gurgling sounds from walls or floors", "Discoloured water after the supply has been off for a while", "A water meter that keeps moving when every outlet is closed"],
  [("Localised repair", "Cutting out a short damaged section and joining in new pipe where the rest of the run is healthy."),
   ("Joint and fitting renewal", "Replacing failed compression, push-fit or threaded joints, which are common leak points."),
   ("Section replacement", "Replacing a longer run when corrosion or scale affects more than one spot."),
   ("Temporary isolation", "Closing the relevant valve and draining the section so water stops while a permanent repair is planned.")],
  [("Can a leaking pipe wait?", "A slow drip can still damage timber, plaster and flooring over time, and leaks rarely improve on their own. Isolate the supply to that section if you can and arrange an inspection."),
   ("Repair or replace: how is it decided?", "Age, material, access and the condition of the rest of the run matter most. Repeated leaks on the same run usually point to replacement being better value over time.")])

P("services/pipe-replacement", "Pipe Replacement", "Pipe Services", "install_steel_pipes",
  "Pipe replacement means removing worn, corroded or undersized pipework and installing new pipe in a suitable modern material. It is often planned work during renovation, but it is also the lasting answer when repairs keep failing on the same run.",
  ["Repeated leaks at different points on the same pipe run", "Rusty or discoloured water from older metal pipework", "Persistently low pressure caused by internal scale build-up", "Pipe material that is at or past its expected service life", "Planned renovation that exposes pipework anyway"],
  [("Partial re-pipe", "Replacing the worst runs first, for example a single bathroom feed, while sound pipework stays."),
   ("Full re-pipe", "Replacing the supply pipework throughout the property, usually staged room by room."),
   ("Material choice", "Copper, PEX and other approved materials each suit different layouts, budgets and local rules."),
   ("Access planning", "Agreeing in advance which floors, walls or ceilings need opening and how they will be made good.")],
  [("How disruptive is pipe replacement?", "It depends on access. Surface or accessible runs are quick; concealed runs need planned openings. A good quote explains access, water shut-off periods and making-good before work starts."),
   ("Which pipe material is best?", "There is no single best material. Suitability depends on water chemistry, temperature, layout, local code and budget, which is why the choice should be explained in writing.")])

P("services/burst-pipe-repair", "Burst Pipe Repair", "Pipe Services", "spanner_pipes",
  "A burst pipe releases water quickly and can damage floors, ceilings and electrics within minutes. The first job is always to stop the water, then to repair or replace the failed section and check for related damage.",
  ["Water spraying or pouring from a pipe, wall or ceiling", "A sudden loss of pressure across the home", "Loud banging followed by the sound of running water", "Rapidly spreading wet patches or bulging plaster", "No water at fixtures despite the main supply being open"],
  [("Emergency isolation", "Closing the main stop valve, or the nearest isolation valve, and opening a low tap to drain the system."),
   ("Cut-out repair", "Removing the split section and joining in new pipe once the area is dry and accessible."),
   ("Freeze damage checks", "Inspecting neighbouring sections, because freezing often weakens more than the point that split."),
   ("Drying and making good", "Removing standing water, drying the structure and repairing finishes after the pipe is sound.")],
  [("What should I do first if a pipe bursts?", "Turn off the main water supply if it is safe to reach, switch off electricity to affected areas if water is near fittings, then contact a qualified plumber. Avoid standing in water near electrical equipment."),
   ("Why do pipes burst?", "Freezing, corrosion, excessive pressure and physical damage are the usual causes. Frozen water expands, and the split often appears when the ice thaws.")])

P("services/leaking-pipe-repair", "Leaking Pipe Repair", "Pipe Services", "faucet_droplets",
  "Leaking pipe repair deals with slow drips and weeping joints that are easy to ignore and expensive to leave. Even a small continuous leak wastes water and keeps building materials damp, which encourages mould and rot.",
  ["Drips from a joint, valve or flexible connector", "Green or white mineral deposits around fittings", "Musty smells from cupboards or under floors", "Warped flooring or swollen cabinet bases near pipework", "Higher water use with no change in habits"],
  [("Joint resealing", "Remaking a joint with new seals, tape or compound where threads and faces are sound."),
   ("Connector replacement", "Swapping aged flexible hoses and washers, a frequent source of slow leaks under sinks."),
   ("Section repair", "Cutting out pinholed or corroded pipe and joining in new material."),
   ("Leak tracing", "Working back from the visible damp to the actual source, which is often not where the stain appears.")],
  [("Is a slow drip urgent?", "It is rarely an emergency, but it should not wait for months. Continuous moisture damages materials quietly, so book an inspection and isolate the section if the drip is steady."),
   ("Why does the stain appear away from the leak?", "Water tracks along pipes, joists and cables before it drips, so the visible mark can be some distance from the failed joint.")])

P("services/frozen-pipe-solutions", "Frozen Pipe Solutions", "Pipe Services", "pipes_wall",
  "Frozen pipe solutions cover safe thawing, repairing freeze damage, and insulating vulnerable runs so the problem does not return next winter. Pipes in unheated spaces, external walls and lofts are most at risk.",
  ["No water, or only a trickle, from a tap on a cold morning", "Frost visible on an exposed pipe", "A bulge or split in a pipe after a cold snap", "Unusual smells from a drain that will not clear in freezing weather", "A boiler or heating circuit that stops circulating"],
  [("Safe thawing", "Warming the pipe gently from the tap end with warm air or cloths, never a naked flame."),
   ("Insulation and lagging", "Fitting pipe insulation and sealing draughts around vulnerable runs."),
   ("Rerouting", "Moving pipework away from cold external walls into warmer internal routes."),
   ("Repair after thaw", "Checking for splits once flow returns, because damage often shows only after thawing.")],
  [("How do I thaw a frozen pipe safely?", "Open the affected tap, then warm the pipe gradually with a hair dryer on a low setting or warm cloths, starting nearest the tap. Never use a blowtorch or open flame."),
   ("Should I turn the water off?", "If you suspect a split, close the main stop valve before thawing so a burst does not flood the property as ice melts.")])

P("services/water-line-installation", "Water Line Installation", "Pipe Services", "pipe_construction",
  "Water line installation covers new supply pipework from the property boundary or meter to the fixtures inside, and new branches for extensions, bathrooms and appliances. Correct sizing keeps pressure and flow right at every outlet.",
  ["Building an extension, annex or new bathroom", "Replacing an old or undersized incoming supply pipe", "Low flow when several fixtures run at the same time", "A new appliance that needs a dedicated water feed", "Relocating a kitchen or utility room"],
  [("Incoming supply renewal", "Replacing the underground pipe from the boundary to the internal stop valve."),
   ("Branch installation", "Adding new feeds for fixtures, with isolation valves so future maintenance is easy."),
   ("Sizing and pressure checks", "Matching pipe diameter to demand so showers and appliances do not starve each other."),
   ("Testing and flushing", "Pressure testing new pipework and flushing before fixtures are connected.")],
  [("Who is responsible for the water line?", "Responsibility usually splits at the property boundary or meter: the water supplier maintains its side, and the property owner maintains the pipe from the boundary inward. Local rules vary, so confirm before digging."),
   ("Does a bigger pipe always help?", "A larger supply pipe can improve flow, but internal restrictions, valves and fixture design also matter. A pressure and flow check shows where the limit really is.")])

# ---------- Plumbing services: water heaters (6) ----------
P("services/water-heater-installation", "Water Heater Installation", "Water Heaters", "laundry_heater",
  "Water heater installation means choosing a system sized for the household, positioning it safely, and connecting water, energy and discharge pipework to current standards. Good installation decides reliability and running cost for years.",
  ["A new build, extension or added bathroom increasing hot water demand", "An existing heater that is old, unreliable or undersized", "Long waits for hot water at distant fixtures", "Running out of hot water during normal use", "Planning a switch between tank and tankless systems"],
  [("Tank systems", "Store heated water ready for use; simpler and often cheaper to install, with standby heat loss."),
   ("Tankless systems", "Heat water on demand; compact and efficient for steady demand, but need adequate energy supply and flow."),
   ("Sizing assessment", "Matching capacity or flow rate to bathrooms, occupants and peak-time use."),
   ("Safety components", "Temperature and pressure relief, expansion control and correct discharge routing where required.")],
  [("How is the right size chosen?", "Installers look at the number of bathrooms, occupants, fixtures used at the same time and, for tankless units, the required flow rate and temperature rise."),
   ("Can any heater go in any location?", "No. Venting, clearances, drainage, energy supply and access for maintenance all constrain placement, and local code governs the details.")])

P("services/water-heater-repair", "Water Heater Repair", "Water Heaters", "boiler_hands",
  "Water heater repair covers diagnosing why hot water is missing, inconsistent, noisy or leaking, and fixing the failed component where that is safe and economical. Some faults are simple; others signal the end of the unit life.",
  ["No hot water, or water that runs cold quickly", "Water that is far hotter or cooler than the thermostat setting", "Rumbling, popping or banging sounds from the tank", "Water pooling around the base of the heater", "Rusty or metallic-smelling hot water"],
  [("Heating element or burner faults", "Testing and replacing failed electric elements, thermostats or ignition components."),
   ("Sediment flushing", "Draining and flushing mineral sediment that causes noise and inefficiency."),
   ("Valve and fitting repair", "Renewing leaking valves, unions and the temperature and pressure relief valve where needed."),
   ("Honest repair-versus-replace advice", "Comparing repair cost and remaining life against replacement, especially for older tanks.")],
  [("Is a leaking water heater repairable?", "Leaks from fittings or valves often are. A leak from the tank body itself usually means replacement, because the tank lining has failed."),
   ("Why does the heater rumble?", "Sediment on the tank floor traps water that boils and pops. Flushing helps, and regular maintenance slows the build-up.")])

P("services/water-heater-replacement", "Water Heater Replacement", "Water Heaters", "water_heater_bath",
  "Water heater replacement is the planned swap of an ageing or failed unit for a correctly sized modern system. Planning ahead, rather than waiting for a leak, gives more choice on type, size and timing.",
  ["The heater is beyond its expected service life", "Repeated repairs in a short period", "Corrosion or moisture around the tank base", "Hot water demand has outgrown the current unit", "Efficiency upgrades planned alongside other work"],
  [("Like-for-like replacement", "Swapping a similar tank where the existing setup already suits the household."),
   ("System change", "Moving between tank and tankless, or between energy sources, with the pipework changes that requires."),
   ("Code and safety updates", "Bringing relief discharge, expansion and isolation arrangements up to current requirements."),
   ("Removal and disposal", "Draining, disconnecting and removing the old unit responsibly.")],
  [("Should I replace before it fails?", "If the unit is old and showing corrosion or repeated faults, planned replacement avoids an emergency with no hot water and possible leak damage."),
   ("Will a new heater lower running costs?", "Modern insulation and controls usually help, but savings depend on usage, energy prices and correct sizing. Be wary of any guaranteed figure.")])

P("services/tank-water-heaters", "Tank Water Heaters", "Water Heaters", "boiler_bathroom",
  "Tank water heaters store a volume of hot water ready for use and suit homes with high peak demand, such as several showers at once. Capacity, recovery rate and insulation quality decide how well a tank performs.",
  ["Running out of hot water at peak times", "A tank showing rust, moisture or age-related faults", "Planning capacity for a growing household", "Comparing stored hot water against on-demand systems", "Checking whether insulation and controls can be improved"],
  [("Capacity choices", "Matching stored volume to bathrooms and occupants so peak demand is covered."),
   ("Recovery rate", "How quickly the tank reheats after heavy use, which matters as much as size."),
   ("Insulation and standby loss", "Better-insulated tanks lose less heat while water waits to be used."),
   ("Maintenance access", "Space to flush sediment, test valves and replace anodes where fitted.")],
  [("How long does a tank water heater last?", "Life varies with water quality, maintenance and build quality. Corrosion signs and repeated faults are better replacement signals than age alone."),
   ("Is a bigger tank always better?", "Oversized tanks waste energy heating unused water. Correct sizing for real peak demand performs best.")])

P("services/tankless-water-heaters", "Tankless Water Heaters", "Water Heaters", "bath_washer",
  "Tankless water heaters heat water only when a tap opens, so there is no stored volume and no standby loss. They suit steady, moderate demand and small spaces, provided the energy supply and flow rate are adequate.",
  ["Limited space for a storage tank", "Wanting hot water that does not run out during long, steady use", "High standby losses from an old, poorly insulated tank", "Planning a system change during renovation", "Checking whether gas or electrical supply can support on-demand heating"],
  [("Flow rate sizing", "Matching the unit output to the fixtures likely to run together, at the needed temperature rise."),
   ("Energy supply checks", "Confirming gas line size or electrical capacity before committing to a model."),
   ("Descaling and filtration", "Protecting the heat exchanger in hard-water areas with maintenance and, where suitable, treatment."),
   ("Placement and venting", "Wall mounting with correct venting, condensate handling and service clearances.")],
  [("Do tankless heaters ever run out?", "They do not run out of stored water, but flow is limited: opening too many outlets at once can drop temperature or pressure if the unit is undersized."),
   ("Is tankless always cheaper to run?", "Avoiding standby loss helps, but installation cost, energy prices and usage patterns decide the overall picture. Compare total cost, not just efficiency claims.")])

P("services/water-heater-maintenance", "Water Heater Maintenance", "Water Heaters", "water_pump_tech",
  "Water heater maintenance keeps hot water reliable, efficient and safe. Flushing sediment, testing safety valves and checking for corrosion are simple tasks that prevent the most common failures.",
  ["Rumbling or popping sounds during heating", "Hot water that smells metallic or looks rusty", "Longer recovery times than when the unit was new", "Moisture or corrosion around fittings", "No service history for several years"],
  [("Tank flushing", "Draining sediment that insulates the tank floor and wastes energy."),
   ("Anode rod checks", "Inspecting the sacrificial anode that protects a steel tank from corrosion, where fitted."),
   ("Safety valve testing", "Confirming the temperature and pressure relief valve operates and discharges safely."),
   ("Tankless descaling", "Circulating descaler through the heat exchanger in hard-water areas.")],
  [("How often should a water heater be serviced?", "Annual checks are a common recommendation, with flushing frequency depending on water hardness and manufacturer guidance."),
   ("Can I maintain it myself?", "Some checks are straightforward, but relief valves, gas components and electrical work belong with qualified professionals. Follow the manufacturer instructions and local rules.")])

# ---------- Plumbing services: emergency plumbing (6) ----------
P("services/emergency-plumbing", "Emergency Plumbing", "Emergency Plumbing", "plumber_ready",
  "Emergency plumbing guidance helps you act safely in the first minutes of a burst pipe, major leak or overflow: stop the water, protect people and electrics, then get qualified help. This site provides information only and does not claim emergency availability.",
  ["Water escaping where it should not be, and not stopping", "A burst or split pipe, or a failed flexible hose", "Sewage backing up into fixtures", "No water supply at all with no explanation", "A leak near electrical fittings or equipment"],
  [("Stop the water", "Close the main stop valve if it is safe to reach, or the isolation valve for the affected fixture."),
   ("Protect electrics", "Switch off power to affected areas if water is near sockets, lights or appliances, without standing in water to do it."),
   ("Contain and document", "Move belongings, catch drips, and photograph damage for any insurance claim."),
   ("Call a qualified professional", "Describe what happened, where the water is coming from and whether the supply is off.")],
  [("What counts as a plumbing emergency?", "Uncontrolled water, sewage back-up, or a leak threatening electrics or the structure. A slow drip with the supply isolated can usually wait for a booked visit."),
   ("Where is the main stop valve?", "Commonly near where the supply enters the property, under a sink or in a utility area. Finding and testing it before an emergency is one of the best preparations you can make.")])

P("services/leak-detection", "Leak Detection", "Emergency Plumbing", "manifold_gauges",
  "Leak detection finds hidden water loss without tearing the property apart first. Meter checks, pressure testing, acoustic listening and thermal imaging each suit different pipe layouts and materials.",
  ["A water meter moving when all outlets are closed", "Damp patches, peeling paint or musty smells with no visible source", "Unexplained increases in water use", "Warm spots on floors above hot water pipework", "The sound of running water when nothing is on"],
  [("Meter and isolation tests", "Confirming a leak exists and narrowing it to a section of the system."),
   ("Pressure testing", "Pressurising a section and watching for decay that confirms and locates loss."),
   ("Acoustic detection", "Listening equipment that picks up the sound of escaping water through floors and walls."),
   ("Thermal imaging", "Heat patterns that reveal hot water leaks and damp spread behind surfaces.")],
  [("How can I check for a leak myself?", "Turn off all outlets and appliances that use water, note the meter reading, wait without using water, then check again. Movement suggests a leak somewhere on your side of the meter."),
   ("Will detection mean digging everywhere?", "Good detection narrows the location first, so opening up is targeted rather than exploratory across whole rooms.")])

P("services/burst-pipe-emergencies", "Burst Pipe Emergencies", "Emergency Plumbing", "workers_pipe_outdoor",
  "Burst pipe emergencies need a calm sequence: isolate the water, make electrics safe, limit damage, then repair. Knowing your stop valve location in advance saves the most damage.",
  ["Water spraying from a pipe or through a ceiling", "A sudden drop in pressure with the sound of running water", "Flooding spreading from a utility area or bathroom", "A split visible on an exposed pipe after frost", "Ceiling plaster sagging under collected water"],
  [("Isolate and drain", "Close the main stop valve and open a low tap to relieve pressure and drain the system."),
   ("Make it safe", "Keep people away from water near electrics; switch off affected circuits from a dry location."),
   ("Limit damage", "Move belongings, lift rugs, and catch or divert water where you safely can."),
   ("Repair and check", "Replace the failed section and inspect nearby pipework for freeze or corrosion damage.")],
  [("The ceiling is bulging with water. What now?", "Keep clear of the area, isolate the water above if possible, and get professional help. Collected water is heavy and plaster can give way without warning."),
   ("Can I use a temporary clamp or tape?", "A repair clamp can slow a leak on an accessible straight section, but it is a holding measure until proper repair, not a permanent fix.")])

P("services/overflowing-toilets", "Overflowing Toilets", "Emergency Plumbing", "toilet_bath",
  "An overflowing toilet is usually a blockage in the bowl trap or the drain beyond it, sometimes combined with a fill valve that will not stop. Stopping the water first keeps a bad minute from becoming a flood.",
  ["Water rising in the bowl after flushing", "Gurgling from other fixtures when the toilet flushes", "Slow drainage from the bowl over several days", "Water leaking at the base of the toilet", "A cistern that keeps running or refilling"],
  [("Stop the flow", "Close the toilet isolation valve, or lift the cistern lid and hold the float up to stop filling."),
   ("Clear the blockage", "A plunger with a proper seal clears many bowl blockages; avoid flushing again until water falls."),
   ("Check the drain beyond", "Repeated overflows, or other fixtures backing up, point to a drain or sewer problem."),
   ("Renew seals and valves", "Replacing the base seal and worn fill or flush valves stops leaks and running cisterns.")],
  [("Why does the toilet overflow instead of just blocking?", "Each flush adds a full cistern of water. If the outlet is blocked, that water has nowhere to go except over the rim, which is why stopping the fill matters."),
   ("Is chemical drain cleaner a good idea here?", "Generally no. It can damage seals, create a hazard for whoever clears the blockage, and rarely solves a toilet trap blockage.")])

P("services/water-supply-problems", "Water Supply Problems", "Emergency Plumbing", "water_meters",
  "Water supply problems range from no water at all to weak flow, discolouration or strange taste. Working out whether the cause is inside the property or in the public supply is the first diagnostic step.",
  ["No water at any fixture", "Low pressure throughout the home", "Brown, cloudy or rusty water", "Water that tastes or smells unusual", "Pressure that drops when a second tap opens"],
  [("Check the boundary", "Ask neighbours whether they are affected, and check the stop valve and meter position."),
   ("Internal restrictions", "Partly closed valves, scaled pipework and blocked filters or aerators inside the property."),
   ("Pressure regulation", "Fitting or adjusting a pressure-reducing valve where supply pressure is too high."),
   ("Supplier reporting", "Discolouration or outages on the public side belong with the water supplier, who can advise on flushing and safety.")],
  [("How do I know if it is my plumbing or the supply?", "If neighbours have the same problem, it is likely the public supply. If only your property is affected, check the stop valve first, then internal valves and filters."),
   ("Is discoloured water safe?", "Do not drink discoloured water until the supplier advises. Run a cold tap to see if it clears, and report persistent discolouration.")])

P("services/plumbing-troubleshooting", "Plumbing Troubleshooting", "Emergency Plumbing", "wrench_closeup",
  "Plumbing troubleshooting is a structured way to narrow a symptom to a cause before parts are replaced. Pressure, flow, drainage and noise problems each have a short list of usual suspects worth checking in order.",
  ["Symptoms that come and go without a clear pattern", "One fixture behaving differently from the rest", "Noises such as banging, whistling or gurgling", "Slow drainage in one room but not others", "Hot water problems that affect only part of the home"],
  [("Isolate the scope", "Decide whether the problem affects one fixture, one room, hot or cold only, or the whole property."),
   ("Check the simple causes", "Aerators, filters, partly closed valves and visible leaks explain many symptoms."),
   ("Test pressure and flow", "Simple gauge and timed-fill checks separate supply problems from fixture problems."),
   ("Record and report", "Notes on when it happens and what else was running help a professional diagnose faster.")],
  [("Where should troubleshooting start?", "With scope: one fixture or everywhere, hot or cold, sudden or gradual. That single distinction removes most possible causes."),
   ("When should I stop and call a professional?", "When water is uncontrolled, sewage is involved, gas or electrical components are in play, or the cause is hidden behind walls or floors.")])

# ---------- Plumbing services: fixtures and installation (6) ----------
P("services/faucet-installation", "Faucet Installation", "Fixtures & Installation", "faucet_running",
  "Faucet installation covers choosing a tap that suits the sink, water pressure and pipework, then fitting it with sound seals and isolation valves. A well-chosen faucet is easier to use and cheaper to maintain.",
  ["A dripping or stiff tap that repair parts no longer fix", "Low flow from a scaled or worn cartridge", "Renovating a kitchen or bathroom", "Wanting a pull-out spray, filter tap or different finish", "Corrosion around the base of the existing faucet"],
  [("Compatibility checks", "Mounting holes, deck thickness, pressure range and connector sizes confirmed before buying."),
   ("Cartridge and valve types", "Ceramic disc, compression and thermostatic options for different uses."),
   ("Isolation valves", "Fitting service valves so future cartridge changes do not need a full shut-off."),
   ("Testing and flushing", "Checking for leaks, flow and temperature balance after fitting.")],
  [("Why does my new faucet have weak flow?", "Modern faucets may include flow restrictors, and some designs need higher pressure than older plumbing provides. Check the specified pressure range before purchase."),
   ("Can a dripping faucet be repaired instead?", "Often yes: cartridges, washers and seals are replaceable on many models. Replacement makes sense when the body is corroded or parts are unavailable.")])

P("services/sink-installation", "Sink Installation", "Fixtures & Installation", "kitchen_sink_white",
  "Sink installation brings together the basin, faucet, waste, trap and supply connections as one watertight system. Alignment and sealing decide whether the result stays dry under daily use.",
  ["Replacing a cracked, stained or undersized sink", "Kitchen or bathroom renovation", "Persistent leaks from waste or trap connections", "Adding a utility or laundry sink", "Changing from inset to undermount or farmhouse styles"],
  [("Mounting styles", "Inset, undermount, vessel and pedestal basins each need different support and sealing."),
   ("Waste and trap fitting", "Correct trap type and fall so the sink drains freely without odours returning."),
   ("Supply connections", "Flexible or rigid connectors with isolation valves and sound washers."),
   ("Sealing and testing", "Sealing the rim and waste, then filling and draining to prove every joint.")],
  [("What causes leaks under a new sink?", "Usually the waste seal, trap joints or supply washers. A fill-and-drain test with dry paper under each joint finds the culprit quickly."),
   ("Does the sink choice affect plumbing?", "Yes. Bowl depth, waste position and faucet holes all affect pipework, so choose the sink before finalising cabinet and pipe positions.")])

P("services/toilet-installation", "Toilet Installation", "Fixtures & Installation", "toilet_small",
  "Toilet installation covers setting the pan level and sealed to the soil pipe, connecting the cistern or flush system, and proving the flush clears properly. Small alignment errors cause leaks and poor flushing for years.",
  ["A cracked pan or cistern", "Repeated blockages from a poor flush design", "Leaks at the base or from the cistern connections", "Bathroom renovation or layout change", "Wanting a water-saving or comfort-height model"],
  [("Soil connection", "A sound pan connector, correctly aligned, is the most important seal in the room."),
   ("Flush systems", "Close-coupled, back-to-wall and wall-hung options with different access needs."),
   ("Water supply", "Isolation valve and a fill valve set to the correct level to prevent waste."),
   ("Testing", "Several flushes checked for leaks at the base, supply and cistern joints.")],
  [("Why does water appear at the base of the toilet?", "A failed pan connector or base seal, or condensation in humid rooms. Drying the area and flushing while watching distinguishes the two."),
   ("Can any toilet fit any bathroom?", "Soil pipe position, outlet direction and space decide what fits without moving pipework. Measure before buying.")])

P("services/shower-installation", "Shower Installation", "Fixtures & Installation", "shower_glass",
  "Shower installation combines water supply, temperature control, drainage and waterproofing. The valve and tray details matter as much as the visible head and screen.",
  ["Replacing a leaking or unreliable shower valve", "Adding an en-suite or converting a bath to a shower", "Poor temperature stability during use", "Low pressure at the shower head", "Renovating a bathroom with a walk-in design"],
  [("Valve types", "Thermostatic valves hold temperature steady when other outlets open; manual mixers cost less."),
   ("Tray, screen and drainage", "Correct falls to the waste and sealed tray edges prevent the most common shower leaks."),
   ("Pressure and flow checks", "Confirming the supply can feed the chosen head, especially large rainfall designs."),
   ("Waterproofing", "Tanked walls and sealed joints behind tiles where the design requires it.")],
  [("Why does the shower go cold when a tap opens?", "Pressure changes affect manual mixers. A thermostatic valve compensates, and balanced hot and cold supplies help further."),
   ("Is a pump always needed for a good shower?", "No. Many supplies feed a shower well. A pump suits low-pressure gravity systems, and the right choice depends on measured pressure and flow.")])

P("services/bathtub-plumbing", "Bathtub Plumbing", "Fixtures & Installation", "bath_tub",
  "Bathtub plumbing covers the filler, waste and overflow, support and sealing that let a bath fill, hold and drain without leaks. Freestanding designs add floor-standing pipework that must be planned early.",
  ["Replacing a worn or damaged bath", "Leaks from the waste or overflow assembly", "Slow drainage from the bath", "Renovating with a freestanding or whirlpool bath", "Taps that drip or are hard to operate"],
  [("Filler options", "Deck-mounted, wall-mounted and floor-standing fillers with different pipe routes."),
   ("Waste and overflow", "Combined assemblies that must be sealed and accessible for future maintenance."),
   ("Support and levelling", "Feet, frames and battens so the bath does not flex and break its seals."),
   ("Access panels", "Planning removable access to the waste and connections before tiling.")],
  [("Why does the bath drain slowly?", "Hair and soap build-up in the waste or trap is the usual cause. Repeated slow drainage across fixtures points further down the drain."),
   ("Can a freestanding bath go anywhere?", "The waste and filler positions must reach floor pipework, so layout and floor construction decide placement. Plan before ordering.")])

P("services/kitchen-plumbing", "Kitchen Plumbing", "Fixtures & Installation", "kitchen_faucet_chrome",
  "Kitchen plumbing ties together the sink, faucet, dishwasher, washing machine and any filter or boiling-water tap. Good layout keeps connections accessible and prevents the under-sink leaks that damage cabinets.",
  ["Kitchen renovation or layout change", "Leaks or smells under the sink", "Adding a dishwasher, filter tap or waste disposal unit", "Slow drainage from the kitchen sink", "Appliances that need new supply or waste connections"],
  [("Sink and faucet fitting", "Chosen together so holes, reach and pressure range match the worktop and supply."),
   ("Appliance connections", "Dedicated isolation valves and correct waste connections for dishwashers and washers."),
   ("Trap and waste layout", "A trap arrangement that drains freely, resists odours and leaves cupboard space usable."),
   ("Leak protection", "Sound hoses, accessible valves and, where suitable, leak detection under the sink.")],
  [("Why does the under-sink cupboard smell?", "A dry or poorly vented trap, food build-up in the waste, or a slow leak keeping materials damp. Check each in turn."),
   ("Can a dishwasher share the sink waste?", "Yes, with the correct spigot connection and hose routing that prevents backflow into the machine.")])

# ---------- Drainage and sewer (8) ----------
P("drainage-sewer/drain-cleaning", "Drain Cleaning", "Drainage & Sewer", "sink_drain_chrome",
  "Drain cleaning removes the build-up of hair, grease, soap and debris that narrows pipes and slows drainage. The right method depends on where the blockage sits and what the pipe is made of.",
  ["Water draining slowly from sinks, baths or showers", "Gurgling sounds as water leaves a fixture", "Unpleasant smells from plug holes", "Water backing up into another fixture", "Frequent minor blockages in the same drain"],
  [("Manual clearing", "Removing hair and debris from traps and accessible waste sections."),
   ("Drain snakes and augers", "Reaching blockages further along branch pipes without chemicals."),
   ("High-pressure jetting", "Water jetting that scours grease and scale from larger drain runs."),
   ("Camera inspection", "Confirming the pipe is clear and checking for damage that causes repeat blockages.")],
  [("Are chemical drain cleaners safe?", "They can damage some pipe materials and seals, and they make later manual clearing hazardous. Mechanical clearing is usually the safer first choice."),
   ("How often should drains be cleaned?", "There is no fixed schedule for most homes. Recurring slow drainage is the signal to clean and, if it returns quickly, to inspect with a camera.")])

P("drainage-sewer/clogged-drain-repair", "Clogged Drain Repair", "Drainage & Sewer", "under_sink",
  "Clogged drain repair goes beyond clearing: it fixes the damaged trap, misaligned joint or collapsed section that keeps catching debris. Repeat clogs in the same place almost always have a physical cause.",
  ["The same drain blocking again within weeks of clearing", "Leaks from trap joints when the sink drains", "A trap or waste pipe that is cracked, sagging or poorly sloped", "Standing water visible in an inspection chamber", "Odours that return soon after cleaning"],
  [("Trap and waste renewal", "Replacing cracked or badly aligned traps and waste pipes under fixtures."),
   ("Re-grading pipe runs", "Correcting falls so water carries solids away instead of dropping them."),
   ("Joint repair", "Remaking displaced joints that snag paper and debris."),
   ("Section replacement", "Cutting out crushed or root-damaged drain sections and joining in new pipe.")],
  [("Why does the same drain keep clogging?", "A lip, sag, rough joint or partial collapse catches material at the same point. Camera inspection shows exactly where and why."),
   ("Is plunging enough?", "A plunger clears soft blockages near the fixture. If plunging stops working, the cause is usually deeper or structural.")])

P("drainage-sewer/sewer-line-repair", "Sewer Line Repair", "Drainage & Sewer", "pipes_urban_wall",
  "Sewer line repair fixes the underground pipe carrying waste from the property to the public sewer or septic system. Camera inspection first means repair is targeted at the actual defect, not guessed from symptoms.",
  ["Multiple fixtures draining slowly or backing up together", "Sewage odours in the garden or near inspection chambers", "Patches of unusually lush grass over the sewer route", "Gurgling toilets and drains across the property", "Ground settlement or sinkholes near the drain run"],
  [("Spot repair", "Excavating and repairing a single damaged section where the rest of the line is sound."),
   ("Pipe lining", "Installing a cured liner inside the existing pipe to seal cracks and joints with minimal digging."),
   ("Root removal and sealing", "Cutting out invading roots and sealing the joints they entered through."),
   ("Chamber repair", "Rebuilding inspection chambers and benching that cause blockages and leaks.")],
  [("Who owns the sewer line?", "Ownership and responsibility for shared or public sewers vary by region and property age. Confirm responsibility before commissioning excavation, as the water company may own part of the run."),
   ("How is damage confirmed?", "A camera survey records cracks, roots, displaced joints and collapses, so repair options are based on evidence.")])

P("drainage-sewer/sewer-line-replacement", "Sewer Line Replacement", "Drainage & Sewer", "pvc_pipes",
  "Sewer line replacement is the lasting answer when a line is collapsed, badly displaced or failing along its length. Modern plastic pipe, correctly bedded and graded, should serve for decades.",
  ["A collapsed or severely deformed pipe on camera survey", "Repeated blockages despite cleaning and spot repairs", "Old clay or pitch-fibre pipe breaking down along its length", "Major root invasion at multiple joints", "Planned building work that exposes the line anyway"],
  [("Open-cut replacement", "Excavating the full run and laying new pipe on a prepared bed with correct fall."),
   ("Trenchless methods", "Pipe bursting or lining that renews the line with far less surface disruption, where conditions suit."),
   ("Route and chamber planning", "Confirming the route, depths, connections and inspection access before digging."),
   ("Testing and reinstatement", "Air or water testing the new line and making good surfaces afterwards.")],
  [("Lining or full replacement: which is right?", "Lining suits pipes that are cracked but still round and aligned. Collapsed, back-falling or severely displaced lines usually need replacement."),
   ("How long does replacement take?", "It depends on length, depth, access and reinstatement. A written scope with stages and water or drainage shut-off periods should come before work starts.")])

P("drainage-sewer/sewer-inspection", "Sewer Inspection", "Drainage & Sewer", "valves_gauges",
  "Sewer inspection uses a camera pushed through the drain to record its condition from inside. It turns guesswork about blockages, roots and damage into a recorded, shareable diagnosis.",
  ["Buying or selling a property and wanting drain condition evidence", "Repeat blockages with no obvious cause", "Suspected root invasion or pipe damage", "Planning an extension over or near existing drains", "Checking a repair or new installation before backfilling"],
  [("CCTV camera survey", "A recorded pass through the line noting defects, connections and measurements."),
   ("Sonar location", "Tracing the camera head from above ground to mark the exact route and depth."),
   ("Condition reporting", "A written report grading defects and recommending repair, lining or monitoring."),
   ("Pre-purchase surveys", "Evidence for negotiation and planning before committing to a property.")],
  [("What can a camera actually see?", "Cracks, displaced joints, roots, scale, standing water from poor falls, and connections. It cannot see through a full blockage until that is cleared."),
   ("Is inspection worth it for one blockage?", "For a first, simple blockage, clearing may be enough. Inspection pays off when blockages repeat or property decisions depend on drain condition.")])

P("drainage-sewer/drain-pipe-installation", "Drain Pipe Installation", "Drainage & Sewer", "pipe_network_valves",
  "Drain pipe installation covers new waste and soil pipework for bathrooms, kitchens, extensions and outbuildings. Correct diameter, fall and venting keep the system draining quietly without odours or siphoning traps.",
  ["Adding a bathroom, en-suite or utility room", "Moving a kitchen or toilet to a new position", "Replacing undersized or poorly routed waste pipes", "Building an extension or garden room with plumbing", "Converting a garage or basement space"],
  [("Soil and waste sizing", "Matching pipe diameter to the fixtures served, from basin wastes to soil stacks."),
   ("Falls and routing", "Maintaining steady gradients that carry solids without leaving them behind."),
   ("Venting", "Air admittance valves or vent pipes that protect trap seals from siphoning."),
   ("Access for maintenance", "Rodding points and inspection chambers placed where future clearing is realistic.")],
  [("Why does drain fall matter so much?", "Too flat and solids settle; too steep and water outruns solids. Both cause blockages, which is why gradients are specified rather than guessed."),
   ("Can new drains connect anywhere?", "Connections to existing stacks and sewers are regulated in most regions and may need approval or inspection. Confirm local rules first.")])

P("drainage-sewer/stormwater-drainage", "Stormwater Drainage", "Drainage & Sewer", "pipes_pattern",
  "Stormwater drainage manages rainwater from roofs, drives and paved areas so it does not flood the property or overload foul sewers. Gutters, downpipes, gullies and soakaways each play a part.",
  ["Water pooling against walls after rain", "Overflowing gutters or downpipes", "Damp at the base of external walls", "A driveway or patio that floods in heavy rain", "Drains that surcharge during storms"],
  [("Gutter and downpipe repair", "Clearing, resealing and correctly sizing rainwater goods for the roof area."),
   ("Gullies and channel drains", "Collecting surface water at thresholds, drives and patios."),
   ("Soakaways", "Dispersing rainwater into the ground where soil and regulations allow."),
   ("Separating systems", "Keeping rainwater out of foul drains where combined systems overload.")],
  [("Can rainwater go into the sewer?", "In many regions new rainwater connections to foul sewers are restricted. Local drainage rules and the water company decide what is permitted."),
   ("Why does water pool by the wall?", "Blocked gullies, broken underground rainwater pipes or paving that falls toward the building are the usual causes.")])

P("drainage-sewer/main-water-line-services", "Main Water Line Services", "Drainage & Sewer", "workers_pipe_outdoor",
  "Main water line services cover the underground supply pipe from the boundary or meter into the property. Leaks here waste water continuously and can undermine drives and foundations if left.",
  ["A meter moving with all outlets closed and no internal leak found", "Wet or sunken patches along the supply route", "Low pressure that neighbours do not share", "An old lead, galvanised or thin-walled supply pipe", "Planning to upsize the supply for better flow"],
  [("Leak location", "Acoustic and tracer methods that pinpoint underground leaks before digging."),
   ("Spot repair", "Excavating and repairing a single failed joint or section."),
   ("Full renewal", "Replacing the supply pipe, often by moling to reduce surface disruption."),
   ("Stop valve and meter checks", "Confirming the internal stop valve works and the boundary arrangements are clear.")],
  [("Who pays for a main water line leak?", "The section from the boundary into the property is usually the owner responsibility, while the public main belongs to the supplier. Boundaries vary, so confirm before work."),
   ("Is moling always possible?", "Moling suits many gardens and drives, but rocky ground, dense services and sharp route changes can require open excavation instead.")])

# ---------- Water systems (7) ----------
P("water-systems/water-heaters", "Water Heaters", "Water Systems", "laundry_heater",
  "Water heaters are the heart of the hot water system: tank or tankless, gas or electric, sized to the household and maintained for safety. This hub explains the choices and links to detailed installation, repair and maintenance guidance.",
  ["Hot water running out or arriving inconsistently", "An ageing heater with corrosion or repeat faults", "Planning a bathroom addition that raises demand", "Comparing tank and tankless systems", "Wanting lower running costs without guesswork"],
  [("Tank systems", "Stored hot water for high peak demand, with standby losses managed by insulation."),
   ("Tankless systems", "On-demand heating with no storage, sized by flow rate and temperature rise."),
   ("Installation quality", "Sizing, venting, relief discharge and isolation done to current standards."),
   ("Maintenance", "Flushing, anode checks, descaling and safety valve testing on schedule.")],
  [("Tank or tankless: which suits my home?", "Peak demand, space, energy supply and budget decide. Our tank versus tankless comparison page works through each factor."),
   ("What maintenance matters most?", "Sediment control, corrosion protection and safety valve testing prevent the most common and most serious failures.")])

P("water-systems/water-filtration", "Water Filtration", "Water Systems", "faucet_flow_steel",
  "Water filtration improves taste, odour and clarity, and protects appliances and pipework from sediment and scale. The right system starts with knowing what is actually in the water, not with buying the biggest unit.",
  ["Chlorine taste or odour in drinking water", "Sediment or discolouration at taps", "Scale build-up on kettles, shower heads and heaters", "Protecting a tankless heater or new appliances", "Wanting filtered drinking water at one tap"],
  [("Point-of-use filters", "Under-sink or tap-mounted filters for drinking water at a single outlet."),
   ("Whole-house filtration", "Treating all incoming water for sediment, chlorine or specific contaminants."),
   ("Water softeners", "Ion-exchange systems that remove hardness minerals and reduce scale."),
   ("Testing first", "A water test or supplier quality report that targets treatment at real issues.")],
  [("Do I need a softener or a filter?", "Softeners address hardness and scale; filters address taste, odour, sediment and specific contaminants. Some homes benefit from both, many need only one."),
   ("Does filtration remove the need for maintenance?", "No. Cartridges, media and softener salt need scheduled attention, and neglected systems can perform worse than none.")])

P("water-systems/water-pressure-solutions", "Water Pressure Solutions", "Water Systems", "manifold_gauges",
  "Water pressure solutions diagnose and correct pressure that is too low for comfortable showers or too high for fittings and hoses. Measuring first separates supply limits from internal restrictions.",
  ["Weak showers and slow-filling baths", "Pressure dropping when a second outlet opens", "Banging pipes when taps close quickly", "Flexible hoses and valves failing early", "A pressure gauge reading outside the normal range"],
  [("Pressure measurement", "Static and dynamic readings that show what the supply delivers under demand."),
   ("Pressure-reducing valves", "Protecting the system where incoming pressure is excessive."),
   ("Booster pumps and accumulators", "Raising usable pressure or flow where the supply is genuinely weak, subject to local rules."),
   ("Removing restrictions", "Clearing scaled pipework, blocked filters and partly closed valves inside the property.")],
  [("What pressure is normal?", "Typical domestic supplies sit within a broad range, and fixtures specify their own working ranges. A gauge reading at a hose tap is the honest starting point."),
   ("Can I fit a pump on the mains?", "Direct mains pumping is restricted in many regions. Accumulators and break-tank systems are common compliant alternatives; check local rules.")])

P("water-systems/water-supply-systems", "Water Supply Systems", "Water Systems", "stainless_pipes",
  "Water supply systems cover how water enters, is stored, pressurised and distributed around a property: mains-fed, tank-fed and pumped arrangements each behave differently and fail differently.",
  ["Planning a renovation that changes water demand", "A cold water storage tank that is old or uncovered", "Uneven pressure between floors or fixtures", "Wanting to understand stop valves and isolation points", "Converting between tank-fed and mains-fed systems"],
  [("Mains-fed systems", "Direct supply pressure to fixtures and heaters, common in modern installations."),
   ("Tank-fed systems", "Stored cold water feeding by gravity, still found in many older properties."),
   ("Pumped systems", "Boosting pressure or flow where gravity or mains supply falls short."),
   ("Isolation and labelling", "Valves that let sections be shut off for maintenance without draining everything.")],
  [("Should I remove my cold water tank?", "It depends on supply pressure, heater type and local rules. Conversion suits many homes but must be designed, not assumed."),
   ("Where should isolation valves be?", "At the incoming supply, each bathroom group, the water heater and major appliances, so repairs stay local.")])

P("water-systems/hot-water-systems", "Hot Water Systems", "Water Systems", "boiler_hands",
  "Hot water systems combine the heater, storage, distribution pipework and controls that deliver safe, consistent hot water. Distribution losses and temperature control matter as much as the heater itself.",
  ["Long waits for hot water at distant taps", "Temperature swings when other outlets open", "Scalding risk at baths and showers", "High energy use for modest hot water demand", "Planning a system upgrade or extension"],
  [("Distribution design", "Pipe sizing, routing and insulation that cut waiting time and heat loss."),
   ("Recirculation", "Loops that keep hot water near fixtures in larger properties, with controls to limit waste."),
   ("Temperature control", "Thermostats and thermostatic mixing valves that balance safety and legionella control."),
   ("System balancing", "Matching heater output, storage and demand so peak times stay comfortable.")],
  [("What temperature should hot water be?", "Storage and delivery temperatures involve a safety balance between scalding and bacterial growth. Follow local guidance and manufacturer settings rather than guessing."),
   ("Why does hot water take so long to arrive?", "Distance, pipe diameter and insulation decide the wait. Recirculation or point-of-use heating suits long runs.")])

P("water-systems/water-line-maintenance", "Water Line Maintenance", "Water Systems", "pipes_tiled",
  "Water line maintenance is the routine checking that keeps supply pipework reliable: valves exercised, insulation intact, pressures sane and small leaks caught early.",
  ["A stop valve that has not moved in years", "Insulation missing from pipes in cold spaces", "Mineral deposits or green staining at joints", "Flexible hoses older than their expected life", "No record of where supply pipes run"],
  [("Valve exercising", "Opening and closing stop and isolation valves periodically so they work when needed."),
   ("Insulation checks", "Repairing lagging in lofts, garages and external walls before winter."),
   ("Hose and connector renewal", "Replacing aged flexible connectors before they burst."),
   ("Meter monitoring", "Occasional meter checks with outlets closed to catch hidden leaks early.")],
  [("How often should I check the stop valve?", "A couple of times a year is a sensible habit. A seized stop valve during a burst pipe is a costly discovery."),
   ("Which hoses fail most often?", "Washing machine and dishwasher supply hoses and under-sink flexible connectors. Age, kinks and corrosion are the warning signs.")])

P("water-systems/water-system-troubleshooting", "Water System Troubleshooting", "Water Systems", "valves_gauges",
  "Water system troubleshooting works from symptom to cause across supply, pressure, heating and drainage. A short structured check often identifies whether the fix is a valve, a component or a professional repair.",
  ["Pressure, temperature or flow behaving inconsistently", "Noises from pipes, tanks or heaters", "One part of the home affected while the rest is normal", "Problems that follow recent plumbing work", "Symptoms that change with time of day or demand"],
  [("Map the symptom", "Hot or cold, one fixture or all, sudden or gradual: four answers narrow the cause sharply."),
   ("Check valves and filters", "Partly closed isolation valves and blocked aerators or filters mimic bigger faults."),
   ("Measure pressure and flow", "Simple tests separate supply problems from distribution problems."),
   ("Know the stop points", "Gas, electrical, sewage and hidden-pipe work belong with qualified professionals.")],
  [("What is the most common hidden cause?", "Partly closed valves after earlier work, and blocked aerators or inlet filters. Both are free to check and often missed."),
   ("When is troubleshooting not enough?", "When the cause is concealed, safety-related or recurring. At that point, recorded symptoms plus professional testing beat repeated part swapping.")])

P("water-systems/tank-vs-tankless-water-heaters", "Tank vs Tankless Water Heaters", "Water Systems", "bath_washer",
  "Tank and tankless water heaters solve the same problem differently: stored hot water ready for peak demand, or on-demand heating with no storage. The better choice depends on household demand, space, energy supply and total cost, not on headline efficiency alone.",
  ["Choosing a heater for a new build or major renovation", "Replacing a failed unit and weighing a system change", "Running out of hot water at peak times", "Limited space for a storage tank", "Comparing running costs honestly"],
  [("How tank systems behave", "A tank heats and stores water, so several outlets can draw heavily at once until the store runs down, then recovery time matters. Standby heat loss is the trade-off, reduced by good insulation."),
   ("How tankless systems behave", "A tankless unit fires only when water flows and heats it instantly, so supply continues as long as flow stays within its rated capacity. Exceed that flow and temperature or pressure drops."),
   ("Sizing differences", "Tanks are sized by stored volume and recovery rate; tankless units by flow rate at a given temperature rise. Undersizing either type disappoints at peak times."),
   ("Installation and running cost", "Tankless units often cost more to install and may need gas line or electrical upgrades, while avoiding standby loss. Tanks are usually simpler to install and maintain. Compare total cost over expected life, with local energy prices.")],
  [("Which type lasts longer?", "Both can serve for many years with maintenance. Tank life is often limited by corrosion; tankless life by heat exchanger condition and water quality."),
   ("Can a tankless unit serve a large family home?", "Yes, if sized for simultaneous demand or installed as multiple units. The sizing calculation, not the technology, decides comfort.")],
  kind="guide")

# ---------- Projects (7) ----------
# Project pages describe typical scopes of work. Gallery images are
# illustrative examples, clearly labelled as such, not claimed completions.
P("projects/residential-plumbing", "Residential Plumbing Projects", "Projects", "bath_wood_marble",
  "Residential plumbing projects range from a single bathroom refresh to full re-pipes and heating upgrades. This page outlines typical scopes, sequencing and the decisions homeowners should settle before work starts. Images shown are illustrative examples.",
  ["Planning a bathroom or kitchen renovation", "Re-piping an older home in stages", "Adding an en-suite or utility room", "Upgrading hot water capacity for a growing family", "Fixing recurring leaks and drainage problems together"],
  [("Survey and scope", "Recording existing pipe routes, materials and condition before quoting."),
   ("Sequencing", "First-fix pipework, testing, then fixtures after tiling and decoration."),
   ("Access and making good", "Agreeing openings, protection and reinstatement in writing."),
   ("Testing and handover", "Pressure testing, flushing and showing the owner every isolation valve.")],
  [("What should a residential quote include?", "Scope, materials, access assumptions, making-good, testing, waste removal and what is excluded. Vague quotes produce expensive surprises."),
   ("How are stages usually paid?", "Stage payments tied to completed, tested work are common. Avoid large upfront payments for materials you have not seen.")], kind="project")

P("projects/commercial-plumbing", "Commercial Plumbing Projects", "Projects", "stainless_pipes",
  "Commercial plumbing projects serve offices, retail, hospitality and industrial units, where downtime, compliance and maintainability matter as much as installation quality. Images shown are illustrative examples.",
  ["Fitting out washrooms, kitchens or staff facilities", "Upgrading water systems in an occupied building", "Backflow prevention and water hygiene compliance", "Planned maintenance contracts for landlords", "Emergency repair planning for critical sites"],
  [("Design and compliance", "Sizing, backflow protection and hygiene controls to commercial standards."),
   ("Phased working", "Scheduling around trading hours and isolating sections to keep facilities open."),
   ("Maintainability", "Access panels, isolation valves and labelled pipework for future servicing."),
   ("Documentation", "Test certificates, schematics and maintenance schedules handed over at completion.")],
  [("Why does commercial work cost differently?", "Larger pipework, compliance testing, out-of-hours working and documentation all add scope beyond domestic equivalents."),
   ("What records should be kept?", "Water hygiene logs, backflow test results, maintenance visits and as-installed drawings, retained for audits and insurers.")], kind="project")

P("projects/pipe-repair-projects", "Pipe Repair Projects", "Projects", "install_steel_pipes",
  "Pipe repair projects show how targeted repairs and section replacements restore reliability without rebuilding whole systems. Images shown are illustrative examples of typical work, not records of specific jobs.",
  ["Tracing and repairing a hidden leak", "Replacing a corroded section of supply pipe", "Renewing failed joints and flexible connectors", "Repairing freeze damage after a cold snap", "Upgrading undersized runs that starve fixtures"],
  [("Diagnosis first", "Leak detection and condition checks that target the repair precisely."),
   ("Material matching", "Joining new pipe to existing systems with approved transition fittings."),
   ("Testing", "Pressure testing repaired sections before closing floors or walls."),
   ("Prevention", "Insulation, pressure control and valve renewal that stop repeats.")],
  [("When is a repair project really a replacement?", "When defects repeat along a run or the material is life-expired. Honest scoping compares both options with costs and disruption."),
   ("How is hidden pipe condition judged?", "Exposure at sample points, pressure testing, water quality signs and leak history together build the picture.")], kind="project")

P("projects/water-heater-installations", "Water Heater Installation Projects", "Projects", "laundry_heater",
  "Water heater installation projects cover tank and tankless installs, system changes and capacity upgrades. Correct sizing and safety components decide whether the result is comfortable and compliant. Images shown are illustrative examples.",
  ["Replacing a failed or ageing water heater", "Switching between tank and tankless systems", "Increasing capacity for added bathrooms", "Relocating a heater during renovation", "Upgrading controls and safety components"],
  [("Sizing assessment", "Demand, peak use and energy supply checked before selecting a model."),
   ("Safety installation", "Relief discharge, expansion control, venting and clearances to standard."),
   ("Commissioning", "Temperature settings, leak checks and owner walkthrough of controls."),
   ("Maintenance plan", "Flushing, anode or descaling schedule agreed at handover.")],
  [("What makes an installation fail inspection?", "Incorrect relief discharge routing, missing expansion control, inadequate venting and clearances are the usual findings."),
   ("Should the old heater be removed by the installer?", "Usually yes, including draining and responsible disposal, and it should be itemised in the quote.")], kind="project")

P("projects/drainage-projects", "Drainage Projects", "Projects", "pipe_network_valves",
  "Drainage projects include new drain runs, sewer repairs, lining and stormwater improvements. Camera evidence before and after work proves the result. Images shown are illustrative examples.",
  ["New drains for an extension or outbuilding", "Sewer lining to seal cracks without full excavation", "Replacing a collapsed drain section", "Separating rainwater from foul drainage", "Adding inspection chambers for maintainability"],
  [("Survey and design", "Camera inspection, route tracing and fall calculations before digging."),
   ("Excavation and bedding", "Correct trench support, bedding and backfill that protect new pipe."),
   ("Testing", "Air or water testing and camera verification of finished runs."),
   ("Reinstatement", "Making good drives, paths and gardens to the agreed standard.")],
  [("Is trenchless always better?", "Lining and bursting reduce disruption where the existing line is suitable. Collapsed or back-falling lines still need excavation."),
   ("Who approves new drain connections?", "Local building control and the water company may both be involved, depending on the connection. Confirm before work.")], kind="project")

P("projects/bathroom-plumbing", "Bathroom Plumbing Projects", "Projects", "bath_glass_shower",
  "Bathroom plumbing projects bring together supply, waste, waterproofing and fixtures in the most water-intensive room in the home. Planning pipe routes before tiling prevents expensive changes. Images shown are illustrative examples.",
  ["Full bathroom renovation", "Converting a bath to a walk-in shower", "Adding an en-suite to a bedroom", "Relocating toilet, basin or bath positions", "Upgrading valves, traps and isolation points"],
  [("First-fix pipework", "Supply and waste routes set out, tested and photographed before walls close."),
   ("Waterproofing", "Tanking wet areas and sealing tray and bath edges correctly."),
   ("Fixture fitting", "Level, sealed and tested installation of every item."),
   ("Finishing checks", "Flow, temperature, drainage and leak checks at every connection.")],
  [("What order should bathroom work follow?", "Strip-out, first-fix plumbing and electrics, waterproofing, tiling, then second-fix fixtures and sealing."),
   ("Can positions move freely?", "Soil pipe location limits toilet moves, and waste falls limit shower and bath positions. Design around the drainage, not against it.")], kind="project")

P("projects/kitchen-plumbing", "Kitchen Plumbing Projects", "Projects", "kitchen_sink_marble_black",
  "Kitchen plumbing projects coordinate sink, faucet, appliances and waste in a tight cabinet run. Accessible isolation valves and sound hoses prevent the leaks that ruin units. Images shown are illustrative examples.",
  ["Kitchen renovation with a new layout", "Adding a dishwasher, filter tap or boiling-water tap", "Moving the sink to an island or new wall", "Replacing leaking traps and appliance hoses", "Upgrading waste capacity for a disposal unit"],
  [("Layout and services", "Supply, waste and appliance positions agreed with the cabinet plan."),
   ("Appliance connections", "Dedicated valves and correct waste spigots for each machine."),
   ("Trap arrangement", "Compact, accessible traps that drain freely and resist odours."),
   ("Testing under load", "Running sink and appliances together to prove drainage and seals.")],
  [("Can the sink move to an island?", "Yes, with planned supply and waste routes under the floor and correct venting. It is a design decision, not a late change."),
   ("What protects cabinets from leaks?", "Sound hoses, accessible valves, drip trays and, where suitable, leak sensors with automatic shut-off.")], kind="project")

# ---------- Guides: category hubs and standalone guides ----------
P("guides/plumbing-maintenance-guides", "Plumbing Maintenance Guides", "Guides & Resources", "wrench_closeup",
  "Plumbing maintenance guides collect the routine checks that prevent leaks, blockages and water damage: valves, hoses, drains, heaters and visible pipework. Small scheduled habits beat emergency repairs.",
  ["Setting up a seasonal home maintenance routine", "Preparing pipework for winter", "Catching small leaks before they damage finishes", "Keeping drains flowing without harsh chemicals", "Knowing which checks need a professional"],
  [("Monthly visual checks", "Under-sink cupboards, heater base, toilet connections and visible joints."),
   ("Seasonal tasks", "Insulation before winter, outdoor tap isolation, gutter and gully clearing."),
   ("Annual servicing", "Water heater maintenance, valve exercising and pressure checks."),
   ("Records", "A simple log of checks, repairs and component ages that informs future decisions.")],
  [("What is the single most valuable check?", "Knowing the main stop valve works, followed by looking under sinks and around the water heater for moisture."),
   ("How much maintenance can homeowners do?", "Visual checks, drain care and valve exercising are homeowner tasks. Gas, electrical and concealed-pipe work are not.")], kind="guide")

P("guides/water-heater-guides", "Water Heater Guides", "Guides & Resources", "water_heater_bath",
  "Water heater guides explain tank and tankless systems, sizing, maintenance, common faults and replacement timing in plain language, so decisions are based on demand and total cost rather than sales claims.",
  ["Choosing between tank and tankless systems", "Understanding sizing and recovery rates", "Diagnosing noises, leaks and temperature problems", "Planning maintenance that extends heater life", "Deciding when repair stops making sense"],
  [("System types", "How stored and on-demand heating differ in behaviour and cost."),
   ("Sizing", "Capacity, flow rate and temperature rise explained with household examples."),
   ("Fault finding", "No hot water, rumbling, leaking and discoloured water: causes in order."),
   ("Replacement planning", "Age, corrosion and repair history as replacement signals.")],
  [("Where should I start?", "With demand: bathrooms, occupants and peak-time use. Every sizing and system choice follows from that."),
   ("Are efficiency labels comparable across types?", "Only with care. Standby loss, usage pattern and energy price decide real running cost.")], kind="guide")

P("guides/pipe-repair-guides", "Pipe Repair Guides", "Guides & Resources", "pipe_repair_wrench",
  "Pipe repair guides cover leak signs, burst pipe first steps, freeze protection and the repair-versus-replacement decision. They help homeowners act safely and brief a professional accurately.",
  ["Recognising the signs of hidden pipe damage", "Knowing what to do in the first minutes of a burst", "Protecting pipes from freezing", "Comparing repair and replacement honestly", "Understanding pipe materials and their lifespans"],
  [("Warning signs", "Damp, pressure loss, noise and meter movement explained."),
   ("Emergency steps", "Isolation, electrical safety and damage limitation in order."),
   ("Materials", "Copper, plastic and older materials: strengths, weaknesses and joining methods."),
   ("Decision frameworks", "Age, condition, access and repeat-failure history weighed together.")],
  [("What pipe material is in my home?", "Visible sections under sinks and in utility areas usually reveal it. Age of the property gives further clues, but inspection beats guessing."),
   ("When is DIY pipe repair reasonable?", "Accessible, isolatable, low-risk joints for confident homeowners. Concealed, pressurised or gas-adjacent work belongs with professionals.")], kind="guide")

P("guides/drainage-guides", "Drainage Guides", "Guides & Resources", "sink_drain_chrome",
  "Drainage guides explain how drains clog, how sewer lines fail, and how camera inspection, jetting, lining and replacement each solve different problems. Prevention habits are covered alongside repair options.",
  ["Understanding why drains clog repeatedly", "Recognising sewer line warning signs", "Choosing between cleaning, lining and replacement", "Managing rainwater and storm drainage", "Preparing for a drain camera survey"],
  [("Clog causes", "Grease, hair, scale, roots and structural defects distinguished."),
   ("Inspection", "What CCTV surveys show and how reports grade defects."),
   ("Repair options", "Spot repair, lining, bursting and open-cut replacement compared."),
   ("Prevention", "Grease management, drain covers and sensible flushing habits.")],
  [("What should never go down a drain?", "Cooking fat, wipes of any kind, paint, solvents and building debris. Fat solidifies in pipes and is a leading blockage cause."),
   ("How do I know if it is the sewer, not one drain?", "Several fixtures misbehaving together, especially the lowest ones, points beyond a single branch drain.")], kind="guide")

P("guides/emergency-plumbing-guides", "Emergency Plumbing Guides", "Guides & Resources", "plumber_ready",
  "Emergency plumbing guides set out calm, ordered first steps for burst pipes, major leaks, overflows and sewage back-ups. This site provides information only and does not claim emergency service availability.",
  ["A burst pipe or failed hose flooding a room", "An overflowing toilet that will not stop filling", "Sewage backing up into fixtures", "A leak near electrical fittings", "No water supply with no explanation"],
  [("Stop the water", "Main stop valve and fixture isolation valves, located before you need them."),
   ("Protect people and electrics", "Keeping clear of water near power, switching off from a dry place."),
   ("Limit damage", "Moving belongings, containing water and documenting for insurance."),
   ("Brief the professional", "What happened, where, whether water is isolated, and photos if safe.")],
  [("What should I prepare before an emergency?", "Locate and test the stop valve, label isolation valves, and keep a torch and towels where you can reach them."),
   ("When is it safe to wait until morning?", "When water is isolated, no sewage is involved and nothing electrical is threatened. Otherwise, treat it as urgent.")], kind="guide")

P("guides/water-damage-prevention", "Water Damage Prevention", "Guides & Resources", "bath_plant",
  "Water damage prevention focuses on stopping plumbing leaks before they soak structures: sound hoses, working valves, insulation, leak detection and prompt repair. Plumbing repair and specialist water damage restoration are different services; this guide covers prevention and the plumbing side.",
  ["Preventing pipe leaks through maintenance", "Identifying hidden water leaks early", "Understanding how water damages building materials", "Using a plumbing maintenance checklist", "Knowing when restoration specialists are needed"],
  [("Preventing pipe leaks", "Renewing aged hoses and connectors, controlling pressure and insulating cold runs."),
   ("Identifying hidden leaks", "Meter checks, moisture signs and detection methods explained."),
   ("Understanding water damage", "How prolonged moisture affects timber, plaster, flooring and indoor air."),
   ("Maintenance checklist", "Scheduled checks for valves, heaters, traps and visible pipework.")],
  [("What is the difference between plumbing repair and restoration?", "Plumbers stop the source and repair the system. Restoration specialists dry, clean and rebuild affected materials. Serious incidents often need both, in that order."),
   ("Do leak detectors help?", "Sensors and automatic shut-off valves can limit damage, especially in rarely visited areas, but they complement rather than replace maintenance.")], kind="guide")

P("guides/plumbing-maintenance-checklist", "Plumbing Maintenance Checklist", "Guides & Resources", "plumber_wrench",
  "A plumbing maintenance checklist turns good intentions into scheduled checks: stop valve, hoses, traps, heater, drains and visible pipework, each at a sensible interval.",
  ["Building a simple home maintenance routine", "Preparing for winter freeze risk", "Catching leaks while they are still small", "Keeping records that help future repairs", "Knowing which items need a professional"],
  [("Every month", "Look under sinks, around toilets and at the heater base for moisture; check for slow drips."),
   ("Every season", "Exercise stop and isolation valves; clear gullies; check insulation on exposed pipes."),
   ("Every year", "Service the water heater; inspect hoses and connectors; test pressure if fittings fail early."),
   ("After any incident", "Record what happened, what was replaced and where isolation points are.")],
  [("How long does the checklist take?", "The visual checks take minutes. The value is in regularity, not duration."),
   ("What should I write down?", "Dates, findings, component ages and valve locations. Future you, or a future plumber, will thank you.")], kind="guide")

# ---------- Cost guides (4): factors only, no fabricated prices ----------
P("guides/cost/pipe-repair-cost", "How Much Does Pipe Repair Cost?", "Plumbing Cost Guides", "spanner_pipes",
  "Pipe repair cost depends on access, material, damage extent and urgency, which is why honest guidance explains the factors instead of quoting a universal figure. This guide shows what drives the price and how to compare quotes fairly. No prices are stated here because real costs vary by region, property and job scope.",
  ["Comparing quotes for a leaking or damaged pipe", "Understanding why access changes the price so much", "Deciding between repair and section replacement", "Budgeting for making-good after the repair", "Avoiding vague quotes that grow later"],
  [("Type of plumbing issue", "A weeping joint, a pinholed section and a burst main are different jobs with different labour and parts."),
   ("Accessibility", "Exposed pipework is quick; pipes under floors or behind tiles need opening and reinstatement."),
   ("Material requirements", "Pipe material, diameter and fittings, including transition pieces to existing systems."),
   ("Labour and complexity", "Diagnosis time, isolation and draining, testing, and the number of joints involved."),
   ("Location and timing", "Regional labour rates, travel, and out-of-hours emergency attendance all affect totals.")],
  [("Why do quotes for the same leak differ?", "Scope assumptions differ: access, making-good, testing and guarantees included or excluded. Ask each quoter to itemise those points."),
   ("Is the cheapest quote the best value?", "Not if it excludes making-good or uses a temporary fix. Compare total scope, materials and what happens if the leak returns.")], kind="guide")

P("guides/cost/water-heater-installation-cost", "What Does Water Heater Installation Cost?", "Plumbing Cost Guides", "laundry_heater",
  "Water heater installation cost is driven by system type, capacity, energy supply changes and code-related safety work. This guide breaks down the factors so quotes can be compared like for like. No prices are stated because they vary by region, model and property.",
  ["Comparing tank and tankless installation quotes", "Understanding energy supply upgrade costs", "Budgeting for safety components and disposal", "Weighing installation cost against running cost", "Planning replacement before emergency failure"],
  [("System type and capacity", "Tank size or tankless flow rate, brand tier and efficiency features."),
   ("Energy supply", "Gas line sizing, electrical capacity, venting and condensate arrangements."),
   ("Installation complexity", "Relocation, pipework changes, access and structural support."),
   ("Safety and compliance", "Relief discharge, expansion control, isolation and inspection requirements."),
   ("Removal and disposal", "Draining and removing the old unit, plus making-good around the new one.")],
  [("Why is tankless installation often quoted higher?", "The unit itself, possible gas or electrical upgrades and venting changes add scope beyond a like-for-like tank swap."),
   ("How do I compare quotes fairly?", "Same capacity, same safety components, same disposal and making-good scope, itemised in writing.")], kind="guide")

P("guides/cost/drain-cleaning-cost", "How Much Does Drain Cleaning Cost?", "Plumbing Cost Guides", "sink_drain_chrome",
  "Drain cleaning cost depends on blockage location, severity, method and whether inspection is included. This guide explains the factors and when camera inspection is worth adding. No prices are stated because they vary by region and job.",
  ["Comparing drain cleaning quotes", "Deciding whether to add a camera inspection", "Understanding jetting versus snaking costs", "Budgeting for repeat blockage investigation", "Avoiding per-visit charges that solve nothing"],
  [("Blockage location", "A trap blockage under a sink is a different job from a sewer line obstruction."),
   ("Method required", "Manual clearing, augering and high-pressure jetting involve different equipment and time."),
   ("Access", "Inspection chambers, cleanouts and fixture removal affect labour."),
   ("Inspection and reporting", "Camera surveys add cost but prevent repeat visits when blockages recur."),
   ("Urgency and timing", "Out-of-hours attendance for sewage back-ups costs more than booked work.")],
  [("Should I pay for a camera inspection?", "For repeat blockages, yes: it finds the structural cause. For a first simple clog, clearing alone is usually proportionate."),
   ("Why did the blockage return so fast?", "Usually a structural cause such as roots, a displaced joint or poor fall. Cleaning without diagnosis repeats the bill.")], kind="guide")

P("guides/cost/sewer-line-repair-cost", "What Affects Sewer Line Repair Costs?", "Plumbing Cost Guides", "pipes_urban_wall",
  "Sewer line repair costs are shaped by depth, length, method and reinstatement, and they vary too widely for a single honest figure. This guide explains each factor and how camera evidence keeps quotes grounded. No prices are stated here.",
  ["Comparing excavation, lining and bursting quotes", "Understanding depth and access cost drivers", "Budgeting for surface reinstatement", "Checking who owns the sewer section", "Planning work around driveways, trees and buildings"],
  [("Length and depth", "Longer, deeper lines need more excavation, support and material."),
   ("Repair method", "Spot repair, lining, pipe bursting and open-cut replacement have different cost profiles."),
   ("Access and obstacles", "Driveways, patios, trees, other services and tight boundaries slow work."),
   ("Reinstatement", "Making good surfaces to the agreed standard is a real part of the total."),
   ("Permits and responsibility", "Approvals, inspections and whether the section is owner or water-company responsibility.")],
  [("Is lining always cheaper than excavation?", "Often, where the pipe is suitable, because digging and reinstatement shrink. Collapsed or back-falling lines may still need excavation."),
   ("What evidence should support a quote?", "A camera survey with defect locations and depths, so the method and length are justified, not guessed.")], kind="guide")

# ---------- Articles (6) ----------
P("guides/articles/signs-of-a-hidden-water-leak", "10 Common Signs of a Hidden Water Leak", "Latest Articles", "faucet_droplets",
  "Hidden water leaks announce themselves indirectly: meter movement, damp, smells, sounds and bills. This article works through ten signs, what each one suggests, and the order to investigate them in.",
  ["A water meter moving when every outlet is closed", "Damp patches, bubbling paint or warped flooring", "Musty smells from cupboards, walls or floors", "The sound of running water when nothing is on", "Unexplained increases in water use or bills", "Warm spots on floors above hot water pipes", "Mould growth in rooms that were previously dry", "Low pressure that developed gradually", "Cracks or settlement near underground pipe routes", "A boiler losing pressure and needing frequent topping up"],
  [("Start with the meter", "The closed-outlet meter test confirms whether water is escaping at all."),
   ("Narrow by isolation", "Closing section valves shows which part of the system holds the leak."),
   ("Use detection tools", "Acoustic listening and thermal imaging pinpoint hidden leaks before opening surfaces."),
   ("Repair and dry", "Fix the source first, then dry affected materials properly to prevent mould.")],
  [("How small a leak matters?", "Any continuous leak wastes water and keeps materials damp. Small leaks are exactly the ones worth catching early."),
   ("Can a leak hide under a concrete floor?", "Yes. Meter movement, warm spots and acoustic detection are the usual ways those leaks are found.")], kind="article")

P("guides/articles/tankless-vs-traditional-water-heaters", "Tankless vs Traditional Water Heaters", "Latest Articles", "bath_washer",
  "Tankless and traditional tank water heaters differ in how they store energy, handle peak demand and cost to install and run. This article compares behaviour, sizing, maintenance and total cost without sales claims.",
  ["Hot water running out during peak use", "Limited space for a storage tank", "Comparing installation and running costs", "Planning a system change during renovation", "Understanding flow rate versus stored volume"],
  [("Peak demand behaviour", "Tanks deliver stored volume fast; tankless units deliver a rated flow continuously."),
   ("Energy use", "Standby loss versus on-demand firing, judged against real usage patterns."),
   ("Maintenance", "Flushing and anodes for tanks; descaling and filtration for tankless units."),
   ("Total cost", "Unit, installation, energy supply changes and lifespan considered together.")],
  [("Which type suits a large family?", "Either, if sized for simultaneous demand. Undersizing is the common failure, not the technology."),
   ("Does tankless mean instant hot water at the tap?", "No. Water still travels from the unit to the tap. Recirculation, not heater type, removes that wait.")], kind="article")

P("guides/articles/what-causes-low-water-pressure", "What Causes Low Water Pressure?", "Latest Articles", "manifold_gauges",
  "Low water pressure can come from the public supply, the incoming pipe, internal restrictions or a single fixture. This article separates those causes with simple checks anyone can do before calling a professional.",
  ["Weak flow at every fixture in the home", "One tap or shower performing worse than the rest", "Pressure dropping when a second outlet opens", "A gradual decline over months", "A sudden drop after plumbing work or a freeze"],
  [("Check scope first", "One fixture, one room or the whole property points to different causes."),
   ("Inspect aerators and filters", "Scaled aerators and blocked inlet filters mimic supply problems."),
   ("Confirm valves are open", "Stop and isolation valves left partly closed after work are a classic cause."),
   ("Measure pressure", "A gauge reading under no-flow and flowing conditions separates supply from restriction.")],
  [("Can low pressure damage anything?", "Mostly it inconveniences, but some appliances and heaters need minimum flow or pressure to operate correctly."),
   ("When is it the water supplier problem?", "When neighbours share the symptom or pressure at the boundary is low with internal valves fully open.")], kind="article")

P("guides/articles/how-to-recognize-a-burst-pipe", "How to Recognize a Burst Pipe", "Latest Articles", "spanner_pipes",
  "A burst pipe is not always a dramatic spray: some splits leak into wall cavities or under floors for hours before showing. This article covers the signs, the first steps and the checks that follow repair.",
  ["Water appearing where no fixture explains it", "A sudden pressure drop with running-water sounds", "Wet patches spreading across ceilings or walls", "A meter spinning with outlets closed", "No water at fixtures despite an open main supply"],
  [("Recognise the pattern", "Sudden change plus water sounds plus pressure loss is the classic trio."),
   ("Isolate fast", "Main stop valve first, then drain the system from a low tap."),
   ("Protect electrics", "Switch off affected circuits from a dry location; never stand in water to do it."),
   ("Repair and inspect", "Replace the failed section and check neighbouring pipe for freeze or corrosion damage.")],
  [("Can a pipe burst without freezing?", "Yes. Corrosion, excessive pressure, water hammer and physical damage also split pipes."),
   ("What if I cannot find the stop valve?", "Check near the supply entry point, under the kitchen sink and in utility areas. If water is uncontrolled, the supplier can advise on the external shut-off.")], kind="article")

P("guides/articles/why-are-your-drains-clogging", "Why Are Your Drains Clogging?", "Latest Articles", "under_sink",
  "Drains clog for identifiable reasons: grease, hair, scale, roots and structural defects each leave different evidence. This article matches symptoms to causes and explains when cleaning is enough and when inspection is needed.",
  ["Slow drainage that keeps returning after clearing", "Gurgling and smells from plug holes", "Several fixtures backing up together", "Blockages that worsen in cold weather", "Water rising in the lowest fixture first"],
  [("Grease and soap build-up", "Kitchen drains narrow gradually as fat cools and coats pipe walls."),
   ("Hair and debris", "Bathroom wastes trap hair at grates, traps and rough joints."),
   ("Roots and structural defects", "Displaced joints and cracks catch material at the same point repeatedly."),
   ("Poor falls and venting", "Sagging runs and siphoning traps cause slow drainage and odours.")],
  [("Do drain covers really help?", "Yes. Catching hair and food scraps at the grate is the cheapest blockage prevention available."),
   ("When should I get a camera inspection?", "When blockages repeat in the same drain, or several fixtures are affected together.")], kind="article")

P("guides/articles/what-homeowners-should-know-about-sewer-lines", "What Homeowners Should Know About Sewer Lines", "Latest Articles", "pipes_urban_wall",
  "The sewer line is the least visible and most consequential pipe in a property. This article explains ownership, warning signs, inspection, and the repair options from spot fixes to full replacement.",
  ["Multiple fixtures draining slowly or backing up", "Sewage odours indoors or in the garden", "Lush grass or settlement over the sewer route", "Buying a property with unknown drain condition", "Planning building work near existing drains"],
  [("Ownership and responsibility", "Where owner responsibility ends and the water company begins varies; confirm before work."),
   ("Warning signs", "Back-ups, odours, gurgling and ground changes explained."),
   ("Camera inspection", "Recorded evidence of cracks, roots, displacement and collapse."),
   ("Repair options", "Spot repair, lining, bursting and replacement compared honestly.")],
  [("How long do sewer lines last?", "Material, soil, roots and installation quality decide. Camera condition matters more than age alone."),
   ("Can tree roots really break a sewer?", "Roots enter through joints and cracks seeking moisture, then expand and obstruct flow. Sealing joints after removal prevents return.")], kind="article")
