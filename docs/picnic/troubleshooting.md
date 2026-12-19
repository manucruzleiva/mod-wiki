# Troubleshooting

Common surprises, what causes them, and what to do. If yours isn't here, post it in the
[Discord](https://discord.gg/SwcwXcCN4k) — it files the ticket for you.

## The game won't start and names Cobblemon

Picnic needs **Cobblemon 1.8.0 or newer**. Install or update Cobblemon; nothing else needs changing.

## A re-roll cleared the area but spawned nothing

The table tells you what went wrong:

- **"…nothing spawns on built ground."** You're on a built floor: planks, bricks, quartz,
  concrete, glass, wool. Cobblemon only spawns on natural ground (grass, dirt, stone, sand). Put down
  some natural blocks, or turn on [built platforms](spawn-rerolling.md#built-platforms) with
  `/picnic config platforms enabled true`.
- **"…there was nowhere around here to spawn any."** There's no ground near your altitude inside the table's radius,
  for example a tiny platform over the void. Make the platform bigger, or widen the table's reach with
  `/picnic config reroll radius <tier> <blocks>`. On Cobblemon 1.8.0, Picnic 5.0.0 and older also said
  this on very flat ground (flat grass or a flat platform); update Picnic and it spawns there.
- **"The area is still loading. Try again in a moment."** You just arrived (a teleport, a waystone, fast
  flight) and the Pokémon around you haven't loaded yet. Nothing was spent and nothing was despawned. Wait a
  second or two and click again (6.0.0+).

Over an ocean or a river the message names the biome, because the biome decides which Pokémon can
come at all. With the first two messages the bread is spent: the area was cleared, and that can't be
undone.

## A re-roll spawned fewer Pokémon than usual on snowy or leafy grass

On Cobblemon 1.8.0, Picnic 6.0.2 and older could come up one or two Pokémon short when the grass
around the table was partly covered by snow layers or fallen leaves and the re-roll radius was small.
Picnic 6.0.3 spawns on those spots itself, so they count like bare grass. Update Picnic. On Cobblemon
1.8.4 and later Picnic almost never needs to do this.

## The table said it spawned Pokémon, but I can't see them

Fliers take off. For 30 seconds after a re-roll a flier that leaves the table's radius turns back, so
look up and around. If you set `flierleash` to `0`, they roam at once. See
[Pokémon that fly](spawn-rerolling.md#pokemon-that-fly-spawn-flying).

## "The table is still resting…"

There's a cooldown (5 seconds by default) **per table and per player**. Swapping tables doesn't skip
it. The blocked attempt costs no bread. An operator can change it with
`/picnic config reroll cooldown <seconds>`.

## "Out of bread!"

Each re-roll costs bread (7 / 5 / 3 by tier). It comes from the table's fuel slot or from a placed
[Picnic Basket](interactions-and-items.md#picnic-baskets) nearby.

## My settings screen changes do nothing on a server

The Mod Menu / Cloth Config screen edits **your own** config file. On someone else's server the
server's settings win, and the screen says so. Ask an operator to use `/picnic config`.

## A table with a Water, Fire or Strange basket wrecks things

Those baskets are built for one place: underwater, the Nether, the End. Anywhere else each re-roll
floods or scorches around the table, and the Strange one won't stay put. See
[where each table can go](picnic-tables.md#where-each-table-can-go). Swap the basket on an Expert table,
or an operator can turn it all off with `/picnic config hazards enabled false`.

## My Diving, Hot or Strange table became an Expert table

That's 5.0.0: those tables are now [baskets](picnic-tables.md#baskets). An old one turns into an Expert
table with the matching basket in its slot the first time it loads, and works exactly as before.

## I can't put a special basket in my table

Basic and Advanced tables keep the basket they were crafted with (the slot shows a padlock). Water,
Fire, Strange, Alpha and Combat baskets go in an **Expert** table.

## The game stays on "Saving world" when I quit

On Minecraft 1.21.1 a quit soon after you reach new terrain can stay on "Saving world" until you close
the game. It shows up when the server is lagging and chunks you just left load again (you turn back,
teleport a second time, or a command or mod loads them) while new terrain nearby is still generating.
The loop is in Minecraft's own chunk code: a chunk that is still generating keeps putting its unload
back in the queue, and the save never finishes. It was seen with mods, in Picnic's test runs on Fabric
and NeoForge; Picnic loads no chunks on that path, and a vanilla-only repro is still pending. A
dedicated server's `/stop` takes the same code path, but no hang has been seen there yet.

What to do: waiting a few seconds after arriving somewhere new before you quit may help. If it already
hangs, close the game; chunks not saved since the last autosave are lost. Tracked as
[Picnic issue #177](https://github.com/manucruzleiva/cobblemon-picnic/issues/177).

## Reporting a bug

Every re-roll is written to `logs/latest.log` (unless `/picnic config reroll log false`): what was
cleared and what spawned, with species, level and position. Attach that part of the log to a report
and it already says what happened.

## Known limitations

- **Re-rolls never guarantee a shiny.** The table only asks Cobblemon to spawn again; the odds are
  Cobblemon's, improved only by the [Shiny Aura](shiny-aura.md).
- **Seat counts are fixed per tier** and can't be configured.
