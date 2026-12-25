# 🎮 Hardcore Nuzlocke

The classic ruleset, enforced by the game instead of by your honour. Every rule below is a switch on
the **NUZLOCKE** tab at world creation, and every one of them can be changed later — see
[Commands & Config](commands.md). The one thing that is not a switch is the difficulty: while the
ruleset is on, the world is set to **Hard** every time it starts.

```mermaid
%%{init: {"flowchart": {"curve": "basis", "nodeSpacing": 28, "rankSpacing": 38, "padding": 16}, "themeVariables": {"fontSize": "15px"}}}%%
flowchart TD
    E[🐾 Wild Pokémon appears] --> F{First encounter<br/>in this zone?}
    F -->|Yes| C[🎯 You may catch it]
    F -->|No| X[🚫 Poké Balls bounce]
    C --> N[✍️ Nickname it<br/>mandatory, ESC-proof]
    N --> Y[🎉 Welcome to the team]
    Y --> D{Does it faint<br/>in battle?}
    D -->|Yes| RIP[💀 Permadeath<br/>no healing · no battling<br/>PC or release only]
    D -->|No| Y
```

## The rules

| Rule | What it means |
| --- | --- |
| 🎯 **One catch per zone** | Only the first wild you meet in a zone is catchable. A spent zone bounces Poké Balls, in battle and out. Fleeing or knocking the encounter out spends it just the same. |
| 💀 **Permadeath** | A fainted Pokémon is dead: no healing of any kind, no battling, no trading. The PC or release, nothing else. |
| ✍️ **Mandatory nicknames** | A blocking screen on every Pokémon you obtain, laid out like its summary: the Pokémon animated in a portrait, its species, level, gender, types and ability, and its four moves as cards in their type's colour, with their PP — so you name it knowing what it is. The name is **final**: renaming it from the Summary or the PC is refused. Leaving the game with the screen open brings it back on your next login, and you keep the Pokémon. Your starter is the exception: leave before naming it and the pick is undone, so you choose again from the same three. |
| ✨ **Shiny clause** | A wild shiny is always catchable and never spends the zone. |
| 🔁 **Duplicates clause** | A Pokémon whose line you already own cannot be caught, and does not spend the zone — that encounter waits for something new. What you own includes your starter, gifts, trades and everything you have evolved. |
| 🥚 **Egg clause** | A hatchling is tied to where it **hatches**, like a wild catch: it takes that zone's encounter, so an egg will not hatch in a zone you have already spent — it waits until you carry it somewhere new. This holds even with the first-encounter lock off, and a shiny hatchling spends the zone like any other. Eggs can also be banned outright, or exempted. |
| 😴 **Defeated Catch** | With [Defeated Catch Chance](../defeated-catch-chance/index.md) installed (optional since 1.5.77), a wild you beat lies on the ground for a while, asleep at 1 HP and catchable: a second chance at the encounter, KO experience included. Catch it and it is the zone's encounter; let the window run out or let it get away and the zone is lost. A wild from a zone you already spent gets no window. Without that mod, or with **Defeated catch** off, beating the zone's first encounter loses the zone, as in a classic Nuzlocke. |
| 😠 **Aggressive wilds** | About one species in five comes after you instead of meleeing you, and its first hit starts a battle. A wild above your level cap never does. If you can't battle right then (no Pokémon standing, only off-type Pokémon under the Gym Leader Challenge, or Soul Link keeping everyone in their ball), its hit lands as normal damage instead. |
| 🏥 **Whiteout** | Losing a battle sends you back to your **respawn point**: the last Pokémon Center you used, or your bed, or the world spawn without one. Running out of usable Pokémon anywhere is a Game Over. |
| 📈 **Level cap** | Follows your trainer card. With [Cobblemon Cities & Structures](https://modrinth.com/mod/cobblemon-cities-structures), each of its gym leaders you beat is a badge that raises it (15, 25, 35, 45, 55, 65, 75, 75, then 100), any order; the higher cap wins. Catches above it go straight to the PC, and no wild Pokémon above it turns a hit into a battle. |
| 🎒 **No bag in battle** | The battle bag is closed. A second mode blocks **only healing**, leaving X items legal — Poké Balls are never blocked. |
| 🧗 **No Escape Rope in battle** | The [Escape Rope](#escape-rope) refuses to work mid-battle. Switch it off and the rope pulls you out of a fight. |

### ⚔️ In Action Combat fights

With [Cobblemon Action Combat](../action-combat/index.md) installed, its real-time fights play by the
same rules as a turn-based battle. Without it nothing changes.

| | |
| --- | --- |
| **The encounter** | A wild fight counts as the zone's first encounter, and a capture in it is recorded. Running from it loses the encounter. |
| **Intruders** | A wild Pokémon that joins the fight mid-way is never the zone's encounter: you can fight it and knock it out, but under the first-encounter rule it cannot be caught. A shiny still can. |
| **Losing** | Losing the fight whites you out. A road-trainer fight you finish is no longer owed. |
| **Soul Link** | Shared deaths land once the fight is over. |
| **No running** | With **No forfeit** on, holding the flee key does nothing but remind you there is no surrender. Switching to another Pokémon still works. Needs Action Combat 0.1.42 or newer. |
| **Rope, bag and challenges** | In a fight the [Escape Rope](#escape-rope) refuses, bag healing on your Pokémon is blocked, and road trainers and aggressive wilds do not start a second battle with you. Needs Action Combat 0.1.48 or newer. |
| **Action Combat = battle** | The rope and bag rules above apply in Action Combat fights while **Action Combat = battle** is on (the default). Switch it off and those two rules only apply in normal Cobblemon battles, so the rope and bag healing work in an Action Combat fight. Road trainers, aggressive wilds and Soul Link are not affected: they still see the fight, so no second battle opens on top of it. |

!!! warning "Not yet"
    Defeated Catch opens no catch window in an Action Combat fight: knocking out the zone's encounter
    there loses the zone.

### Zones

A zone is a place, and the place decides the rule. What counts as one place is your choice at world
creation, under **Capture zones are**. **Geography** and **Both** need [Routes](../routes/index.md):
without it, or with **Zones follow Routes** (`routes_integration`) off, every mode uses the biome.

| Mode | A zone is |
|---|---|
| **Geography** | The world Routes draws: every **numbered Area**, every **named route** and every **town** is its own zone. A route's zone reaches one chunk past the road, so a Pokémon caught just off it counts for the route; each road chunk belongs to the route Routes actually built through it, so on a curving road the first stretch after a fork is that road's zone, not the short road before it (needs Routes 2.0.227 or newer; with an older Routes, where the strip touches two routes the lower route number takes it). In the overworld, everything not enclosed in an Area is one shared **Wild** zone — it is in your log from the first minute, and early on it is most of where you can catch, so growing the road network is what earns you new zones beside it. In any other dimension (the Nether, the End, CobbleSafari's Safari) **every biome is its own zone**, so each type area of the Safari grants its own first encounter. |
| **Biome** | The biome you are standing in. This is the classic tabletop rule, and the one that works from the first minute — it does not wait for a road network to exist. |
| **Both** | The **pair**. A route that crosses taiga and then swamp is two zones and gives you two encounters, listed as *Route 3 — Taiga* and *Route 3 — Swamp*. |

Under **Geography** and **Both**, structures are **sites**, and a site grants **one encounter per KIND
of site**: your first pillager outpost is an encounter, the next outpost is a place you have already
spent. Site encounters can be switched off entirely, in which case a structure counts as whatever
surrounds it.

Changing the mode part-way through a run re-reads every catch you have already made, which can re-open
or merge zones you had spent. The setting says so where you pick it.

Crossing into a new zone puts its name on screen as a title, with its state beside it: ○ free,
● an encounter in progress, ✔ caught, ✘ lost. The title can be switched off.

The zone of an encounter is always **the one you are standing in**, the one on that title, never the
one the wild Pokémon stands in. At the edge between two zones, a wild a few blocks across the line
still counts for your zone: if the title says ✔ the ball bounces, if it says ○ the catch is yours and
is logged there (since 1.5.103; before, the wild's side of the line decided).

#### Zones a map maker drew

A world builder can mark out their own towns, routes and areas with Routes'
[zone commands](../routes/commands.md), and the run plays by them: walking into one announces the name
they gave it, the one-catch rule covers that whole zone, and the log lists it under that name.
Resizing or renaming a zone keeps the catch already made in it. Deleting one hands its ground back to
the zones the generator drew.

### The log

The run's record is a **Log** tab in Cobblemon's Pokémon summary, on the tab strip next to Info,
Moves, Stats and Marks. Press **I** (rebindable) or run `/nuzlocke log` and your party's summary opens
on it.

- **Every zone you have discovered is a slot**, coloured by what happened there: grey while the
  Pokémon you caught there is alive, Cobblemon's fainted red with the Pokémon drawn see-through once
  it has died, and a dark empty slot for a zone with no encounter yet. The zone you are standing in
  has the PC's pointer beside it.
- **The filters are a column of chips** on the left. One group is by state — **Alive**, **Dead**,
  **Waiting**, **Empty** — and the other by **kind** of zone: towns, routes, areas, sites, the Wild
  and your starter. Each chip shows how many rows it would show with the other filters as they are,
  and the two groups work together, so "the towns I have not caught in yet" is two clicks. Most of a
  long log is **Empty**: zones you have found and not yet had an encounter in.
- **From a Pokémon to its row in one click.** Switching to the Log tab from a Pokémon's summary
  lands on that Pokémon's row, scrolled into view and marked with the pointer; if a chip was hiding
  it, that chip is turned back on.
- **And back.** Clicking a party Pokémon in the log takes you to its Info page; one that is dead,
  released or in the PC says so instead.

Your **starter** is in it, and so is anyone's [Gym Leader Challenge](#gym-leader-challenge) type. In a
[Soul Link](soul-link.md) every member's encounter in a zone is a slot of its own, and a second
**Soul Link** tab sits after the log.

### In the PC

A dead Pokémon's PC slot has the same fainted-red frame behind its see-through sprite, in a box, in
the party column and while you carry it, so the PC reads the same way the log does. Cobblemon's
wallpaper picker also offers a **cemetery** — a moonlit graveyard with Poké Ball headstones — to
dress the box where your fallen rest, with the same alternate and glow versions as Cobblemon's own
wallpapers.

## 🎓 Gym Leader Challenge

A monotype run: **one elemental type for the whole run**. Your starters are drawn from it, and you may
only enter a battle while every Pokémon on your team carries it. It sits on top of the Nuzlocke rules
and is optional for each player.

### Picking your type

1. **You are asked when you go to pick your starter**, not the moment you spawn. Each player answers
   for themselves.
2. **Every type on the server is a tile**, in that type's colour, on a screen drawn in Cobblemon's own style. Clicking one only marks it; the run
   is decided by the **Lock in** button, so a misclick cannot choose for you.
3. **Play without the challenge** declines it in one click: no type lock, normal starters, any team.
   You are not asked again this run.
4. **Escape backs out without answering.** The question comes back the next time you reach for a
   starter, and you cannot get to the starter screen before you answer it.

Once locked in, the type is yours until the run ends. Server owners can switch the offer off for
everyone — see [Gym Leader Challenge settings](commands.md#gym-leader-challenge).

### What the type changes

| | |
| --- | --- |
| 🎁 **Starters** | Three random base-stage Pokémon of your type, whatever the starter mode says. The starter level, shiny and Legendary / Paradox / Ultra Beast filters still apply. If your type has fewer than three eligible species, you get the pack's normal starters. |
| ⚔️ **Battles** | Every living Pokémon in your party must carry your type, or the battle does not start. The message names your type and every Pokémon you need to box first. Dead Pokémon in the party do not count. |
| 💎 **Mega and Tera** | With **Mega / Tera OK** on (the default), a Pokémon also counts when its Tera type is yours, or when a Mega form of its species carries your type — a Gyarados belongs on a Dark run, because Mega Gyarados is Water/Dark. |
| 🎯 **Catches** | An off-type catch goes straight to the PC, and **it still counts as that zone's encounter** — the message says so. The challenge decides what you may *use*, not how many tries you get, so you cannot keep throwing balls in one place until your type turns up. |
| 📖 **The log** | Your type is shown at the top of [the log](#the-log). In a [Soul Link](soul-link.md) it also shows the type of every partner who is online. |

!!! info "Gifts, trades and eggs"
    Only wild catches are boxed for you, and only while the first-encounter lock is on. A gift, trade
    or hatchling of another type stays in your party, and the battle rule stops you fighting until you box it.

### Starting over

- **`/pokemonrestart`** wipes your run and clears the type. You pick again when you choose your new
  starter.
- **`/nuzlocke reset`** (operators) clears a player's type and asks them again right away. They keep
  their team, so they may need to box Pokémon that do not fit the new type.

See [Commands & Config](commands.md).

## Trainers and the Escape Rope

<div class="grid cards" markdown>

-   ### ⚔️ Trainers on the roads

    [Routes](../routes/index.md) places them; this mod sets the rules they follow. They challenge
    you on sight and duel each other between fights — but only when it is fair: you
    are not already battling, they are off cooldown, the levels are close, and **you are in front of
    them**. Nothing challenges you from behind. Crouching holds them off, so you can walk up and
    use the trainer's own menu, and so does riding over a drop with no ground to land on.

    A trainer in a battle cannot be killed, so the fight always resolves. A trainer who has ended
    a run carries a ☠ tally of them in its name — and so does every other trainer of that name.

-   ### 🧗 The Escape Rope

    A one-tap trip back to your respawn point — and, by default, it will not fire mid-battle or mid-fight in Action Combat.

</div>

!!! note "Gyms and the Elite Four"
    Since 1.5.58 this mod no longer builds gyms beside towns or an Elite Four on a road: that is the
    job of PokeGyms. Gyms already built in an older world stay standing. Wherever a Gym
    Leader stands, **leaders wait to be challenged** — you walk in and ask. Lt. Surge is the exception.

!!! note "Road trainers and road Pokémon come from Routes"
    Since 1.5.65 this mod no longer places trainers or wild Pokémon sources on the roads:
    [Routes](../routes/index.md) does, so no road gets two sets. The trainer rules above still apply to
    every trainer on the road. Worlds already played keep what is standing there.

## 🧗 Escape Rope

Use it and you are whisked back to your **respawn point**, the same place a whiteout sends you.

| | |
| --- | --- |
| **Where it sends you** | the last Pokémon Center you used, or your bed or respawn anchor; the world spawn if you have none |
| **Restrictions** | Overworld only, 10-second cooldown, and not mid-battle (or mid-fight in Action Combat) while **No Escape Rope in battle** is on, which is the default |
| **Cost** | one rope per use, free in creative |

On a Nuzlocke run, refusing to fire mid-battle is the whole point: a fight you started is a fight you
finish. Two settings change that, both on by default and both set live with `/nuzlocke set`:

| Setting | Default | What it does |
| --- | :---: | --- |
| `disable_escape_rope_in_battle` | on | off = the rope works mid-battle and pulls you out of the fight |
| `cac_fights_count_as_battles` | on | off = an Action Combat fight does not count as a battle for the rope and the no-bag rule, so both work in it. Cobblemon battles are unaffected |

### 🪢 Crafting

A **shapeless** recipe — the arrangement in the grid does not matter, the ingredients just have to be
in the table together. One craft makes **two**.

<div class="cr-scroll">
<div class="cr-craft" title="Shapeless: 2× String + 1× Ender Pearl → 2× Escape Rope">
  <div class="cr-grid">
    <div class="cr-slot"><img src="../../assets/items/string.png" alt="String"></div>
    <div class="cr-slot"><img src="../../assets/items/string.png" alt="String"></div>
    <div class="cr-slot"></div>
    <div class="cr-slot"><img src="../../assets/items/ender_pearl.png" alt="Ender Pearl"></div>
    <div class="cr-slot"></div><div class="cr-slot"></div>
    <div class="cr-slot"></div><div class="cr-slot"></div><div class="cr-slot"></div>
  </div>
  <div class="cr-arrow">➜</div>
  <div class="cr-result"><img src="../../assets/items/escape_rope.png" alt="Escape Rope"><span class="cr-count">2</span></div>
</div>
</div>

| Ingredient | Amount |
| --- | :---: |
| <img class="cr-inline" src="../../assets/items/string.png" alt=""> String | 2 |
| <img class="cr-inline" src="../../assets/items/ender_pearl.png" alt=""> Ender Pearl | 1 |
| **→ <img class="cr-inline" src="../../assets/items/escape_rope.png" alt=""> Escape Rope** | **2** |

## Just want the routes?

The whole ruleset stands down on demand and Routes keeps working — roads, waypoints and map paint
all intact. Set **Enable Nuzlocke** to off on the NUZLOCKE tab at world creation, or run
`/nuzlocke disable` on a world that already exists. To soften one rule instead of all of them, see
[Commands & Config](commands.md).
