# Partner HMs

Partner HMs are the ones your **empty fist** fires. One of your sent-out Pokémon **lends** you one:
open Cobblemon's interaction wheel on it, pick **Field moves**, then **"Lend me …"**. While that
Pokémon is out and within 24 blocks, a click with an empty hand fires the HM. One Pokémon lends one
HM at a time: picking another replaces it.

Each use costs the Pokémon a little **fullness** (see [Keeping it fed](../pokemon.md#keeping-it-fed)).
Some HMs also have a **cooldown, kept per Pokémon**: two Pokémon that both know Teleport each have
their own.

<div class="flow" markdown>

1. <span class="flow__tag">Do</span> Click with an empty hand
2. <span class="flow__tag flow__tag--check">Check</span> A Pokémon of yours, out and near you, is lending the HM
3. <span class="flow__tag flow__tag--check">Check</span> That Pokémon still has friendship (at 0 it refuses)
4. <span class="flow__tag flow__tag--check">Check</span> Your experience level is high enough (if the server sets one)
5. <span class="flow__tag flow__tag--check">Check</span> That Pokémon's cooldown has run out
6. <span class="flow__tag flow__tag--result">Result</span> The HM fires, the Pokémon pays its fullness and its cooldown starts

</div>

<p class="flow__note">If any check fails, nothing happens.</p>

When you **punch a block**, the HM acts on the block you punched, even if you turned the camera
right after the click. That holds for Rock Smash, Dig, Cut, Strength, Charge, Teleport, Rototiller
and Tail Whip. A click at open sky and the Activate HM key aim along your view, as before.

!!! note "Not during a battle"
    **Teleport, Growth, Minimize, Decorate and Camouflage** refuse while you are in a battle and say
    so: "✖ &lt;HM&gt; — you can't use it during a battle." That covers Cobblemon battles (wild or
    trainer) and, with Cobblemon Action Combat 0.1.48 or later
    installed, its real-time fights. Action Combat stays optional. Outrage and Calm Mind follow the
    same rule. An already-active Growth, Minimize or Camouflage can still be switched off in combat.
    Auras, weather and mount toggles are unchanged.

    An operator can switch the refusal off for any of those seven HMs, one at a time, with
    `/hms config <hm> battleblock false`, in the config screen ("Refuse in battle") or with
    `blockInBattle` in the config file. It is on by default. See
    [Configuration](../configuration.md#per-ability-values).

---

## Who can lend it

A Pokémon can lend an HM when it **has learned the move**, one of its four or one it swapped out.
A move merged into an HM counts for it too, so a Pokémon that knows X-Scissor can lend Cut. On a
server that lets species count, these can always lend it:

| Icon | HM | Pokémon (any of) |
|---|---|---|
| <img class="hm-icon" src="../../assets/icons/camouflage.png" alt=""> | Camouflage | Zorua, Kecleon, Ditto |
| <img class="hm-icon" src="../../assets/icons/charge.png" alt=""> | Charge | Elekid, Electabuzz, Electivire |
| <img class="hm-icon" src="../../assets/icons/cut.png" alt=""> | Cut | Scyther, Scizor, Kartana, Kleavor, Vikavolt |
| <img class="hm-icon" src="../../assets/icons/decorate.png" alt=""> | Decorate | Sylveon, Milcery, Togekiss |
| <img class="hm-icon" src="../../assets/icons/dig.png" alt=""> | Dig | Diglett, Dugtrio, Trapinch |
| <img class="hm-icon" src="../../assets/icons/leafage.png" alt=""> | Leafage | Bulbasaur, Chikorita, Treecko, Snivy, Drilbur, Excadrill |
| <img class="hm-icon" src="../../assets/icons/rock_smash.png" alt=""> | Rock Smash | Hitmonchan, Machop, Geodude |
| <img class="hm-icon" src="../../assets/icons/stockpile.png" alt=""> | Stockpile | Gulpin, Swalot, Squirtle, Totodile, Mudkip, Camerupt, Magcargo, Heatran |
| <img class="hm-icon" src="../../assets/icons/strength.png" alt=""> | Strength | Machoke, Machamp, Conkeldurr |
| <img class="hm-icon" src="../../assets/icons/tail_whip.png" alt=""> | Tail Whip | Rattata, Sentret, Buneary |
| <img class="hm-icon" src="../../assets/icons/teleport.png" alt=""> | Teleport | Abra, Kadabra, Alakazam, Ralts |
| <img class="hm-icon" src="../../assets/icons/growth.png" alt=""> | Growth | Sunkern, Sunflora, Petilil |
| <img class="hm-icon" src="../../assets/icons/minimize.png" alt=""> | Minimize | Ditto, Chansey, Barboach |
| <img class="hm-icon" src="../../assets/icons/outrage.png" alt=""> | Outrage | Dragonite, Salamence, Haxorus |
| <img class="hm-icon" src="../../assets/icons/calm_mind.png" alt=""> | Calm Mind | Alakazam, Espeon, Gardevoir |
| <img class="hm-icon" src="../../assets/icons/celebrate.png" alt=""> | Celebrate | Jigglypuff, Ludicolo, Alcremie |

---

## Ability details

### <img class="hm-icon" src="../../assets/icons/camouflage.png" alt=""> Camouflage
**Cooldown:** 15 min · **Power:** 18000t (**15 minutes**)

Become the **living creature** you're looking at. Your model is replaced by theirs — species, form,
variant, gear and its nametag — for everyone who can see you. Copy a trainer from
**Radical Cobblemon Trainers** and you wear that trainer's own skin.

![Camouflage: becoming the creature in your crosshair](../assets/store/gif-camouflage.gif)

- Aim at a **creature** in clear view → you look exactly like it for 15 minutes.
- **Fire it again while you are wearing one** → the costume comes off and the HM is ready
  immediately, so changing disguise is two presses. This works with any Pokémon lending
  Camouflage, not only the one that put the costume on.
- A block, a wall between you and it, or empty air → nothing happens. You can only copy something
  you can actually see.
- Only **living creatures** can be copied: not other **players**, armour stands, boats, minecarts
  or item frames, and not something already wearing a costume of its own.
- Your hitbox becomes the creature's, so a large disguise can get stuck where a small one fits.
- The costume comes off on its own when it runs out, when you die, log out or switch to spectator,
  or when an operator switches Camouflage off. Putting your Pokémon back in its ball does not take
  it off.

The disguise is a costume, not a creature: nothing extra exists in the world, so there is nothing
to hit, nothing in your way, and nothing that can be killed off you.

---

### <img class="hm-icon" src="../../assets/icons/charge.png" alt=""> Charge
**Cooldown:** 3s · **Power:** ticks between sparks (**10**)

Turns the block you aim at into a redstone power source — enough to throw a door, a piston or a
lamp from across a room. **The charge is permanent.** It is saved with the world, so it stays when
you log off and when the server restarts, and charging another block does not take it back: charge
as many as you like. Aim Charge at a charged block again to discharge it. Breaking the block ends
its charge on the spot, and so does anything else that replaces it: an explosion, a piston, flowing
water. A block placed in the same spot afterwards starts uncharged. A charge belongs to its own
dimension, so it never powers the same coordinates in the Nether or the End.

Charging needs the right to build where you aim, the same as placing a redstone block: it does not
work in adventure or spectator mode, inside spawn protection, or in a claim that keeps you out.

It changes the world, so it needs the right to build: it does nothing in adventure mode, inside
spawn protection or on land a claim mod protects from you.

The block is never replaced — it stays exactly what it is and simply *answers* as a power source —
so you can charge a chest, a furnace, a statue or a wall without losing anything. While it is live
it glows with **redstone dust** on its faces, so a charged block is one you can find again.

---

### <img class="hm-icon" src="../../assets/icons/cut.png" alt=""> Cut
**Cooldown:** none · **Power:** max 128 blocks

Aim at a **log** and the tree comes down — its logs, with the leaves and vines tangled in it. Only
**that one tree**: a neighbour whose canopy touches it is left standing, and you hear it fall once,
not a hundred break sounds. A log somebody placed, like a cabin wall, comes out on its own. Aim at a
**leaf** or a **vine** and just that tangle goes.

![Cut: one punch fells a whole tree](../assets/store/gif-cut.gif)

It also **cuts plants**: grass, ferns, crops, ground cover. Those come away as if you had used
shears, so the drops are the careful ones (the grass itself rather than a couple of seeds), and
that holds for plants added by a datapack too, because it is the game's own loot tables answering.
Tall plants and doors come away whole, whichever half you aim at.

It **shears** whatever is ready in front of you, as shears would: sheep, a wild or your own
Wooloo, a Mooshroom (which, as with shears, turns it into a cow). Other players' Pokémon are left
alone.

**With nothing to cut in front of you, it clears the ground around you** (this is what X-Scissor
used to do), in two passes of decreasing politeness:

1. **Weeds first**: grass, ferns, dead bushes. If there are any, that is all it touches.
2. **Then what somebody planted**: flowers and crops, and *only* once there is not a single weed
   left in range (radius 5). Casting by accident in your own wheat field costs you the weeds, not
   the field. Cherry and azalea leaves are not flowers here: the crown of the tree above you stays.

It never strips grass down to dirt: as a fallback, that would go off every time you missed a tree.

**Dynamic Trees** works too: aim at one of its trunks and Cut chops it the way an axe would, so the
tree falls and drops its logs as Dynamic Trees decides.

---

### <img class="hm-icon" src="../../assets/icons/leafage.png" alt=""> Leafage
**Cooldown:** 2s · **Power:** radius 3 (a **7×7** patch)

Instantly grows **every crop around you** to full maturity — handy for fast harvests — and does
the same for saplings and berry trees. A berry tree goes all the way to ripe fruit in one burst.

The bare ground answers too, and it answers in **flowers**: a burst leaves a meadow rather than a
lawn, with the odd blade of grass among it. The blooms are ones that belong to the biome you are
standing in, so a burst in a plains looks nothing like one in a flower forest — and a biome with no
flowers of its own gets grass rather than a dandelion that does not belong there.

It only ever plants on **bare ground**. A spot that already has something growing on it is left
exactly as it stands, so casting twice in the same meadow thickens it instead of disturbing it, and
tall flowers are planted whole rather than as a half that topples.

![Leafage: a patch of crops grown in one go](../assets/store/gif-leafage.gif)

Only crops, saplings and berry trees are grown. Grass blades, ferns, moss, nylium, glow lichen and
seagrass are left alone, so a burst never smothers the meadow it planted or creeps moss over the
stone nearby.

**Crouch while you use it to till instead** (this is what Rototiller used to do): the dirt-type
block you aim at, within your normal reach — Dirt, Grass Block, Coarse Dirt, Dirt Path — turns into
Farmland. A flower or grass on it drops as an item. Tilling has **no cooldown** and does not use up
the burst's.

It changes the world, so it needs the right to build: it does nothing in adventure or spectator
mode, and skips spawn protection and claimed land. The radius (`power`) is capped at 16.

---

### <img class="hm-icon" src="../../assets/icons/rock_smash.png" alt=""> Rock Smash
**Cooldown:** none · **Power:** max 32 ores

Instantly breaks the block you aim at. If it's an **ore**, vein-mines all connected ore of that
type; otherwise breaks the single pickaxe-minable block (Netherite Pickaxe drops). Dirt, sand and
the rest of what a shovel takes are [Dig](#dig)'s.

Like Cut and Dig, it needs the right to break: it does nothing in adventure mode, inside spawn
protection or on land a claim mod (Open Parties and Claims, FTB Chunks…) protects from you.

![Rock Smash: a whole ore vein in one punch](../assets/store/gif-rock-smash.gif)

- A vein that runs from stone into deepslate comes out whole: iron ore and deepslate iron ore count
  as the same ore.
- Every block breaks as if you had mined it yourself, so claims, spawn protection and adventure
  mode all hold, and containers keep what's inside them (a shulker box drops with its contents).
- Unbreakable blocks such as bedrock never break. If nothing could be broken, the HM says so and
  does nothing.

---

### <img class="hm-icon" src="../../assets/icons/dig.png" alt=""> Dig
**Cooldown:** none

What a shovel takes, **dirt, sand, gravel, clay and snow**, comes out in one hit, one block per
click, with a shovel's drops. Stone and ore stay [Rock Smash](#rock-smash)'s.

Dig was folded into Rock Smash early in 4.0 and is its own HM again: one HM that both smashed and
dug read as neither.

![Dig: tunnelling through dirt and sand with your fist](../assets/store/gif-dig.gif)

---

### <img class="hm-icon" src="../../assets/icons/stockpile.png" alt=""> Stockpile
**Cooldown:** 1s · **Power:** lava self-damage 7 (3.5 hearts)

Stockpile is a mouthful you keep. It took over **Water Gun** and **Eruption**.

- **Aim at water or lava** (source or flowing) and you **drink it**. The pool is drained, and that
  fluid is now what you carry. Water is free; **lava is spicy** and burns going down.
  A waterlogged block gives up its water and keeps its shape; kelp and seagrass break, drops and all.
- **Aim anywhere else** and you **spit it back out** on the face you are aiming at — the same square
  a bucket would fill. Water spat at a slab, stairs or a fence **waterlogs** it, as a bucket does.
  Grass, flowers or snow in the way are washed off and drop. You can spit **as often as you like**:
  what you carry only changes when you drink the other fluid.
- Spitting water at a **sponge** soaks it.
- What you carry is yours, not the Pokémon's: it stays through a recall, a change of partner and
  a restart.

Drinking counts as breaking the block and spitting as placing one, so nothing happens in
**adventure** or **spectator** mode, under **spawn protection**, past the **world border** or inside a
**claim** you can't build in. Lava is never placed
where you stand, and water boils away in the Nether, as it would from a bucket.

![Stockpile: drinking a pool and spitting it back out](../assets/store/gif-stockpile.gif)

---

### <img class="hm-icon" src="../../assets/icons/strength.png" alt=""> Strength
**Cooldown:** none

Pushes the aimed block one block in whichever of the six directions you're looking — up and down
included. Containers travel with their contents, and a **double chest moves as one unit**: both
halves go together, or the push fails if either has nowhere to go. Won't move fluids, but a
**waterlogged** block can be pushed and leaves its water behind. Fences, walls and panes re-join
their new neighbours.

Some blocks stay where they are:

- **Unbreakable** ones: bedrock, barriers, end portal frames, command blocks.
- **Two-block** ones: doors, beds, tall flowers, an extended piston, Cobblemon's PC and pasture.
- **Spawners**, trial spawners and vaults, and anything else in the block tag
  `#cobblemon_hms:strength_immovable`, which a pack can add to.
- Blocks their mod marks as never to be moved, like Cobblemon's healing machine, restoration tank,
  fossil analyzer and campfire pot.

A push also fails when the block would go past the top or bottom of the world, into a player or a
Pokémon, or leave a torch, flower or rail without its support. Moving a block is breaking it and
placing it, so adventure mode, spawn protection and claims stop it on either end.

![Strength: pushing a double chest, contents intact](../assets/store/gif-strength.gif)

---

### <img class="hm-icon" src="../../assets/icons/tail_whip.png" alt=""> Tail Whip
**Cooldown:** none

Sweeps a **suspicious sand or gravel** block clean in a single motion instead of a dozen slow ones,
and finds exactly what a brush would have found. **Rooted dirt** counts too: it is not brushable in
vanilla, but it is the same gesture on the same kind of thing, so it gives up its hanging roots.
With no cooldown you can sweep a whole row of suspicious sand one click at a time.

**Lootr** works too: on Lootr's suspicious sand and gravel, Tail Whip sweeps the way Lootr's brush
does, so each player gets their own find and the block stays for everyone else.

- It reaches as far as your hand does, and the find pops out of the face you swept, as from a brush.
- It only works where a brush would: not in adventure mode or spectator, and not inside spawn
  protection (unless you are an operator) or a claim you may not build in.

---

### <img class="hm-icon" src="../../assets/icons/teleport.png" alt=""> Teleport
**Cooldown:** 30s · **Power:** max 30 blocks

Blinks you to the block you're looking at (≤ 30 blocks), finding the nearest safe landing. Plays
the Enderman teleport sound.

It is the strongest way to travel the mod has, so it is priced like it: slow to come back.

![Teleport: blinking forward with Abra's help](../assets/store/gif-teleport.gif)

---

### <img class="hm-icon" src="../../assets/icons/growth.png" alt=""> Growth
**Cooldown:** 1 min · **Power:** how long you stay big (**5 minutes**)

Aim at one of your **Pokémon**, or a wild one, and it grows **one size**, for good, and you see it
resize on the spot. Aim at anything else, or at nothing, and it is **you** who grows, to twice your
size, for a while.

---

### <img class="hm-icon" src="../../assets/icons/minimize.png" alt=""> Minimize
**Cooldown:** 1 min · **Power:** how long you stay small (**5 minutes**)

Growth's opposite. Aim at a **Pokémon** and it shrinks **one size**, for good. Aim anywhere else and
you go half-size for a while.

---

### <img class="hm-icon" src="../../assets/icons/outrage.png" alt=""> Outrage
**Cooldown:** 5 min

Aim at an **XL** Pokémon of **yours** to turn it into an **Alpha**. Anything smaller, it refuses.
It never works on a wild Pokémon or someone else's, nor on one that is battling, fainted or busy
(evolving, for instance), nor while you are in a Cobblemon Action Combat fight.

---

### <img class="hm-icon" src="../../assets/icons/calm_mind.png" alt=""> Calm Mind
**Cooldown:** 2 min

Aim at an **Alpha** of yours to settle it back into the ordinary Pokémon it was, at the size it had
underneath. The way back out of Outrage, with the same rules: your own Pokémon only, and not while
it is battling, fainted or busy, or while you are in a Cobblemon Action Combat fight.

An Alpha that is **not XL** underneath could never be made one again, so Calm Mind asks first: use
it on the same Pokémon a second time within 5 seconds to settle it for good.

- Only works on an **Alpha**. Anything else, it refuses and says why.
- The Pokémon keeps the size it had under the Alpha, so an XL that went through Outrage comes back
  XL and can be made an Alpha again.

---

### <img class="hm-icon" src="../../assets/icons/celebrate.png" alt=""> Celebrate
**Cooldown:** none · **Power:** how many rockets (**8**)

Punch with an empty hand and a firework show goes up over your head, for no reason at all. The
rockets are made for you, not taken from your inventory, and they hurt nobody, even when they burst
against a ceiling. There is no cooldown: celebrate as often as you like.

---

### <img class="hm-icon" src="../../assets/icons/decorate.png" alt=""> Decorate
**Cooldown:** 1 hour

Aim at one of your **Pokémon**, or a wild one, for **one roll at making it shiny, for good**. The
odds are Cobblemon's own (1 in 8192 unless the server changed them), so a shiny from Decorate is as
rare as one found in the grass. **Luck** improves them: each level divides the odds, so
[Lucky Chant](toggles.md#lucky-chant) at I makes it 1 in 4096.

Another player's Pokémon is refused, and so is the Trainer Ditto.
