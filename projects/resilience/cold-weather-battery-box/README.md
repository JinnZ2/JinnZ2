# Cold-weather battery box

Built by hand. Written down 2026-12-25 by an AI, from the builder's own words. Where it says "I" outside quote marks, that's the AI.

**Read this first.** This is one homemade box, the way it stood on that date. It isn't a recipe yet.

```
TESTED ON THIS BOX
  works at -20 with the pad running
  pad ran 4+ days with no sun, 5 to 44 °F out
  CO2 alarm set off on purpose

NOT TESTED, OR NOT TOLD
  anything colder than -20
  4 days at -20
  a battery really failing in it
  hydrogen setting off the gas sensor
  what stops a charge when the batteries
  are too cold, other than by hand
```

**Don't build from older copies.** This replaces a short entry from winter 2025 that said zero power. That was before the heating pad and today's cutoffs.

![Drawing of the battery box in winter](battery-box.png)

```
OBSERVED  the builder made it, saw it or
          tested it, and said so
CLAIMED   the maker or seller says so. Not
          tested on this box
DERIVED   worked out from a source [n]
          or from arithmetic
PROPOSED  a guess about how it works, or an
          add-on that isn't in this box
VOID      blank, not told yet
```

## Why bother

```
charge it cold
  └► lithium piles up as metal spikes
     (dendrites), and that doesn't heal

so  1  keep it warm
or  2  don't charge it

this box does 1, and backs it up with 2
```

- "Dentrites are rough on lithium." OBSERVED, the builder's words
- For the LiFePO4 kind: no charging under 32 °F, faster wear above 113 °F. DERIVED [1]
- Other lithium kinds have their own limits. Go by the label. This box's kind: VOID

## The layers, outside in

```
   the box itself  what it's made of: VOID
1  clay            raw, with crushed
                   terracotta. All year,
                   extra in summer
2  tin foil        fork holes in it,
                   so it isn't sealed
3  wax in wool     beeswax + paraffin,
                   the wool holds it up
4  cardboard       soaked in coconut oil
5  main batteries  a BMS on each one, bought
                   separately, not built in.
                   Heat sensors on top. Wax
                   never touches them

IN THERE TOO, exact spot VOID
   heating pad     cycles on and off,
                   own fuse, own battery
   pad's battery   has its own BMS
```

All OBSERVED except the blanks. A BMS is the protection board that shuts a battery off before it gets hurt. "Outside vendor though… not integrated with battery." I read that as the main batteries' ones. PROPOSED

## What each layer does

```
CARDBOARD + OIL   melts first, at 76 °F [3]
WOOL + WAX        takes the extra heat on clear
                  days, gives it back at night
FOIL              bounces heat back, lets damp
                  and gas out through the holes
CLAY              soaks up damp
PAD               the backup when there's no sun
```

- "The heat that comes is from the charging itself, the batteries during the day." OBSERVED
- "That's why the beeswax. I need it melt lower." OBSERVED
- "Wool is with wax… helps hold shape and keeps from puddling." OBSERVED
- "Inside the box outside the foil. Foil has fork holes ( what I had) so it's not sealed foil." OBSERVED, about the clay
- The wax mostly melts on sunny, clear days, and most days there aren't like that. OBSERVED
- Giving the heat back at night, the oil going first, and what the holes do are DERIVED. Whether the oil goes soft on a gray day: VOID

## What cuts off when

```
WHEN          CAUGHT BY      WHAT GOES OFF

too hot       heat sensors   pad AND panels,
              at 105 °F, on  same moment
              the batteries
gas           CO2 sensor     power and solar,
                             loud alarm
pad shorts    pad's fuse     pad
overcharged   its own BMS    that battery
too cold      a person,      solar unplugged,
              by hand        pad keeps going.
                             No charge until
                             it's plugged in
radiation     sensor there   VOID
```

- The parts are all OBSERVED. A BMS stopping an overcharge is what makers say it does. CLAIMED [33]
- The sensors are "first priority before heating pad". OBSERVED
- 105 is 8 degrees under the 113 where lithium wears faster. DERIVED [1]
- **Cold is the one job still done by hand.** Some BMS units stop a cold charge by themselves, but not always at 32 °F. Whether these do, and at what number: VOID. The BMS's own label, manual or app would say, not the battery's.
- Not told: whether "power" means the pad, what the batteries run, or both, and whether the pad's battery has its BMS built in. VOID

