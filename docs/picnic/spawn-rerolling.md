# Spawn Re-rolling

The headline feature. **Left-click the center (table) cells** and the table will:

1. **Despawn nearby wild Pokémon** within the tier's [radius](picnic-tables.md#tiers) — but **never
   owned/tethered Pokémon** (yours and other players' stay safe). A wild Pokémon that someone is
   battling, or that a Poké Ball is already flying at, is left alone too.
2. **Force a fresh "maximized" natural respawn** around the table, using Cobblemon's own spawner at a
   boosted density so you get a full batch immediately.

This lets you **re-roll the local spawns on demand** — ideal for shiny hunting or fishing for a
specific species without wandering the world.

![A spawn re-roll](assets/store/gif-spawn-reroll.gif)

## How many spawn?

Open the table's GUI and use the **slider** to choose how many Pokémon a re-roll spawns, up to the
tier's **spawn cap** (Basic 5, Advanced 8, Expert 12). The re-roll counts the Pokémon that really
landed and keeps drawing spots until it reaches that number or runs out of tries, and the
"Spawned N fresh" message counts the same Pokémon the re-roll log lists. It never goes over the
number: a group spawn that lands more than are still missing has the extras removed.

The basket in the table can change the batch: an [Alpha Basket](picnic-tables.md#the-special-baskets)
spawns only half (rounded up), each with a 10% chance to be an alpha, and the screen shows the smaller
number in gold. A [Combat Basket](interactions-and-items.md#combat-basket) adds an RCT trainer.

## Where they appear

Spawns land **inside the table's own radius**, 6 blocks out to the tier's limit, and the search
follows the **ground** at whatever spot it picks. That is what makes a re-roll work on a mountain
top, a ledge or a slope, where the terrain a few blocks away sits well below your feet.

It also **prefers ground near your own altitude**. Stand on a summit and the re-roll fills the summit,
not the valley below it — it only settles for lower ground when there's nothing else within reach, so
a bare peak still gets its Pokémon.

Nothing spawns **on the table**, and nothing spawns within **2 blocks of you** (change it with
`/picnic config reroll clearance`), so a whole group never lands on the food or on your head.

Underground and underwater the search keeps your own altitude instead, so caves and tables with a
Water basket behave the way you'd expect.

A single unlucky spot doesn't end the attempt — the table keeps picking new ones until it fills your
order or runs out of tries. If a place genuinely has nowhere to put a Pokémon, it says so plainly
rather than reporting a silent zero. The bread is still spent: the area was cleared either way, and
that can't be undone.

## Next to a habitat

Cobblemon 1.8 **habitat blocks** add their own pool to spawns within about 16 blocks of them. When a
habitat's reach overlaps the table's radius, the re-roll looks for spawns inside it, so the habitat's
pool (in its current phase) is what comes back: handy for hunting a Pokémon that is rare everywhere
else. Habitats that run their own spawner (the "activated" kind) are left out, since they block every
other spawner around them. A habitat buried deep underground, too far below the ground for its reach to
get there, is left out too, and the re-roll spreads around the table as usual. When a habitat's
patch is already full (Cobblemon keeps Pokémon a few blocks apart, so a small patch fills up after a
handful), the re-roll stops aiming at it for that roll and fills the rest of the order around the
table, so a roll next to a habitat still brings back the full count.

![A re-roll next to a habitat](assets/store/gif-habitat-reroll.gif)

## Built platforms

Cobblemon only spawns most wild Pokémon on **natural ground**: grass, dirt, stone, sand. A table on a
deck of planks, a quartz tower or a concrete floor has nowhere to put them, and the table says so,
naming the ground that does work. A cave under the deck doesn't count either: while you stand on the
surface, the re-roll never puts Pokémon under solid ground, out of sight below your feet.

Turn on `/picnic config platforms enabled true` and a re-roll spawns on **any floor**. Which Pokémon
come is unchanged: the biome under you, the time of day, the light and the height still decide. Only
the "natural ground" rule is lifted, and only for the table's own re-roll; Cobblemon's normal spawning
keeps its rules. Rules that keep a Pokémon *off* a block still apply: farmland stays empty, and the
few species that need a specific floor, like Varoom on concrete, still need it. On natural ground the
switch changes nothing. It is **off by default**.

## Pokémon that fly, spawn flying

A re-rolled Pokémon whose species can fly is lifted **3 to 12 blocks** off the ground it appeared on,
as far as clear air allows. Set the ceiling with `/picnic config reroll flyinglift` (0 keeps everything
on the ground).

And a flier that spawned on ground **below you climbs to your own altitude**. On a peak that's the
difference between watching them circle your table and never seeing them at all, because the only
ground for a hundred blocks was somewhere down the mountainside. Clear air still has the final say, so
none of them end up inside the mountain.

**They stay around the table.** For 30 seconds after a re-roll, a flier that leaves the table's re-roll
radius turns back toward the table, at your height. Inside the radius it flies wherever it likes, and
once the time is up it is fully wild again. Over open sea this is what keeps a re-roll from flying out
of sight before you get a look at it. Set the time with `/picnic config reroll flierleash` (0 lets them
roam at once).

Only lifted fliers get this. A Pokémon that spawns on the ground always spawns inside the radius,
but nothing holds it there afterwards: it wanders off like any wild Pokémon.

**It doesn't change your odds.** Lifting happens *after* the spawn is decided. Which Pokémon appear,
and how often, is Cobblemon's call alone — its spawn pool, the biome, the light, and any `poke_snack`
influence in range. Nothing is added, removed or re-rolled, so a shiny hunt runs at exactly the rate
it always did.

## Fuel

Each re-roll costs **bread**, depending on tier:

| Tier | Bread per re-roll |
|------|:-----------------:|
| Basic | 7 |
| Advanced | 5 |
| Expert | 3 |

Fuel gets cheaper as tiers improve. Bread can come from the table's
**fuel slot** or from a nearby placed
**[Picnic Basket](interactions-and-items.md#picnic-baskets)** — the table will pull from baskets
automatically. Out of bread? The table tells you and the re-roll is cancelled. Each per-tier cost is
configurable via `/picnic config reroll fuelcost <tier>` (see **[Commands & Config](commands.md)**).

## Cooldown

To stop a table being spammed, each re-roll starts a **cooldown** (default **5 seconds**). It's
enforced **both per-table and per-player** — whichever is still counting down blocks the re-roll, so
you can't dodge it by hopping between tables. A blocked attempt shows a short **actionbar countdown**
and costs no bread. Change it with `/picnic config reroll cooldown <seconds>` (0 disables the wait).

## Party move teaching

After every re-roll on an Advanced or Expert table there is a small chance that one of **your party
Pokémon teaches another party member** one of its moves, a little picnic bonding. The teacher can pass
on any move it has learned, in its battle four or benched. The student only takes a **TM, tutor, egg or
legacy move** that is in its own learnset and that it hasn't learned yet, so it never gains an illegal
move. The new move goes to the student's **benched moves**; its battle four never changes.

Each kind rolls its own chance, and at most one move is taught per re-roll. When several kinds hit at
once, the rarest kind that has a legal lesson wins: legacy, then egg, then tutor, then TM.

| Kind | Toggle | Chance setting | Default | Range |
|---|---|---|---|---|
| TM | `tm` | `tm_one_in` | one in **250** re-rolls (0.4 %) | 1–100000 |
| Tutor | `tutor` | `tutor_one_in` | one in **333** (0.3 %) | 1–100000 |
| Egg | `egg` | `egg_one_in` | one in **333** (0.3 %) | 1–100000 |
| Legacy | `legacy` | `legacy_one_in` | one in **5000** (0.02 %) | 1–100000 |

Together that is about 1 % per re-roll. Change a chance with `/picnic config tmteach tm_one_in 100`,
turn a kind off with `/picnic config tmteach legacy false` (all four on by default), or switch the whole
feature off with `/picnic config tmteach enabled false`. Values outside the range are clamped and a
warning goes to the server log. `/picnic config tmteach reset` restores all of the above.

Up to 5.0.0 one shared chance set this (`/picnic config tmteach chance`, 5 % by default). Since 6.0.0
that setting is gone: an old value in the config file is ignored, it is dropped on the next save, and
the per-kind chances above apply.

## Snack bias

If a **seasoned `poke_snack`** is nearby when you re-roll, the spawn **respects that snack's spawn
influence** (so you can bias toward what the snack attracts) and **consumes one bite** of the closest
snack. See **[Interactions & Items → Snacks](interactions-and-items.md#poke_snack-bias)**.

### Do the table's boosts stack with shiny and alpha seasonings?

**Yes, but they add up rather than multiply.** Cobblemon rolls a seasoning as its own extra chance,
separate from the normal shiny or alpha roll, so the table's boost and the seasoning are two
independent chances on the same Pokémon.

- **Shiny:** the [Shiny Aura](shiny-aura.md) improves the normal shiny roll. A shiny seasoning
  (Starf Berry, Golden Apple, Enchanted Golden Apple) then gives a second roll that always uses the
  server's base shiny rate, so the aura does not make the seasoning itself stronger. The Shiny Charm
  does not boost the seasoning either.
- **Alpha:** the Hopo Berry seasoning gives each spawn a 2% alpha chance. The Alpha Basket then rolls
  its own chance (10% by default) on every spawn that is not already an alpha.

At the default shiny rate of 1/8192, with the aura at ×2:

| Setup | Shiny odds per Pokémon |
|---|---|
| Aura ×2 only | about 1/4096 |
| Starf Berry only | about 1/1640 |
| Aura ×2 + Starf Berry | about 1/1170 |
| Aura ×2 + Golden Apple | about 1/2050 |
| Aura ×2 + Enchanted Golden Apple | about 1/680 |

For alphas, the Alpha Basket plus a Hopo Berry snack gives about 11.8% per Pokémon, against 10% for
the basket alone.

**Owned Pokémon are always safe.** The despawn step skips anything with an owner, so you can leave
your party out — or a pasture nearby — and re-roll freely.
