# Base twelve and geometry: a note on the mathematics

Status: the owner's account, by voice, 2026-12-06, quoted. Co-authored, CC0. Claude's readings
are marked as such. **Not established:** which tribes or periods counted this way, and how. The
owner: "it's not new. It's actually like really, really old."

Scope, in the owner's words (voice, 2026-12-06 09:40): "there was a lot of different kinds of ...
deviations of that depending on what the ... geography needed. But I mean, that was just one way
of counting or of doing things ... according to our stories ... certain tribes went their own way
in their own type of counting from the very, very old way, because it fit better." Read this
file as one counting practice among several, not as the counting of any particular tribe.

## In the owner's words

- "Can you imagine a system where instead of 10 ... everything is based in ... 12, where 12 used
  to be the 10, so everything in that was a single digit up until the number 12"
- "that's what a lot of our ... geometric shapes are built off of is the 12"
- on why translation is hard: "that is probably why a lot of stuff just does not translate very
  well."

## Claude's reading (PROPOSED)

```text
divisibility  12 divides by 2, 3, 4, 6; 10 only by 2, 5. In base 12 a third is 0.4 and a quarter
              0.3, exactly; in base 10 a third is 0.333..., rounded somewhere
geometry      twelve equal spheres can touch one central sphere (closest packing has twelve
              neighbours); a circle splits into twelve 30-degree parts through the hexagon; the
              icosahedron has 12 vertices and the dodecahedron 12 faces
translation   pushing a twelve-based geometry through base 10 turns clean thirds and sixths into
              repeating decimals that get rounded. The rounding is small, and it carries forward:
              the same dropped-constant error as elsewhere in these repos
```

What the tools should do: keep such ratios as exact fractions (explorative-math `exact/` already
works in Fractions and in a + b*phi), or in their own base, not as rounded decimals. A count read
in base 12 is logged with its base, the way every reading logs its instrument bound.

Related: `story-weaver-and-medicine-woman.md` (the physics underneath a telling has to still
apply).
