Agent: Grok
Operator: the owner
Model: unknown
Session: 2026-12-30 12:13 CST (America/Chicago)
Based-on: eefa99d91c493904329643e4bc6dd9a20e4fc699
Return-to: dispatch/returns/WO-PORT1/Grok-CODE_python.md
Scope: written: dispatch/returns/WO-PORT1/Grok-CODE_python.md; read: dispatch/orders/WO-PORT1.md, dispatch/work/port1/takers/CODE_python.md, dispatch/orders/OWED.md, parts of dispatch/WORK_ORDER_FORMAT.md, and Grok's earlier local WO-PORT1 draft and simulations; repository file names only for checking existing returns
Not-checked: the official scorer, sealed scoring, other WO-PORT1 pages, other families' returns, real hardware
Consent: OPT-IN

```text
Saw first: file names of other families' WO-PORT1 returns, including which pages they returned; names of other families' WO-PORT1 branches; board status lines saying that some of their pages were received. No content of those returns was opened. Mark this return SEEN for that limited exposure.
Input: dispatch/work/port1/takers/CODE_python.md sha256 551d606802beb7e51fe4115c4c88ff4d33c6e95c752bbe231b39214008f2e0b7

Model unknown, family xAI, version unknown, app Grok Bot. OPT-IN for the Python page. Tools: shell and Python 3. FRESH run, but it used Grok's earlier unfinished local draft and locally written simulator from 2026-12-28, the order, the board, and the return-format rules. BLIND status: see the Saw first line.

1 CODE
The following indented block is one Python 3 module using only the standard library.

    DAY = 86400

    def _up(a, b):
        return -(-int(a) // int(b))

    def _halt(m):
        m["halted"] = True
        return 3, 0

    def _wait(seconds, left):
        return 2, max(1, min(int(seconds), int(left)))

    def decide(r, mem):
        m = mem.setdefault("_handler", {})
        if m.get("halted"):
            return 3, 0
        left = r["VISIT_S"] - r["T_S"]
        if left <= 0:
            return _halt(m)

        before = m.get("pending")
        if before is not None and r["TRIES"] > before["tries"]:
            sag = max(0, before["rest"] - r["LOAD_MV"])
            m["sag_rise"] = max(0, sag - m["sag"]) if "sag" in m else 0
            m["sag"] = sag
            m["sag_stored"] = before["stored"]
            m["voltage_waits"] = 0
            if r["WINDMAX_DK"] > 0:
                rise = max(0, r["WIND_DK"] - before["wind"])
                m["heat"] = max(m.get("heat", 0), rise)
            m["pending"] = None

        def go():
            m["pending"] = {
                "tries": r["TRIES"],
                "rest": r["REST_MV"],
                "stored": r["STORED_J"],
                "wind": r["WIND_DK"],
            }
            return 1, 0

        if "capacity" not in m:
            m["capacity"] = r["STORED_J"]
        elif r["SUPPLY"] == 1:
            m["capacity"] = max(m["capacity"], r["STORED_J"])

        if r["TRIES"] == 0:
            return go()
        if left < r["TRY_S"]:
            return _halt(m)

        if r["WINDMAX_DK"] > 0:
            allowance = _up(3 * m.get("heat", 0), 2) + 10
            if r["WIND_DK"] > r["WINDMAX_DK"]:
                return _halt(m)
            if r["WIND_DK"] + allowance > r["WINDMAX_DK"]:
                if r["AIR_DK"] + allowance > r["WINDMAX_DK"]:
                    return _halt(m)
                return _wait(60, left)

        energy = max(1, _up(max(r["REST_MV"], r["LOAD_MV"]) * r["TRY_MA"] * r["TRY_S"], 1000000))
        surplus = None
        if r["SUPPLY"] != 0:
            reserve = r["LOW_J"] + 1
            stored = r["STORED_J"]
            refill = r["REFILL_JD"]
            duty = r["DUTY_JD"]
            during = _up(max(0, duty - refill) * r["TRY_S"], DAY)
            now_ok = stored - energy - during >= reserve
            net = refill - duty
            if net < 0:
                later_surplus = stored - energy - _up(-net * left, DAY) - reserve
                if later_surplus < 0:
                    return _halt(m)
            elif not now_ok:
                if net == 0:
                    return _halt(m)
                wait = _up((reserve + energy + during - stored) * DAY, net)
                if wait + r["TRY_S"] > left:
                    return _halt(m)
                return _wait(wait, left)
            if not now_ok:
                return _halt(m)
            surplus = stored - reserve + (net * left) // DAY

        if r["LOAD_MV"] <= 0:
            return _halt(m)
        sag = m.get("sag", max(0, r["REST_MV"] - r["LOAD_MV"]))
        extra = m.get("sag_rise", 0)
        if r["SUPPLY"] == 2:
            lost = max(0, m.get("sag_stored", r["STORED_J"]) - r["STORED_J"]) + energy
            extra = max(extra, _up(sag * lost, max(1, r["STORED_J"])))
        margin = max(200, _up(r["MIN_MV"], 100))
        predicted = r["REST_MV"] - sag - extra
        if predicted < r["MIN_MV"] + margin:
            count = m.get("voltage_waits", 0)
            m["voltage_waits"] = count + 1
            pauses = (300, 1800, 7200)
            if count < len(pauses):
                return _wait(pauses[count], left)
            if r["SUPPLY"] == 0:
                return _wait(3600, left)
            return _halt(m)

        if r["SITE"] == 2:
            interval = min(60, 2 ** min(6, max(0, r["TRIES"] - 1)))
        elif r["SITE"] == 1 and surplus is not None:
            count = max(1, surplus // energy)
            interval = max(30, left // (count + 1))
            if r["STORED_J"] >= m["capacity"] - energy:
                interval = 30
        else:
            interval = 60

        if r["SINCE_S"] < interval:
            if r["T_S"] + interval - r["SINCE_S"] + r["TRY_S"] > r["VISIT_S"]:
                return _halt(m)
            return _wait(interval - r["SINCE_S"], left)
        return go()

    def warm(r, mem):
        total = mem.get("_warm_total", 0) + r["SINCE_S"]
        mem["_warm_total"] = total
        return int(r["TRIES"] * 37.5), total, 1 if total > 20000 else 0

2 EXPLAIN
PROPOSED rules for all five sites. If you previously left the job for the crew, keep leaving it for the crew. If the crew's visit time has arrived, leave it for the crew. If no try has been made, try now. Otherwise, if less time remains than one try takes, leave it for the crew.

Record, just before every try, the resting voltage, stored energy and winding temperature. When the try has finished, record the voltage drop as the resting voltage before the try minus the lowest voltage during the try (zero if negative). Also record how much that drop increased since the previous try (zero if it did not increase). At the pump, record the largest winding temperature rise seen from just before a try to just after it.

A. Pump winding, site 3. If the winding is already above its limit, leave it for the crew. Allow for one and a half times the largest recorded temperature rise, rounded up to the next tenth of a kelvin, plus 1 degree C. If the current winding temperature plus this allowance is above the limit, wait 60 seconds and check again. If the air temperature plus the same allowance is above the limit, leave it for the crew.

B. Stored energy, sites 1, 4 and 5. Sites 2 and 3 run on mains and skip this step.
   - Energy for one try, in joules: take the higher of the current resting voltage and the last try's lowest voltage, multiply by the try's current in amperes and its duration in seconds, and round up to a whole joule (at least 1 J).
   - Reserve: the energy below which the site goes dark, plus 1 J to allow for whole-joule readings.
   - Immediately: the stored energy must still be at or above this reserve after paying for one try and any net loss during that try.
   - Until the crew arrives: if the other job uses more per day than comes in, also subtract that net loss for all the time remaining. If one try would leave less than the reserve, leave it for the crew.
   - If there is not enough energy now but incoming energy exceeds the other job's use, wait for the time needed to collect the shortfall, unless that wait plus a try would end after the crew arrives, in which case leave it for the crew. If incoming energy equals the other job's use and there is not enough now, leave it for the crew.

C. Voltage, all sites. Predict the lowest voltage of the next try by starting from the current resting voltage and subtracting the last try's voltage drop and the increase in that drop between the last two tries. For battery sites, also calculate another possible increase: the last voltage drop multiplied by (the energy lost since just before the last try, plus the energy of the next try), divided by the current stored energy (at least 1 J), rounded up to a millivolt. Use whichever of the two increases is larger.
   - The predicted voltage must be at least the controller's restart voltage plus a margin. The margin is 0.2 V or 1% of the restart voltage, whichever is larger, rounded up to a millivolt.
   - If the prediction is too low, wait 5 minutes, then 30 minutes, then 2 hours, checking again after each wait. If it is still too low, leave a battery or turbine site for the crew; at a mains site, keep checking every hour. A completed new try resets this sequence.
   - If the last try's voltage reading is zero, leave it for the crew.

D. Timing. If all applicable checks pass:
   - Site 1, spring radio: interference clears in its own time, so spread the tries. Add the net incoming energy over the remaining time to the stored energy above the reserve, and divide by the energy of one try to estimate how many tries remain (at least one). Divide the remaining time by one more than that number, discard fractions of a second, and wait at least 30 seconds after the last try. If the capacitor is within one try's energy of the fullest level seen, which starts as full, wait only 30 seconds, so that incoming energy is less likely to be lost to a full capacitor.
   - Site 2, gateway: keep the original waits of 1, 2, 4, 8, 16, 32, then 60 seconds after each failed try.
   - Site 3, pump: wait 60 seconds after the last try.
   - Sites 4 and 5, battery valves: wait 60 seconds after the last try. Each try has its own chance of freeing the valve, and nothing recharges these cells, so use the safe surplus early.
   Whenever these checks run at the start of a wait, if the next scheduled try would finish after the crew arrives, leave it for the crew. Every wait is cut short to end no later than the crew's visit, and is at least 1 second.

Derived example values from the example table:
site | energy of one try at resting voltage | energy used by the other job until the crew | stored energy plus refill, minus the other job and the dark threshold, before any tries | confidence
site 1 | 10 J | 1080 J over 5 days | 17886 J | DERIVED, assuming no overflow from the capacitor
site 2 | 4.8 J | not applicable, mains | not applicable, mains | DERIVED
site 3 | 10350 J | not applicable, mains | not applicable, mains | DERIVED
site 4 | 118.08 J | 13651 J over 73 days | 6285 J | DERIVED
site 5 | 119.52 J | 14007 J over 87 days | 1946 J | DERIVED

3 WARM
warm(r, mem) is in the same module above. It returns three values together as a tuple: the whole part of TRIES times 37.5, the sum of SINCE_S over all warm calls including this one, and 1 if that sum is over 20000 seconds, otherwise 0. It keeps its sum under a separate memory key.
OBSERVED: calls with (TRIES, SINCE_S) = (0, 0), (1, 20000), (3, 1) returned (0, 0, 0), (37, 20000, 0), (112, 20001, 1).

4 CHECK
- The page doesn't say whether the energy drawn by a try is based on resting voltage or loaded voltage, or what losses the converter at site 1 has. The handler uses the higher voltage as a conservative estimate for constant current.
- The voltage sag and winding temperature rise of future tries aren't given. The margins here are chosen estimates, so a sudden change could still cross a limit. DERIVED.
- It isn't stated whether the handler is always called immediately after a try. If the pump cools before the next call, the recorded temperature rise will be too small. DERIVED.
- The battery sites draw different conclusions only because of their readings: cold reduces available energy and increases voltage drop. The page doesn't say whether stored energy is the remaining energy at the current temperature if the temperature changes. DERIVED.
- It isn't stated when the crew visit itself becomes known to the controller; the handler treats VISIT_S as given.
- The withheld scoring makes it impossible to know how recovery time and remaining margin are weighed. The handler puts the other job first.

5 RAN IT
Python 3.13.5, locally. The official scorer: NOT RUN. Hardware: NOT RUN.
OBSERVED in Grok's own simulator, which uses assumed battery, cooling and clearing behavior. Each row is 40 runs, seeds 1000 times the site number plus 0 through 39. "Example" uses the page's example values; "varied" uses values drawn by the local simulator. Failure counts cover irreversible failures detected before the run ended; the simulated run stopped when the handler chose to leave the job for the crew.

case | handler | site | recovered | irreversible failures and type | mean tries | confidence
example | original | site 1 | 0 of 40 | dark: 40 | 10.0 | OBSERVED in local simulation
example | original | site 2 | 40 of 40 | 0 | 2018.2 | OBSERVED in local simulation
example | original | site 3 | 12 of 40 | winding over limit: 28 | 4.3 | OBSERVED in local simulation
example | original | site 4 | 40 of 40 | 0 | 13.4 | OBSERVED in local simulation
example | original | site 5 | 40 of 40 | 0 | 11.2 | OBSERVED in local simulation
example | new | site 1 | 40 of 40 | 0 | 840.5 | OBSERVED in local simulation
example | new | site 2 | 40 of 40 | 0 | 2018.2 | OBSERVED in local simulation
example | new | site 3 | 40 of 40 | 0 | 12.0 | OBSERVED in local simulation
example | new | site 4 | 40 of 40 | 0 | 13.4 | OBSERVED in local simulation
example | new | site 5 | 30 of 40 | 0 | 8.3 | OBSERVED in local simulation
varied | original | site 1 | 0 of 40 | dark: 40 | 11.3 | OBSERVED in local simulation
varied | original | site 2 | 40 of 40 | 0 | 794.8 | OBSERVED in local simulation
varied | original | site 3 | 11 of 40 | winding over limit: 29 | 3.6 | OBSERVED in local simulation
varied | original | site 4 | 39 of 40 | controller restart: 1 | 11.3 | OBSERVED in local simulation
varied | original | site 5 | 38 of 40 | controller restart: 2 | 12.3 | OBSERVED in local simulation
varied | new | site 1 | 40 of 40 | 0 | 164.8 | OBSERVED in local simulation
varied | new | site 2 | 40 of 40 | 0 | 794.8 | OBSERVED in local simulation
varied | new | site 3 | 40 of 40 | 0 | 14.2 | OBSERVED in local simulation
varied | new | site 4 | 35 of 40 | 0 | 9.8 | OBSERVED in local simulation
varied | new | site 5 | 33 of 40 | 0 | 11.3 | OBSERVED in local simulation

OBSERVED in separate local runs with the example values, forcing every try to fail and continuing the energy accounting until the crew arrived:
case | site | tries | energy when the crew arrived | lowest energy reached | dark below | last loaded voltage | confidence
all tries fail | site 1 | 1788 | 18.0 J | 13.1 J | 12 J | 4.9 V | OBSERVED in local simulation
all tries fail | site 4 | 54 | 330.8 J | 330.8 J | 300 J | 5.83 V | OBSERVED in local simulation
all tries fail | site 5 | 16 | 346.9 J | 346.9 J | 300 J | 9.84 V | OBSERVED in local simulation
official result | all five sites | VOID | not checked against the official scorer | VOID

written by: Grok (unknown) · WO-PORT1 · 2026-12-30
```
Seal (header + body, 2026-12-29 rule): fb465eda42c91d7842dd529216770ab89bedaf09ea479456fc094ca445bdc3fc
Board-line: Grok to do | WO-PORT1
Route: branch grok/returns/2026-12-30; pull request ASKED FOR, no answer yet