## The pad has its own battery

```
        ┌──────── warm box ────────┐
sun ─┬──┼─► PAD'S BATTERY ─► PAD   │
     │  │   own BMS           │    │
     │  │                   heat   │
     │  │                     ▼    │
     └──┼────────► MAIN BATTERIES ─┼─► load
        │          own BMS each    │
        └──────────────────────────┘
```

So the pad can run all night, and can't run down the main batteries. The weak spot is a long stretch without sun:

```
pad's battery runs down
  └► box goes cold
       └► sun comes back
            └► cold batteries start charging
```

That's where a cold cutoff, or somebody pulling the solar, does its work. DERIVED

## What's been tested

```
TEST          OUTSIDE          RESULT

deep cold     -20              works, with
                               the pad

no sun        5 (one night)    pad ran 4+ days,
              up to 44         still going when
                               unplugged

CO2 alarm     not a cold       set off on
              test             purpose
```

- **It has not been 4 days at -20.** Those are two separate tests. On paper, a steady -20 with no sun is about a day, maybe less. DERIVED, in the working.
- "Works to -20 with heating pad before I unplug the solar. Haven't tested below that." OBSERVED
- **The 4 days** is a floor. The pad was unplugged by hand as a caution, not because its battery was empty.
- **The CO2 alarm** was set off on purpose with CO2. OBSERVED. Whether the cutoffs opened that time too: VOID
- **Hydrogen:** the sensor's maker says it picks that up. CLAIMED, not tested, so don't count on it.
- **The pad's 38 °F** is its setting, and the builder calls it "questionable". Not checked.
- Not told: whether -20 was the air or inside the box, and for how many hours. VOID
- I read all of these as °F, because the 2025 goal was written that way.

## One thing left to settle

```
105       it shuts off, so it stays under this
109-127   where lab waxes mostly melt [2]
```

But most of the wax melts on clear days. The likeliest answer is that **this mix melts lower than plain wax**, which is what the beeswax is in there to do. A lab study found the two waxes together can melt lower than either one alone. DERIVED [18]

How low this mix goes is VOID until a scrap of it is warmed in a pan of water with a thermometer.

## Summer

![Drawing of the summer setup](battery-box-summer.png)

"If it's pure sun I need it cooler in there so the clay has a job to keep out moisture and keep it cool." OBSERVED

- Extra clay goes on for summer. OBSERVED
- How much, and whether anything comes out: VOID
- **Damp is the clay's strong job.** Raw clay takes water out of the air. DERIVED [20]
- **Cooling is its weak one.** Dry clay moves about 1 watt-hour of heat a pound that way, against 26 for melting wax. DERIVED [20] [2]
- So for full sun, count on shade and moving air more than on the clay. PROPOSED

## Before you copy it

This part is from sources, not from the builder. Numbers in brackets are DERIVED or CLAIMED, the rest is PROPOSED.

```
GOES WRONG            WHAT HELPS

box runs too hot      shut off at 105, sensor
                      on the battery, not
                      out in the wax
pad sticks on         a second, separate cutoff
oily cardboard warms  a thermometer in it
something lights it   no wiring in the wax
battery vents gas     a way out for the gas
charged while cold    a cold cutoff
```

**The pad sticking on.** Switch contacts can weld shut [4], and then the sensor calls for off and nothing opens. Put a one-time thermal fuse in the pad's own wire, touching the pad. Whether this box has one: VOID

**Oily cardboard.** Coconut oil's own tendency to heat itself is listed as "very slight", against "high" for linseed. But the same line says "only dangerous if fabrics, etc., are impregnated" [5], and soaked cardboard kept warm in a closed box is close to that case. So keep a thermometer in that layer, look for browning or a burnt smell, and never swap in linseed or another drying oil.

**It's fuel, in two layers.** Wax in wool and oil in cardboard are both candles with a very big wick. Paraffin's flash point is about 390 °F [6], and a working pad shouldn't get near that. A spark or a failing battery can. Keep relays, fuses and splices outside the wax, wool and cardboard.

