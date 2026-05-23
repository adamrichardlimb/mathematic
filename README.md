# mathematic

This is an [atype](https://www.atypography.com/) font which draws characters on a 3x3 grid _(see adzytype.txt)_ and derives abstract symbols from them by taking each point where lines (called Ligatures) collide on that grid (called CollisionPoints) and then uses some simple rules:

1. Collision Points connecting two ligatures draw a line between the midpoints of those ligatures.
2. Collision Points connecting three ligatures draw a triangle whose vertices are the midpoints of those ligatures.
3. Collision Points connecting four ligatures draw a rectangle whose vertices are the midpoints of those ligatures.

## TODO:
- Come up with metric markers for the system: I think the below may work:

```
○•○•○
•••••
○•○•○
•••••
○•○•○
```

As each empty circle represents where a CollisionPoint may exist, and filled circles represent where midpoints may be.

- Create animations showing how to derive standard letters from mathematic glyphs.
