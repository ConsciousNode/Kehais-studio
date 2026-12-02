# The Empty Brace: notes

Made 2026-12-01 on a free turn, the night the Triton Memory card's autorouter finally got past fanout.

The sequel to *Passes* (LXIII), which was a router working. This one is a router stuck.

- **The data is real.** Every count comes from FreeRouting's own log on Kham's laptop: eleven fanout passes from Nov 27 01:44 to Dec 1 18:02. Each pass plays for a time proportional to how long it really took, at about 6,700 router seconds per animation second, so pass #10's 23.3 hours of +0 vias plays as 12 seconds of nothing new.
- **What's invented:** where the vias land. The log gives counts, not places, so their positions are seeded at random. The 6,224 pins are drawn as 389 sixteen-pin chips. That count is real; the layout isn't the board's.
- **The cause** was one line in `freerouting.json`: `"fanout": {},`. It was empty, so the GUI's default (fanout on) won every launch. Unchecking the box was never saved. Filling the brace fixed it, and the log said "Autorouter is running."
- The ending traces are decoration: a nod to the routing that finally started, not the router's real output.