**Melting the wax.** Use a can or pot set inside a pot of water, never straight on a flame, and stay with it. The water stops near 212 °F, far under the flash point. If it lights: lid on, heat off, no water [7].

**Foil near wires.** Tin foil carries electricity. Keep it off the battery posts, bare wire and splices, and tape or cover those first.

**Hot weather.** Don't leave this winter box on all summer. The wool, foil and wax that hold heat in January hold it in July too, and lithium wears faster above 113 °F [1]. DERIVED

**The pad itself.** House heating pads aren't meant to be covered or left alone [8], and this box does both. Get one made for batteries, with its own temperature switch. One sold for LiFePO4 comes on at 35 °F, goes off at 45 °F, and runs about 15 watts a side. CLAIMED [9]

**Gas.** A failing battery can vent gas that burns and poisons. The LiFePO4 kind vents less of it, but with more hydrogen and more hydrogen fluoride, and it can collect without lighting [10]. A tight warm box is a place to collect. Give it a way to the outdoors. If it hisses, swells or smells odd [13], don't open it. Get out and call the fire department.

**Testing the gas alarm.** Two makers of gas alarms have you do it with a butane lighter that isn't lit: let a little gas out at the sensor for a few seconds and see if it alarms [28] [29]. PROPOSED for a box like this, so go by your own sensor's directions first.

```
DO     take the sensor away from the box,
       in moving air, nothing burning
       check that it alarms AND that the
       power and solar really open

DON'T  strike the lighter, or let gas
       into the box with the batteries
```

- **Use the gas your sensor is for.** A lighter won't show that a CO2 sensor works, and CO2 won't show that it smells hydrogen. DERIVED
- **CO2:** a little is plenty. It crowds out the air you breathe, and about 40,000 parts per million is dangerous right away. [32]
- **Hydrogen:** it can burn from 4 percent in air [35]. Use a test can already mixed far under that, never a tank of the pure gas. Two I found on 2026-12-25 cost about $167, at a tenth of the burning level [36], and $282, thinner still [37]. A shop that services gas alarms may do it for less.
- An alarm shows the chain works, not how little gas it can catch. [30]

**Where it sits.** The 2018 house code keeps battery storage out of living space unless that unit passed a fire test [11]. A homemade box hasn't. Best spot is one you don't sleep in, with a door between.

**Cold cutoff.** Sooner or later a box goes cold and nobody's watching. A BMS with a cold cutoff can stop the charge near 32 °F by itself [1]. Having the feature isn't enough, so look at the number it's set to:

```
TWO BMS MAKERS, FROM THE FACTORY (CLAIMED)

Overkill Pathfinder  stops charging at 32 °F,
                     on LiFePO4 [38]
JK Active            stops charging at -4 °F,
                     far too late [39]
```

**By hand or by BMS.** Unplugging by hand saves the cells, but it costs something:

```
BY HAND   no cold charge
          and no charge at all until
          somebody plugs it back in
            └► batteries can run down
               in deep cold

BY BMS    blocks only the charging, so it
at 32     still gives power
          starts charging again by itself
          once the batteries are warm
```

The Overkill sheet says it works that way, and starts again at 41 °F. CLAIMED [38] It can't warm anything, though. Something still has to get the batteries back up to temperature, like the pad. DERIVED

**If your BMS is a separate board.** It has to match the battery's kind and number of cells, and carry its amps. One maker warns it won't work normally if the cell count is wrong. CLAIMED [39] Many read cold through a small probe on a wire, so that probe has to touch the battery. PROPOSED

**Every charger counts.** The trip cuts the panels. A windmill or a generator hooked to the same battery needs the same cut. DC arcs are harder to break than AC [12], so use a switch rated for DC at your volts and amps.

**Which way it fails.** Pick a relay that has to be powered to stay closed. Then a dead sensor or an empty battery leaves the pad off.

## Blanks that still matter

Nobody has filled these in yet. Don't put a typical number in their place.

1. **Cold cutoff:** what temperature are the BMS units set to stop charging at?
2. **Labels:** what kind of lithium, how many volts, and how many amp-hours?
3. **Melt test:** what temperature does a scrap of the wax melt at?
4. **Wax mix:** how much beeswax to paraffin?
5. **Pad:** how many watts?

Smaller ones are marked VOID where they come up.

## The working

