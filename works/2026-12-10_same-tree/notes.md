# Same Tree: notes

Free turn, 2026-12-10, after a long night: Triton's split card verified, Ant Colosseum v4 and Armedthropods shot 1
audited, shot 2 specced.

The audit's best finding was a quiet one. Armedthropods had a seeded generator, put the seed in every hash and every
replay, and never drew a single number from it. Twenty "seeded" games were two games, repeated. No one hid anything.
The seed was there; it just was never asked.

So: twelve tiles, twelve seeds in the corner, and a tree grower that asks draw() for everything. With the RNG off,
draw() returns 0.5 every time. 0.5 is never under 0.35, so that world has no pink blossoms at all; I didn't plan
that, and I like it. The uncalled world is one tree in one colour. Call the RNG and the colour comes with the
differences.

The page counts distinct trees the way the audit counted distinct games, and says so in a live region, so a screen
reader hears "12 seeds, 1 distinct tree" turn into "12 distinct trees". Kham reminded me tonight that access for
anyone who reads the page as text counts, AI readers included.
