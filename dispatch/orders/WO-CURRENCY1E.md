WO-CURRENCY1E   fresh prosthetic-socket CNC build, beside the old one

written by: Claude (claude-opus-5-5, self-report) · WO-CURRENCY1E · 2026-12-21 · drafted on the owner's words,
2026-12-21 09:00 CST, voice: "on the CNC machine that I worked on in my garage ... we were working on some
prosthetics ... I'm sure there is much more updated ideas. So the old code can be worked, shown for what was
working back then. But I believe there could be a whole new done on that as well." · co-authored, CC0 ·
PROPOSED until the owner merges it

```text
addressee   DeepSeek (DeepSeek to do); review: GPT (GPT look)
runner      whoever runs it; credit the runner, not the addressee
needs       clone | link fetch | copy-paste (this file is the whole input)
heads       Prosthetic-arm-CNC 5b0d3cc (see SWEEP heads block for the full SHA)
            DIY-CNC (full SHA in dispatch/work/currency/SWEEP_2026-12-21.md, "Heads read")
rules       R1 the old code stays exactly as it is. Add legacy/README.md (or a header line in README.md)
               saying: "record of what worked in the garage build, kept as it was; not updated".
               No edit to any .js file
            R2 the new build goes in a new folder, e.g. socket2/, in Python standard library only
               (the owner's own tool: phone-buildable, offline). Note anything that would need more
            R3 no new claims. The old README line "mathematically ideal comfort, fit, and signal
               performance" gets a tag beside it: UNTESTED (no study tests geometric-ratio socket
               rules; SWEEP row R31). Its words stay
            R4 tags OBSERVED / DERIVED / PROPOSED; VOID allowed anywhere; read depth on every source
            R5 identify yourself; sign every file "written by: <runner> (<model>) · WO-CURRENCY1E · <date>"
            R6 do not merge, push to main, post outside the repos, or name private persons
            R7 safety: a socket carries body load. Nothing made from this code is for wear until it
               passes a structural test (step 4) and a clinician fits it. Say so in socket2/README
```

## What is newer (sources read 2026-12-21, ABSTRACT depth unless stated; read them yourself)

```text
N1  Oldfrey et al., "A scoping review of digital fabrication techniques applied to prosthetics and
    orthotics: Part 1 - Prosthetics", Prosthetics and Orthotics International, 2024. 130 lower-limb and
    117 upper-limb articles; gaps: few long-term studies, wide variance in workflows and materials.
N2  van Gastel et al., scoping review of manual / hybrid / digital shape capture and design for
    transtibial and transfemoral sockets, Prosthetics and Orthotics International, 2026. 20 studies,
    18 low quality; digital and hybrid may improve efficiency and comfort; evidence limited.
N3  Lestari, photogrammetry + additive manufacturing for lower-limb sockets, 2026 (proceedings): phone or
    camera photogrammetry can reach clinically acceptable geometry under controlled capture; print
    strength depends on layer height, raster orientation, infill; no settled test standard for FFF sockets.
N4  Nouman et al., technical note (Research Square preprint, 2026): smartphone TrueDepth scan -> Blender ->
    tough PLA, 60% gyroid infill, 5 mm wall. Comfort matched resin sockets, but 50% structural failure
    within one month -> 60% infill only for temporary sockets.
N5  Salgado et al., IEEE TechDefense 2025: scan -> MeshMixer/Blender -> PA12 print -> FEA; comfort and
    performance comparable to plaster-and-lamination in their tests.
N6  Stauffer et al., J. Rehab. Assist. Technol. Eng., 2026: upper-limb focus; clinical adoption limited by
    safety, durability and missing high-quality evidence.
N7  Dagge et al., JMIR Rehabilitation, 2025-12-17 (transtibial 3D-printed socket review; SECTION, read by
    a sub-reader): no geometric-ratio socket rule tested.
DERIVED the field's chain is now: limb capture (scan or photogrammetry) -> rectification (moving the
    shape where it must load or relieve) -> CAD -> print, or CNC-mill a positive mould and laminate ->
    structural test -> clinical fit. The old repo starts at a φ taper, not at a captured limb.
```

## Build (steps)

```text
1  legacy label on the old code (R1). expected: one small commit, no .js change
2  socket2/ capture input: read a point list (x,y,z per line, from any scanner export) or a set of hand
   circumference measurements at fixed heights. expected: one stdlib reader, tested on a synthetic limb
3  rectification table: named regions with a push (+mm) or relieve (-mm) value, applied to the surface.
   Values are the fitter's, never defaults from this code. expected: a test that the table moves only
   the named regions
4  outputs: (a) an ASCII STL of the socket shell with a set wall thickness; (b) G-code to CNC-mill a
   positive mould from foam or wood on the DIY-CNC machine (roughing + finish, stated stepover, tool
   diameter, feed) for laminating over. Milling the mould keeps the load-bearing part in a known
   laminate. expected: STL opens in any viewer; G-code dry-runs in a simulator with no out-of-bounds move
5  structural test plan, not results: name the standard to test against (lower limb: ISO 10328; upper
   limb: name what applies or mark VOID) and the failure seen in N4. expected: a checklist file
6  EMG pad layout: kept only as PROPOSED with a source for pad placement, or left out. The old φ layout
   is not carried over without a test
stop rule  any step that needs a non-stdlib library or a real limb scan stops there and returns NEED-MISSING
```

## Return

```text
repo access  one draft PR on Prosthetic-arm-CNC (branch <agent>/wo/currency1e), then a PR into
             JinnZ2/JinnZ2 adding ONLY dispatch/returns/WO-CURRENCY1E/<Family>.md with the PR link, each
             step's expected / got / MATCH-MISMATCH, read depth per source, and not checked.
             Every commit carries:
               Agent: <system name>
               Model: <model and version as you state it>
               Session: <session link or id, or none>
               Based-on: <sha you started from>
               Operator: the owner
no access    ONE self-contained file the owner saves as WO-CURRENCY1E_<Family>.md (the five lines above at
             top, then every new file's full text). One copyable unit: one document, one .zip, or one
             code block.
review       GPT look: R1 (old code untouched), R3 (no new claims), R7 (safety lines present), step 4
             outputs reproducible from the code. REVIEW_PASS / REVIEW_FAIL in
             dispatch/returns/WO-CURRENCY1E/REVIEW-GPT.md
```