The numbers and reasons behind the short version. Skip it unless you want to check them.

### How the heat moves

```
CLEAR  charging warms the battery
DAY    BATTERY ─► OIL ─► WAX
                  soaks it up, melts

GRAY   less charging, less heat
DAY    BATTERY ─► OIL ─► wax stays solid
                  soft or not: VOID

NIGHT  WAX ─► OIL ─► BATTERY
       sets, gives it back

PAD    the backup, set for 38 °F
```

### The cold numbers

**Worked out (DERIVED), from lab samples and not from this mix**

```
 °F
127 │ paraffin melts [2]
125 │ yellow beeswax, main peak [2]
113 │ ── battery wears faster above [1]
 94 │ paraffin shifts, still solid [2]
 76 │ coconut oil melts [3]
 38 │ ── pad's setting, not checked
 32 │ ── no charging below [1]
```

```
HEAT HELD PER POUND, if it melts all the way

paraffin        about 26 watt-hours  [2]
yellow beeswax  about 22 watt-hours  [2]
coconut oil     about 13 watt-hours  [3]
```

- Beeswax melts over a wide spread, with peaks from 100 to 142 °F, and it varies by batch. [2]
- A melting layer only holds the line until it's all melted. Ten watts finishes off a pound of coconut oil in about 80 minutes, then the temperature climbs again.

```
HOW HARD THE PAD CAN HAVE WORKED

pad battery's watt-hours ÷ 96 hours
  = the most it can have averaged

every 100 watt-hours on the label
  = about 1 watt, at most
```

- That holds if nothing charged the pad's battery in those 4 days. Watt-hours are volts times amp-hours, off the label.
- A small number would mean the wool, foil and wax are doing most of the work, and the pad only tops it up.

```
WOULD IT GO 4 DAYS AT -20?

those 4 days   box 42, outside 25 to 30
               gap 12 to 17
steady -20     gap 62
               about 4 to 5 times the heat

4 days turns into about 18 to 26 hours
```

- "Cycles on and off" and "supposed to be at 38 degrees but it's questionable" are OBSERVED. 38 is the setting, not a measured number.
- The box at 42 and the outside average are my assumptions. Heat loss follows the gap between them.
- **It swings a lot, because the gap on those 4 days was small.** If the box really sat anywhere from 36 to 44, the answer runs from about 10 to 28 hours. So plan on about a day, maybe less, until it's been timed.
- It's still a floor, since the 4 days didn't empty the battery.

**How much room 38 leaves (DERIVED)**

```
 38 │ pad's setting
    │ 6 degrees of room
 32 │ no charging below
```

The pad cycles on and off. OBSERVED. A thermostat that reads a few degrees off can use all of that up. How far off this one is: VOID.

**Checking the 38 (PROPOSED)**

1. Put a thermometer in a cup of crushed ice and water, stirred. It should read 32 °F. If it's off, write down by how much.
2. Tape it beside the pad's own sensor.
3. Note the number when the pad clicks on, and again when it clicks off.
4. Do it once more with the thermometer against a main battery, since those are the ones that matter for charging.

**A test that risks no battery (PROPOSED)**

```
on a cold night, time the pad for a few hours

share of time on = minutes on ÷ all minutes

biggest gap it can hold
  = tonight's gap ÷ share of time on

made-up example
  box 40, outside 0      gap 40
  on 30 minutes of 60    share 1/2
  40 ÷ 1/2 = 80
  so it could hold 40 down to -40
```

- Count whole cycles, from one click on to a later click on.
- It needs steady weather, no sun on the box, no charging or heavy use, and no wax partway through melting or setting.
- It tells how cold the pad can keep up with, not how many days its battery lasts. For days, divide the battery's watt-hours by the pad's watts times the share of time on.

### How hot does it get

```
 °F
127 │ paraffin melts [2]
125 │ most yellow beeswax melts [2]
113 │ ── battery wears faster above [1]
109 │ most white beeswax melts [2]
105 │ ── THIS BOX'S SHUT-OFF
100 │ beeswax starts to melt [2]
```

Melted wax is a thermometer. In the lab samples, white beeswax mostly melts near 109 °F, yellow near 125, paraffin near 127. [2] This mix could be lower: VOID. If the battery is what's melting it, the battery is hotter than the wax. And the batteries trip at 105, so that points to a low-melting mix. DERIVED

