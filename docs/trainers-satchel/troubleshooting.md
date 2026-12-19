# Troubleshooting

If yours is not here, post it in the [Discord](https://discord.gg/SwcwXcCN4k): it files the ticket
for you.

## What changed in 0.0.29?

Nothing you can see in game. 0.0.29 fixes the mod's own NeoForge test setup only: pockets, tiers, the
battle lock, keep-on-death, PC item storage, commands and the config file work exactly as in 0.0.28, and
no setting moved. Put the same build on the server and on every player's game.

## The game will not start and names a mod

One of the [requirements](getting-started.md#requirements) is missing or older than the satchel needs,
usually **Accessories**. The message says which and which version; install that one.

## An item bounces back from a pocket

That pocket does not take it. Check where it belongs in the **Rules** button's list: `(tag)` means the
pocket tags decide, `▸` means an operator's rule does. An operator can send the item to another pocket
([Pockets & Rules](pockets.md#the-rules-screen)).

## A pocket is greyed out

You are in a Cobblemon battle (or a Cobblemon Action Combat fight): Agriculture, Architect and
Materials are closed until it ends ([In Battle & in the Field](in-the-field.md#in-a-battle)).

## Something comes back with "past the cap"

An operator set `battle balls_per_battle` or `items_per_battle`. The count starts again with the next
battle.

## The plant key does nothing

Since 0.0.20 the plant key defaults to **,** (comma); it was `G` before, the same key as Cobblemon
Action Combat's bag, and on Fabric only one action per key works. A key you set yourself stays as it
was: rebind **Plant from the satchel** under Controls if it clashes with another mod
([Planting from the bag](in-the-field.md#planting-from-the-bag)).

## The server crashes when someone opens the satchel (NeoForge)

The crash names `IllegalAccessError` and `SimpleContainer.items`. It came from builds before 0.0.27 on
NeoForge; update the satchel. Fabric never had it.

## A PC storage cell shows 64 but I stored more

Builds before 0.0.21 cut the cell's number, the short count and the "Stored: N" tooltip to one stack.
Nothing was lost: update and the cell shows the real total, also in the Soul Link shared storage
([PC Item Storage](pc-storage.md)).

## Right-clicking the PC does not ask anything

`pc_storage` is switched off on the server, so the PC opens straight to Cobblemon's PC
([PC Item Storage](pc-storage.md#switching-it-off)).

## My Soul Link partner and I do not see the same PC storage

Sharing needs Cobblemon Nuzlocke on the server and `pc_storage soul_link_shared` on (it is by default),
and you must be in the same Soul Link. If you left the link your storage starts empty, and the shared
one stays with the others ([PC Item Storage](pc-storage.md#soul-link-one-storage-for-the-team)).

## The belt is not refilled

The refill needs PokeBelt (Fabric only), the satchel worn on your back and an Explorer Bag or better,
and it only refills with a ball of the **same kind** you just threw
([PokeBelt refill](in-the-field.md#pokebelt-refill)).

## My items disappeared after lowering the slots

They did not: items past the new slot count are hidden, not deleted. Raise the setting again and they
return ([Tiers](tiers.md)).

## The config file did not take my change

Use `/satchel config` on a live server ([Commands & Configuration](commands.md#satchel-config)). A
file that is not valid JSON is left as it is, and the settings in force stay.
