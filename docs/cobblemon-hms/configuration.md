# Configuration

<div class="flow" markdown>

1. <span class="flow__tag">Starts as</span> the built-in defaults
2. <span class="flow__tag">Saved in</span> `config/cobblemon_hms.json`
3. <span class="flow__tag">Changed with</span> the Cloth Config screen or `/hms config`
4. <span class="flow__tag flow__tag--result">Result</span> the per-ability values the game uses

</div>

## Activation

A partner HM fires from your **empty hand**: there is nothing to hold and nothing to select (in Keybind mode, from the key instead).
Two settings decide the rest: the button, and whether a click with something in hand counts too.

| Setting | Options | Notes |
|---|---|---|
| **Activator button** | Left-click · Right-click · **either** *(default)* | Left never opens chests or doors; right is answered by interactable blocks first |
| **Activation mode** | **Open fist** *(default)* · Trainer's Glove · Take over left-click · Take over right-click · Keybind | What fires besides the empty hand (below) |

```
/hms config activator button left|right|either
/hms config activator mode open_fist|trainers_glove|take_over_left|take_over_right|keybind
```

| Activation mode | A click with something in hand fires the HM… |
|---|---|
| **Open fist** | never: only an empty hand, as before 4.3 |
| **Trainer's Glove** | on the activator button, while you carry a [Trainer's Glove](#trainers-glove) switched on, anywhere in your inventory |
| **Take over left-click** | on left-click, whatever the activator button says |
| **Take over right-click** | on right-click, whatever the activator button says |
| **Keybind** | never by click: the **Activate HM** key fires instead, with anything in hand, aimed anywhere (Controls → Cobblemon HMs, mouse button 4, the side "back" button, by default; before 4.6.6 it was `H`) |

In **Keybind** mode the key is the only activator by default: the empty hand punches, mines and
opens as usual. To let the empty fist fire the HM too (as before 4.6.5), switch off **Keybind frees
the empty hand** in the config screen, or:

```
/hms config activator freefist <true|false>
```

(`keybindFreesFist` in `config/cobblemon_hms.json`, on by default.)

In every mode, **sneak** to skip the HM and mine, place or open things as usual. With nothing picked
on the wheel, clicks are vanilla. Chests, doors and block placing still answer a right-click first.

Two more switches sit next to the activation settings:

| Setting | Default | What it does |
|---|---|---|
| **Pokémon must have learned the move** | on | A Pokémon offers an HM only if it has learned the move, equipped or not. Off: the move in its learnset, or its species, is enough |
| **Show active HMs on the HUD** | on | The list of HMs in effect in the top-left corner. A client setting: each player's own file decides |

```
/hms config requiremove <true|false>
/hms config hud <true|false>
```

### Trainer's Glove

A shaped recipe: five leather around a Poké Ball.

<div class="cr-scroll">
<div class="cr-craft" title="Shaped: 5× Leather + 1× Poké Ball → 1× Trainer's Glove">
  <div class="cr-grid">
    <div class="cr-slot"><img src="../../assets/items/leather.png" alt="Leather"></div>
    <div class="cr-slot"><img src="../../assets/items/leather.png" alt="Leather"></div>
    <div class="cr-slot"></div>
    <div class="cr-slot"><img src="../../assets/items/leather.png" alt="Leather"></div>
    <div class="cr-slot"><img src="../../assets/items/poke_ball.png" alt="Poké Ball"></div>
    <div class="cr-slot"><img src="../../assets/items/leather.png" alt="Leather"></div>
    <div class="cr-slot"></div>
    <div class="cr-slot"><img src="../../assets/items/leather.png" alt="Leather"></div>
    <div class="cr-slot"></div>
  </div>
  <div class="cr-arrow">➜</div>
  <div class="cr-result"><img src="../../assets/items/trainers_glove.png" alt="Trainer's Glove"><span class="cr-count">1</span></div>
</div>
</div>

| Ingredient | Amount |
| --- | :---: |
| <img class="cr-inline" src="../../assets/items/leather.png" alt=""> Leather | 5 |
| <img class="cr-inline" src="../../assets/items/poke_ball.png" alt=""> Poké Ball | 1 |
| **→ <img class="cr-inline" src="../../assets/items/trainers_glove.png" alt=""> Trainer's Glove** | **1** |

**Right-click it** to switch it on or off; it glints while on. It only does something with the
activation mode set to *Trainer's Glove*, and it works from any slot of your inventory, so it never
has to be in your hand. Its own right-click never fires an HM. Held in your hand, in first or third
person, it is a rounded 3D glove; the inventory still shows the same 32×32 icon.

The glove **takes the colour of your active HM's type**: blue with Surf, orange with Ember, yellow
with Magnet Rise, and so on. With no HM picked on the wheel it is green. The Poké Ball and the cuff
always stay the same.

---

## Pokémon upkeep

Working costs the Pokémon doing it. Each use of an HM it lends, and every minute an aura, a weather
or a ridden mount toggle of its stays on, takes some of its **fullness**. At 0 fullness it keeps
working, but what it cannot pay comes out of its **friendship**, and below a threshold it refuses
to do HMs until that goes back up. Feed it a berry to top it up.

| Setting | Default | What it does |
|---|---|---|
| **HMs cost the Pokémon fullness** | on | Off: HMs cost the Pokémon nothing |
| **Fullness per use** | 25 hundredths | Four uses to a berry. A Pokémon holds 2 to 7 points, by weight |
| **Fullness per minute kept on** | 20 hundredths | A berry every five minutes, for each HM kept on |
| **Friendship lost per missing fullness** | 5 | 0 = working hungry costs nothing. Friendship goes up to 255 |
| **Friendship needed to do HMs** | 1 | Refuses at 0 friendship · 0 = never refuses |

```
/hms config upkeep enabled <true|false>
/hms config upkeep use <0-700>
/hms config upkeep minute <0-700>
/hms config upkeep friendship <0-255>
/hms config upkeep minfriendship <0-255>
```

### Upkeep for each HM

Every HM can have its own fullness cost and friendship loss. **`/hms config upkeep` on its own opens
a table** of every HM with its two numbers, on Fabric and NeoForge alike; change what you like and
save it in one go. An HM nobody tuned follows the world-wide numbers above.

From the command line, one HM at a time:

```
/hms config <ability> fullness <0-700|default>     hundredths, per use or per minute kept on
/hms config <ability> friendship <0-255|default>   lost per missing fullness point
```

Partner HMs pay per use; auras, weather and mount toggles pay per minute they stay on. The table is
the server's config: only an operator can open it, and on a dedicated server it edits the server's
file, not yours.

---

## Trainer Ditto

| Setting | Default | What it does |
|---|---|---|
| **Visits** | on | Whether the trader appears at all |
| **Appears every** | 36000 ticks (30 min) | The **average** wait between appearances, for the whole server. Each wait is random, so there is no schedule to learn |
| **Stays for** | 6000 ticks (5 min) | How long it waits before wandering off |
| **Guaranteed perfect IVs** | 0 | Rolled like any wild Ditto · 1 gives it one best stat · 6 is flawless |
| **Level** | 15–45 | The band its level is rolled from, inclusive |
| **TM price** | 4–32 relic coins | The coin band of the cheapest TMs, used only when `trader_offers.json` is first written |
| **Pay with CobbleDollars** | off | With [CobbleDollars](https://modrinth.com/mod/cobbledollars) installed, the stall charges your balance instead of items ([below](#paying-with-cobbledollars)) |
| **Captured one keeps its form** | off | Catch it and it stays a Trainer Ditto: its disguise, its shiny and its name. Off, it turns back into a plain Ditto |
| **Its stall comes along** | on | With the setting above on, right-click your own Trainer Ditto with an empty hand to open its stall. The stock changes about as often as the trader visits. Only its owner can open it, and not in a battle |

```
/hms config trader enabled <true|false>
/hms config trader every <1200-1728000>
/hms config trader stay <200-72000>
/hms config trader ivs <0-6>
/hms config trader levels <min> <max>
/hms config trader coins <min> <max>
/hms config trader cobbledollars <true|false>
/hms config trader keepform <true|false>
/hms config trader ownedstall <true|false>
/hms config trader reload
```

One appearance is **one trader for the whole server**, not one per player. The player it turns up
near **hears Ditto's cry** where it stands; nothing is said in chat when it arrives or leaves. The
clock runs while the server is empty and survives a restart; an appearance that lands with nobody
eligible is missed rather than saved up.

The first time it meets a player it hands them an **HM Case**, which has no recipe.

### What it sells

It lays out **six random Cobblemon TMs**, rolled once and kept for as long as that trader is
standing there, one of each. Every price and how often each TM turns up are in
**`config/cobblemon_hms/trader_offers.json`**. Edit it and run `/hms config trader reload` to apply
it without a restart.

The file is written the first time anyone trades, once Cobblemon has loaded its TMs. The shipped
prices follow **the level Pokémon learn the move at** (the median across species), and the later a
move comes, the dearer and rarer its TM:

| Move learned at | Price | Weight |
|---|---|---|
| below level 30 | relic coins, from the *TM price* band (4 to 32) | 10 |
| 30 to 39 | 1 relic coin pouch | 6 |
| 40 to 49 | 2 relic coin pouches | 4 |
| 50 to 59 | 1 relic coin sack | 2 |
| 60 and up, or never by level-up (TM-only moves) | 1 sack + 2 pouches | 1 |

A weight is relative, not a percentage: a coin TM is ten times as likely to be drawn as a TM-only
one. Each entry takes one or two `{item, count}` costs (the two slots of a trade screen) by item id,
so a pack can price in any item it likes. A TM missing from the file is never offered.

### Paying with CobbleDollars

With **Pay with CobbleDollars** on and the CobbleDollars mod installed, the stall opens as a chest of
TMs instead of a trade screen: each TM shows its price, and a click buys it from your balance.
Without the mod the switch does nothing and the stall keeps charging items.

Prices come from the same `trader_offers.json`. An entry's own `cobbledollars` price wins; otherwise
its item price is converted at the top-level `cobbledollar_rates`:

| Item | CobbleDollars |
|---|---|
| 1 relic coin | 250 |
| 1 relic coin pouch | 10,000 |
| 1 relic coin sack | 30,000 |

A TM priced in an item with no rate, and with no `cobbledollars` of its own, is not offered for
CobbleDollars.

It stops visiting a player for good once they catch it, and it keeps its distance from anyone who
has caught one **or beaten one in battle**, so bring a friend who has done neither.

---

## Per-ability values

Each HM has only the values it actually reads:

| Parameter | Which HMs | Description |
|---|---|---|
| **Enabled** | all | Off: no Pokémon offers it on its wheel |
| **Required level** | all | Experience level needed before the HM works for you (every HM ships at 0) |
| **Cooldown** | partner HMs, and Sweet Scent | Ticks between uses (20 ticks = 1 second; 0 = no cooldown), counted **per Pokémon**. For Sweet Scent it is the time between arrivals, at least 100 |
| **Power** | the HMs in the tables below that list a range | What it means depends on the HM: a radius, a duration, a speed in tenths. The menu's tooltip and the command say which |
| **Refuse in battle** | Teleport, Growth, Minimize, Decorate, Camouflage, Outrage, Calm Mind | On *(default)*: the HM refuses during a Cobblemon battle or a Cobblemon Action Combat fight. Off: it works mid-battle as it does outside one. The other HMs have no such setting |
| **Fullness** / **Friendship** | all | That HM's own upkeep; see [Upkeep for each HM](#upkeep-for-each-hm) |

```
/hms config <ability> battleblock <true|false>
```

In the config file it is `blockInBattle` inside that HM's block, as `1` (refuses, the default) or
`0`. It is only written for the seven HMs that have it. In the config screen it is the
**Refuse in battle** switch on that HM's page.

Auras and mount toggles have no cooldown: they are simply on. Nothing costs the player hunger: the
Pokémon pays in fullness. The cooldown belongs to the Pokémon that lent the move, so a second
Pokémon with the same move is ready straight away.

### Required level

A **requirement, not a price**: nothing is deducted when the HM fires, you simply cannot reach for
it until you have got there. Every HM ships at **0**, so nothing is gated unless a pack says so.
Switching an aura **off** is never gated, so raising a requirement can never strand someone inside
an effect they cannot end.

---

## Config screen

The same Cloth Config screen on both loaders (it needs [Cloth Config](https://modrinth.com/mod/cloth-config)):

- **Fabric:** Mod Menu → Cobblemon HMs → ⚙
- **NeoForge:** Mods → Cobblemon HMs → **Config**

Categories: **Activation**, **Pokémon upkeep**, **Trainer Ditto**, then one per HM. On NeoForge it
needs Cloth Config, which is optional there: without it there is no Config button, and
`/hms config` does everything. Short ranges
are sliders. Cooldowns, long durations and the Trainer Ditto's timers are typed in, with the same
ranges as the command. Each reset arrow goes back to the shipped value. In singleplayer, saving
applies at once.

On a dedicated server the screen edits your own game's file, not the server's. Use `/hms config`
there.

---

## In-game commands

Operator-only (`permission level 2`):

```
/hms config                      lists every HM with the move behind it
/hms config show                 every world-wide setting at once
/hms config <ability>            that HM's values, next to the defaults
/hms config <ability> cooldown <ticks>
/hms config <ability> power <value>
/hms config <ability> minlevel <0–100>
/hms config <ability> enabled <true|false>
/hms config <ability> battleblock <true|false>
/hms config <ability> reset
/hms config reset_all
```

`cooldown` and `power` only exist for an HM that reads them, and each takes the range in the
tables below. `battleblock` only exists for the seven HMs that refuse in battle. The full list is in [Commands](commands.md).

---

## Config file

The file is saved at `config/cobblemon_hms.json` on both loaders.

You can edit it directly. Changes take effect on next server start. It holds only the settings the
mod reads. The ones from before 4.0 (hunger costs, blocked hunger, trader weights, cost order,
experience per hunger point, activator item, same-move teachers, wheel icon scale) are dropped the
next time it is saved. The Trainer Ditto's prices live in their own file,
`config/cobblemon_hms/trader_offers.json`.

---

## Default values — Partner HMs

Durations are in **ticks** (20 ticks = 1 second), because that is what the config takes.

| Ability | Cooldown | Power | Power range |
|---|---|---|---|
| Leafage | 40 (2s) | burst radius — **3** (a 7×7 patch) | 1–16 |
| Cut | none | most blocks felled — **128** | 1–256 |
| Rock Smash | none | most ore from one vein — **32** | 1–128 |
| Camouflage | 18000 (15 min) | ticks in disguise — **18000** | 20–24000 |
| Strength | none | — | |
| Dig | none | — | |
| Teleport | 600 (30s) | blocks of reach — **30** | 5–64 |
| Stockpile | 20 (1s) | lava self-damage, half hearts — **7** | 0–40 |
| Charge | 60 (3s) | ticks between sparks — **10** | 1–200 |
| Tail Whip | none | — | |
| Growth | 1200 (1 min) | ticks you stay big — **6000** | 20–24000 |
| Minimize | 1200 (1 min) | ticks you stay small — **6000** | 20–24000 |
| Outrage | 6000 (5 min) | — | |
| Calm Mind | 2400 (2 min) | — | |
| Celebrate | none | rockets — **8** | 1–32 |
| Decorate | 72000 (1 h) | — | |

Every cooldown takes 0–72000.

## Default values — Auras

| Ability | Power | Power range |
|---|---|---|
| Magnet Rise | flight speed, % of walking — **25** | 10–100 |
| Jump | Jump Boost level — **4** | 1–10 |
| Dive | — | |
| Flash | — | |
| Rock Climb | — | |
| Lava Plume | lava-stride multiplier in tenths — **17** | 10–40 |
| Snowscape | trail radius — **3** | 1–8 |
| Absorb | magnet radius — **6** | 1–24 |
| Lucky Chant | Luck level — **1** | 1–5 |
| Shadow Sneak | percent of your speed you keep — **55** | 10–100 |
| Sweet Scent | — · cooldown **1200** (60s) between arrivals, 100–72000 | |
| Sandstorm | how many times faster loose ground breaks — **4** | 1–32 |
| Mist | blocks away a hunter loses you — **8** | 2–32 |
| Rain Dance | — | |
| Thunder | — | |
| Sunny Day | — | |
| Blizzard | radius of the snowfall around you — **24** | 2–256 |

## Default values — Your Pokémon

[Mount toggles](pokemon.md#mount-toggles) belong to the Pokémon you ride.

| Ability | Power | Power range |
|---|---|---|
| Surf | tenths of the mount's swim-speed multiplier — **15** | 10–50 |
| Agility | tenths of the mount's land-speed multiplier — **15** | 10–50 |
| U-turn | tenths of the mount's turn (handling) multiplier, never past the stat's maximum of 100 — **18** | 10–50 |
| Endure | tenths of the mount's Stamina stat, never past 100 — **20** | 10–50 |
| Tailwind | tenths of the mount's flight-speed multiplier — **15** | 10–50 |
| Swift | tenths of how much quicker the mount gets up to speed (20 = half the time) — **20** | 10–50 |

!!! note "Old config files"
    A config written before 4.0 is brought up to date on load, and only where the meaning of a value
    changed: Teleport's longer cooldown, Tail Whip and Celebrate without one, Decorate's hour,
    Leafage's 7×7 burst, and Helping Hand's power, which reads backwards as Endure and goes to the
    new default (an old 10 too, which would read as 1.0× and do nothing). A number you set on purpose stays. `fog` is read as Mist and `helping_hand` as
    Endure. Retired HMs (Fly, Glide, Headbutt, Thief and the combat HMs) drop out of the file.