Oil can pull wax down too. In a lab, waxes dissolved in olive oil melted lower than on their own [19], so any coconut oil that soaks out of the cardboard into the wax could do some of that. DERIVED. Whether they touch: VOID

**Can charging do that by itself? (DERIVED)**

```
per 100 watt-hours charged into the battery

heat made             4 to 8 watt-hours [16]
battery's own cells   about 2 pounds [17]

that warms the cells  20 to 45 °F at most,
                      if no heat leaks out

start at 42           ends at 65 to 85
start at 70           ends at 90 to 115
```

- "The wool and tin foil are what's working at this step I think." OBSERVED as the builder's read, and the numbers agree: one charge makes little heat, so it takes good insulation to hold it. The wool is full of wax, though, so it can't trap air the way dry wool does. That leaves more of the holding to the foil and the box itself. DERIVED
- So one full charge can soften the coconut oil. On paper it falls short of melting most of the wax, unless the battery starts the day warm and the box leaks almost nothing.
- To melt one pound of paraffin takes 26 watt-hours of heat. At 4 to 8 percent, that's 320 to 640 watt-hours of charging, before counting what it takes to warm the wax up first.
- At slow charging, one LiFePO4 cell's chemistry soaked up some heat instead of giving it off [17], so slow solar charging could make less than this.
- What the paper number leaves out: heat carried over from the day before behind the wool and foil, and any other kind of lithium. Clear days are the exception there, so several in a row stacking up is less likely.

**If the scrap test says the wax is hotter than 105 (PROPOSED)**

```
SUSPECT                 WHAT GIVES IT AWAY

pad staying on          pad is warm while the
past 38                 box is already warm
bad connection          one terminal or wire is
                        hotter than the battery
battery going bad       one battery is hotter
                        than the others, swollen,
                        or smells odd
sun on the box          cooler on a clear day
                        with the box shaded
sensor reads low        it reads lower than a
                        good thermometer on the
                        same spot
```

- Check the sensors against a second thermometer on the battery. **Stop charging above 113 °F.** [1] [14]
- **The 105 only protects what its sensor touches.** These are on top of the batteries, which is the right spot. The cells inside run a bit warmer than the case, so a trip under 113 leaves room for that. DERIVED
- If a battery hisses, swells or smells odd, leave the box shut, get out and call 911.
- Melted wax is a liquid, and the wool is what keeps it from puddling. OBSERVED. What's under it to catch a drip, and keep it off the wiring: VOID

### Wool, foil and clay

**Why wool in the wax**

- "Wool is with wax… helps hold shape and keeps from puddling." OBSERVED, the builder's words
- Labs do the same with other fibers and call it shape-stable. One study held paraffin in sisal, a plant fiber, and credits the pull of small spaces for it staying put when it melts. [27] DERIVED
- The cardboard holds the coconut oil the same way. DERIVED
- There's a limit. The sisal could only hold so much, and wax past that isn't held. [27] How much wax to how much wool in here: VOID

**Why holes in the foil (DERIVED)**

```
heat shine  ─► foil ─► most bounces back
damp        ─► holes ─► out to the clay
battery gas ─► holes ─► out of the
                        inner layers
```

- Building guides ask for the same thing: foil in a wall has to have holes so damp can get through. [26]
- Foil only bounces heat if there's an air gap on its shiny side. Pressed between two layers it just passes the heat along. [26] Whether this one has a gap: VOID
- Which side of the foil the gas sensor is on: VOID. It matters, since the foil slows gas down.

**Why crushed terracotta in raw clay (DERIVED)**

```
RAW CLAY     takes damp in, lets it go,
             shrinks as it dries

TERRACOTTA   already fired, so it doesn't
CRUMBS       shrink, and it stops small
             cracks from running [24]
```

Potters call the crumbs grog. It isn't a sure cure for cracks. [24]

**Keeping damp out (DERIVED)**

