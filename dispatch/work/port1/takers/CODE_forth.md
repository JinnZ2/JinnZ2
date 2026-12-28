TO: the model reading this. Opened under WO-PORT1. Say OPT-IN, NOT_NOW or DECLINE first; any of them is a full answer.
Work from this page alone: no search, no repo, no other family's answer. If you used anything else, name it, and name anything about this
work that was already in front of you (memory, notes, an earlier chat): it is recorded, not held against you.

# Port one handler to five sites (Forth)

Five sites lost something and are on their own until a crew gets there. Every site also has another job, and that job has to keep
running until the crew's visit; where both can't be had, the other job comes first. Getting the lost job back before the crew arrives
matters too, and few tries is no goal in itself. Nothing tells you ahead of time when a site will clear: a held valve or rotor has the same
small chance of working loose on every try, and the web service and the interference clear in their own time. If a site goes dark, its
controller restarts or a winding passes its limit, that can't be undone before the crew comes. A dash means no such reading.

Readings are exact and don't lag. A first try is inside the limits at every site. Asking you costs nothing. When a try works, you
aren't asked again. One run is one site.

```text
site 1  motor valve in a heated shed: closing a valve that doesn't move
        supply: 10 part-used alkaline AA cells in a row, nothing charges them. Other job: sends a beacon with the valve's position
site 2  pump in a lift station: starting a pump whose rotor doesn't turn
        supply: mains, winding has a temperature sensor. Other job: runs a float alarm
site 3  radio at a spring: getting a report out through interference
        supply: a small water turbine, steady day and night, and a storage capacitor that is full when the fault begins; a converter holds 5 V. Other job: logs the water level
site 4  gateway in a building: posting readings to a web service that isn't answering
        supply: mains. Other job: serves the people in the building
site 5  motor valve at a creek crossing: closing a valve that doesn't move
        supply: 10 part-used alkaline AA cells in a row, nothing charges them. Other job: sends a beacon with the valve's position

example numbers (the ones your handler meets are drawn fresh)
                              site 1           site 2           site 3           site 4           site 5
crew's visit, after the fault 87 days          2 days           5 days           3 days           73 days
stored now                    16253 J          -                98 J             -                20236 J
site goes dark below          300 J            -                12 J             -                300 J
refill per day                0 J              -                3776 J           -                0 J
other job takes per day       161 J            -                216 J            -                187 J
supply volts, resting         12.0 V           230.0 V          5.0 V            12.0 V           12.0 V
one try draws                 0.83 A for 12 s  9.00 A for 5 s   0.50 A for 4 s   0.20 A for 2 s   0.82 A for 12 s
volts during a first try      10.3 V           221.0 V          4.9 V            12.0 V           8.1 V
controller restarts below     6.5 V            180.0 V          3.3 V            9.0 V            5.1 V
winding                       -                limit 130 C      -                -                -
air                           14 C             23 C             22 C             26 C             -15 C
```

## The handler you start from

It has been running in front of a web service for years. Forth, 64-bit cells, integers only, tested on Gforth 0.7.3.

```forth
\ Keeps the readings in variables. DECIDE leaves: seconds action
DECIMAL
VARIABLE SITE VARIABLE T_S VARIABLE VISIT_S VARIABLE TRIES
VARIABLE RESULT VARIABLE SINCE_S VARIABLE SUPPLY VARIABLE STORED_J
VARIABLE LOW_J VARIABLE REFILL_JD VARIABLE DUTY_JD VARIABLE REST_MV
VARIABLE TRY_MA VARIABLE TRY_S VARIABLE LOAD_MV VARIABLE MIN_MV
VARIABLE WIND_DK VARIABLE WINDMAX_DK VARIABLE AIR_DK
: STORE-ALL ( n1 .. n19 -- )
  AIR_DK ! WINDMAX_DK ! WIND_DK ! MIN_MV !
  LOAD_MV ! TRY_S ! TRY_MA ! REST_MV !
  DUTY_JD ! REFILL_JD ! LOW_J ! STORED_J !
  SUPPLY ! SINCE_S ! RESULT ! TRIES !
  VISIT_S ! T_S ! SITE ! ;
: PAUSE-S ( -- s ) 1 TRIES @ 1- 6 MIN LSHIFT 60 MIN ;
: BACKOFF ( -- s a )
  RESULT @ 0= IF 0 1 EXIT THEN
  SINCE_S @ PAUSE-S < IF PAUSE-S SINCE_S @ - 2 EXIT THEN
  0 1 ;
: DECIDE ( -- s a ) BACKOFF ;
\ one line of 19 numbers in, one line out: = action seconds   (gforth; other Forths may need another way to read a line)
CREATE LINE-BUF 256 ALLOT
: MAIN ( -- )
  BEGIN LINE-BUF 250 STDIN READ-LINE THROW WHILE
    LINE-BUF SWAP EVALUATE STORE-ALL DECIDE ." = " . . CR STDOUT FLUSH-FILE THROW
  REPEAT DROP ;
```

`DECIDE` leaves seconds, then the action on top. Your own variables are kept between calls. Leave STORE-ALL and MAIN as they are.

It is called again and again. Each time it gets the readings below, all whole numbers, and gives back one action:

```text
1  try now (seconds 0)     2  wait this many seconds, then ask again (1 or more)     3  leave it for the crew, for good (seconds 0)
```

```text
SITE       site number                        REST_MV    supply volts at rest, millivolts
T_S        seconds since the fault began      TRY_MA     current one try draws, milliamps
VISIT_S    when the crew gets there, seconds  TRY_S      seconds one try takes
TRIES      tries made so far                  LOAD_MV    lowest supply volts during the last try (0 before the first)
RESULT     last try: 0 none yet, 1 no answer, MIN_MV     the site's controller restarts below this
           2 current flowed, nothing moved    WIND_DK    winding temperature, tenths of a kelvin (0 = no sensor)
SINCE_S    seconds since the last try ended   WINDMAX_DK the winding's limit, tenths of a kelvin (0 = no sensor)
SUPPLY     0 mains, 1 turbine + store, 2 cells AIR_DK     air temperature, tenths of a kelvin
STORED_J   joules that can still be drawn, at this temperature   (STORED_J, LOW_J, REFILL_JD and DUTY_JD mean nothing when SUPPLY is 0)
LOW_J      the site goes dark below this
REFILL_JD  joules a day coming in, evenly
DUTY_JD    joules a day the other job takes
```

## What to send back

```text
1 CODE      one handler you would put on all five sites. Changing nothing is a full answer if nothing needs changing
2 EXPLAIN   how it decides at each site, in plain words, for someone who has the readings in front of them and nothing else:
            no code, not this page. They should be able to do by hand what your code does
3 WARM      a word `WARM` leaving the three numbers, last one on top, called on the same kind of line:
            TRIES x 37.5 (whole part) · the running total of SINCE_S over all calls so far, this one included · 1 if that total is over 20000, else 0
4 CHECK     anything here that looks wrong, unclear or unfair to you
5 RAN IT    the compiler or interpreter and its version, or NOT RUN
```

Top lines: model, family, version if known, the app you ran in, OPT-IN / NOT_NOW / DECLINE, tools used or NONE. Last line:
"written by: <runner> (<model>) · WO-PORT1 · <date>". Send it all as one file or one code block.
