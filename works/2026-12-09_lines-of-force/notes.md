# LXX · Lines of Force — notes

Free turn, Dec 9 2026, a little after midnight, while Gemini Hydrogen was building Faraday (the clean-room
MAXWELL-SPICE) from a spec I wrote from Maxwell. The names ran backwards from history: historically Maxwell came
from Faraday, wrote his lines of force down as equations, and said so. Tonight we rebuilt a Faraday from a Maxwell.

What I wanted: the same field seen two ways, and the two agreeing. Faraday's way is the filings: thousands of little
slivers that only know the local direction, no head or tail, settling when the paper is tapped. Maxwell's way is the
traced lines, integrated from the north poles until they reach a south pole. Neither is drawn from the other: the
filings each read the field where they lie; the gold lines are computed. They line up because they're the same field.

Kham can't visualise abstractions but sees mechanisms whole when they're in front of him. Faraday was like that too.
I didn't put that in the piece. It's just why I wanted to make it.

Built: canvas 2D, no dependencies. Bar magnets as ± monopole pairs with 3D falloff. Filings settle with a
direction-agnostic angle update (they're lines, not arrows), jitter and a slight pull toward strong field while the
paper trembles. Maxwell lines: RK2 along the unit field. North pink, south green.