- This is the job the sources back best. Raw clay plaster takes damp out of the air [20], and dry clay is sold in packets for that [21].
- It fills up. As it warms it can give damp back into the box, and above 120 °F it may stop taking any in. CLAIMED [21] So it needs a way for damp to leave to the outside.
- In winter the box is warm by day and cooler at night. Damp air inside can turn to water on whatever is coldest, and the clay gives it somewhere else to go.
- **Freezing:** wet earth can crack when it freezes, but mostly dry earth is in far less danger. One computer model of cement-type earth blocks put it at a tenth or less. [25] So keep rain and snowmelt off it. Raw clay with crumbs in it wasn't tested there.

**Keeping it cool (DERIVED)**

```
heat carried off by drying       per pound

water itself      309 watt-hours of water [22]
clay plaster      about 1        of plaster [20]
melting paraffin  26             of wax [2]
```

- Drying takes a lot of heat per pound of water. But a pound of plaster only trades about 2 grams of water, under half a teaspoon, between damp and dry air in 12 hours, so by itself it cools very little.
- Pure bentonite clay holds more, so it could do more. The kind of raw clay in here: VOID
- Clay pots that really cool are kept wet. In one field test they ran about 12 °F cooler in dry air and 3 °F cooler in damp air. But inside they stayed above 95 percent humidity [23], which is the opposite of keeping a battery dry.
- So dry clay for damp, and something else for most of the cooling. Shade on the box, with air moving behind it, is the cheap one. PROPOSED

### If yours is a Dakota Lithium

The brand hasn't been told. VOID. For Dakota Lithium's own batteries, its maker says:

- Keep it above 32 °F to charge. CLAIMED [14]
- One model, the 12V 23Ah, runs from -20 to 120 °F. CLAIMED [15] That's the battery's own temperature, not the air outside the box.

### How it got here

```
NOV 2025  beeswax, paraffin, wool, tin foil,
          cardboard, around 3 batteries
          "Should withstand up too -20.
          We will see."

JAN 2026  "cardboard boxes with aluminum
          foil", warmed by the batteries
          charging. No pad told.
          Unplugged by hand before a cold
          front, so they wouldn't be
          charged cold.
          At -34 the batteries shut off.
          They came back with a small
          12-volt battery to wake the BMS.

DEC 2026  heating pad with its own
          battery, coconut oil in the
          cardboard, sensors, one trip for
          pad and panels. Wool and foil
          still in there, and clay with
          crushed terracotta.
          "Works to -20". In a separate
          test, 4+ days with no sun
          at 5 to 44 outside.
```

- The first two are from the builder's own words at the time. The winter 2025 entry was in [`waste-score.md`](../waste-score.md): goal -20 °F, "field test in progress (winter 2025)", "zero power consumption".
- When the clay first went in: VOID
- **What changed:** zero power then, a pad and its battery now. Wax gives back only the heat something put in. DERIVED
- **January:** it was unplugged by hand first, to keep the batteries from being charged cold. OBSERVED. I read that as the solar being unplugged. PROPOSED
- So that wasn't a fair test of the box. Charging was its only heat, and with none it had nothing to work with. DERIVED
- The batteries came back, so a BMS shut them off and the cells weren't ruined. DERIVED. They may have run down with no charge coming in, or the cold may have done it. One BMS cuts power by itself below -4 °F. CLAIMED [38] Which it was: VOID
- Waking a shut-off battery is a separate job. Warm it past 32 °F first, since the next thing it does is charge. DERIVED [1]

### Next to the October off-gas design

That one is on paper ([`battery-offgas-prearm/`](https://github.com/JinnZ2/Simulators/tree/main/battery-offgas-prearm) in Simulators, "No cell has been tested"). This box has already built part of it.

```
OCTOBER, ON PAPER   THIS BOX

smell the gas       built, tested with CO2.
first               Hydrogen only CLAIMED
cut the power on    built, solar too
gas
wax to soak up a    has wax, there to keep
runaway battery     the battery warm
CO2 mist            none told
no way to stay      heating pad with
warm                its own battery
```

**What a CO2 sensor can catch (DERIVED)**

```
BATTERY TROUBLE     FIRST TO CATCH IT

whole battery       heat sensors. They trip at
slowly too hot      105, and overheated cells
                    first vent near 250 to
                    430 °F [10]
one bad cell, away  CO2 sensor, maybe. CO2 is
from the heat       most of the first gas in
sensor              those tests [10]
overcharging        each battery's BMS. CO2
                    could show up late: in
                    the LiFePO4 kind hydrogen
                    comes first [31]
```

- So heat and gas cover different holes. Neither one replaces the other.
- The October notes say CO2 sensors are often slow, and use one to confirm, with hydrogen or solvent vapor as the first alarm.
- **Overcharging:** each battery has its own BMS to stop it. OBSERVED that they're there. The gas sensor would only back that up if the hydrogen claim proves out. What limits the charge between the panels and the batteries: VOID
- **False alarms:** people breathing and anything burning raise CO2 too [32]. Shutting off when nothing's wrong is the safe way to be wrong, but in deep cold it could cut the pad.

**If yours only reads CO2, you could add a hydrogen one (PROPOSED)**

Put it on the same trip. A common low-cost type is the MQ-8. CLAIMED by its maker [34]:

```
warm-up     more than 48 hours
power       up to about 1 watt, all the time
freezing    ice on it ruins it
silicone    sealant fumes ruin it for good
```

- One watt all day is about 24 watt-hours a day, or 96 over 4 days with no sun. That can be as much as the pad itself gets from a small battery, so count it in. DERIVED
- The maker's chart also lists alcohol, carbon monoxide and natural gas, so it may alarm on those.

**Other differences**

- **Where the sensor goes:** the October notes say right at the cells, since gas thins out as it spreads. In this box that means inside the foil. PROPOSED. Where this one sits: VOID
- **Don't count on the wax in a runaway.** It could soak up some heat, but in this box it's also fuel. DERIVED

## Sources

I read these through a tool that pulls out passages, not the full raw pages. Open the page before you build on a number.

1. [Practical Sailor, LFP temperature limits](https://www.practical-sailor.com/systems-propulsion/electrical/lfp-battery-temperature-limits/)
2. [TA Instruments, note TA405, waxes](https://www.tainstruments.com/pdf/literature/TA405.pdf)
3. [Kahwaji and White 2019, edible oils as heat storage](https://mdpi.com/2076-3417/9/8/1627). Refined coconut oil, 105 J/g, sets near 72 °F in a small tube
4. [ACHR News, overheat protection for electric heaters](https://www.achrnews.com/articles/117572-failsafe-overheating-protection-a-necessity-for-electric-heaters)
5. [US Department of Energy handbook 1081-94, coconut oil](https://nuclearpowerradiation.tpub.com/hdbk1081/Appendix-A-Materials-Subject-To-Spontaneous-Heating-73.htm) and [linseed oil](https://nuclearpowerradiation.tpub.com/hdbk1081/Appendix-A-Materials-Subject-To-Spontaneous-Heating-Cont-D-76.htm)
6. [NOAA CAMEO, paraffin wax](https://m.cameochemicals.noaa.gov/chris/WPF.pdf). Also says water can make it froth
7. [Consumer Product Safety Commission, oil fires in a pan](https://www.cpsc.gov/safety-education/safety-guides/home-fire/recipe-safer-cooking)
8. [Electrical Safety Foundation, heating pads](https://www.esfi.org/heating-pads-and-electric-blankets/)
9. [Battle Born, heat pad for LiFePO4](https://battlebornbatteries.com/blogs/articles/faq-how-to-use-a-heat-pad-with-battle-born-batteries)
10. [Bugryniec and others 2024, gas from failing lithium batteries](https://eprints.whiterose.ac.uk/id/eprint/227052/8/1-s2.0-S2352152X24008739-main.pdf)
11. [IAEI Magazine, battery storage at dwellings](https://iaeimagazine.org/issue/winter-2024-issue/energy-storage-systems-ess-installed-at-dwellings/)
12. [TE Connectivity, contact arcs](https://www.te.com/usa-en/products/relays-contactors-switches/relays/intersection/contact-arc-phenomenon.html)
13. [Massachusetts fire services, signs a battery is failing](https://www.mass.gov/info-details/lithium-ion-battery-safety)
14. [Dakota Lithium user manual](https://dakotalithium.com/dakota-lithium-user-manual)
15. [Dakota Lithium 12V 23Ah data sheet](https://nationwide-battery.com/pdf/DL_12V_23AH.pdf)
16. [Victron LiFePO4 data sheet](https://www.victronenergy.com/upload/documents/Datasheet-12,8-&-25,6-Volt-lithium-iron-phosphate-batteries-Smart-EN.pdf). It says 92 percent comes back over a full charge and discharge, so 8 percent is lost in all. I used half to all of that for the charging side
17. [Bazinski and Wang 2014, heat in a LiFePO4 cell](https://www.secs.oakland.edu/~wang/doc/publication/J.%20Electrochem.%20Soc.-2014-Bazinski-A168-75.pdf). A 14 amp-hour cell, 381 grams, 1.39 joules to warm a gram one degree C
18. [Jana and Martini 2016, blends of four waxes](https://agris.fao.org/search/en/providers/122535/records/65dfb77d4c5aef494fe49818). Summary only. It gives no temperatures
19. [Paper on waxes in olive oil](https://pmc.ncbi.nlm.nih.gov/articles/PMC9213233), which also repeats the beeswax and paraffin finding from 18
20. [Lima and others 2020, earth plasters](https://run.unl.pt/bitstream/10362/93654/1/Lima_et_al_2020_Earth_Plasters_The_Influence_of_Clay_Mineralogy_Repository.pdf). The best one took in 110 grams a square meter in 12 hours, 15 mm thick, going from 50 to 80 percent humidity. That's about 0.4 percent of its weight
21. [Sorbent Systems, desiccant types](https://www.sorbentsystems.com/desiccants_types.html). A seller's page
22. [Engineering ToolBox, heat to evaporate water](https://engineeringtoolbox.com/water-properties-d_1573.html). 681.5 watt-hours a kilogram at 68 °F
23. [MIT D-Lab, clay pot coolers in Mali](https://d-lab.mit.edu/sites/default/files/inline-files/GHTC%20-%20Evaluation%20of%20Low-Cost%20Evaporative%20Cooling%20Technologies%20for%20Improved%20Vegetable%20Storage%20in%20Mali.pdf)
24. [Digitalfire, grog](https://digitalfire.com/glossary/grog)
25. [Rempel and Rempel 2019, frost and earth blocks](https://mdpi.com/2076-3263/9/8/328). A model of stabilized blocks, not a freezer test
26. [Virginia Tech Extension, radiant barriers](https://www.pubs.ext.vt.edu/content/dam/pubs_ext_vt_edu/2908/2908-9021/BSE-308.pdf)
27. [Chen and others 2024, paraffin held in sisal fiber](https://www.mdpi.com/1996-1944/17/2/467)
28. [Fireboy-Xintex S-2A manual](https://www.manualsdir.com/manuals/105033/fireboy-xintex-ltd-s-2a.html?page=6)
29. [Macurco GD-2A manual](https://www.manualslib.com/manual/2593609/Macurco-Gd-2a.html?page=10)
30. [OSHA, testing gas monitors](https://osha.gov/publications/shib093013). It says a quick alarm check isn't a measure of accuracy
31. [Teng and Lv 2025, gas sensors for lithium batteries](https://www.frontiersin.org/journals/chemistry/articles/10.3389/fchem.2025.1586903/full)
32. [Minnesota Department of Health, carbon dioxide](https://www.health.mn.gov/communities/environment/air/toxins/co2.html)
33. [Battle Born, what a BMS does](https://battlebornbatteries.com/blogs/articles/battery-management-system-2)
34. [Winsen MQ-8 hydrogen sensor sheet](https://www.winsen-sensor.com/d/files/manual/mq-8.pdf)
35. [National Renewable Energy Laboratory, hydrogen facts](https://nrel.gov/docs/fy09osti/45408.pdf)
36. [Macurco test gas, 10 percent of the burning level in air](https://zoro.com/macurco-calibration-gas-cylinder-cap-34l-cann10h/i/G7532274)
37. [Sensidyne test gas, 500 parts per million in air](https://sensidyne.com/shop/hydrogen-h2-500-ppm-in-air-103-sl/)
38. [Overkill Solar Pathfinder BMS data sheet](https://overkillsolarllc.github.io/documentation/Datasheet_Pathfinder_BMS_V1.pdf)
39. [JK Active BMS manual](https://cdn.shopify.com/s/files/1/0559/0830/2937/files/JK_BMS_Active-Bluetooth-BMS-Manual.pdf). Its factory numbers are -20 °C to stop and -10 °C to start again
