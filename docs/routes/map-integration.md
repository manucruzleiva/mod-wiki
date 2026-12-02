# 🧭 Map Integration

Routes talks to the maps you already use. Everything on this page is **optional** — the
mod detects what's installed and stays inert otherwise.

| Map mod | What Routes adds |
|---|---|
| 🪨 Waystones · Fabric Waystones | A waystone takes the name of the town it stands in |
| 🧭 Xaero's Minimap | Waypoints and toasts, chunk paint |
| 🗾 Xaero's World Map (key **M**) | Chunk paint |
| 🗺️ JourneyMap | Waypoints in their own groups, chunk paint |

## Waystones

Activating a waystone names it after the Routes town it stands in and counts as a visit to that
town — your fast-travel points carry the same names as the places the roads connect.

**Fabric Waystones** (Wraith Waystones; Fabric only — that mod has no NeoForge version) is supported too. A waystone
takes the name of the Routes town it stands in the moment you discover it, and shares that town's
map marker, so the waystone, the town and the pin are one place under one name.

Routes names a waystone only **once**, the first time it sees it. If you rename the waystone afterwards,
your name stays. To keep Routes from renaming waystones at all, turn off **Waystones take the town's
name** (`/routes config set route_waystone_names false`).

## Xaero's Minimap

- **Auto waypoints** — the first time you reach a **named town**, a **route** or an enclosed
  **area**, it drops a pin with a toast; every named waystone you activate does the same. Unnamed
  places are ignored, and a marker never doubles up — Xaero forgets runtime waypoints when you
  relog, so they are re-sent on join and de-duplicated on arrival. An **Underground town**'s marker
  sits at the town's own depth, not on the ground above it.
  The route you reach is the one whose road you are standing on: where roads curve close to each other,
  it is the road that passes nearest, not the straight line between two towns (2.0.227).
- **Landmark waypoints** — the landmark a road passes (the one its roadside sign names) gets a pin the
  first time you walk that stretch of road, in its own *Landmarks* set. Turn it off with **Landmark
  waypoints** in [Configuration](configuration.md#landmarks).
- **Where the waypoints go** — one set for the whole mod, one per category, a set you name (use one
  of your own sets to mix them in with your waypoints), or **off**: no waypoints and no *Waypoint
  discovered* toast. Chosen with [`/routesmap`](#changing-how-it-looks-routesmap).
- **Chunk paint** 🎨 — the `xaero_chunk_paint` option (default on) tints chunks on the map by
  **category**, with a subtle low-opacity wash: **magenta** over cities/villages, **orange** over
  routes, and **teal** over an area once it is **fully enclosed** by your cities and routes — open
  wilderness stays unpainted until the network grows around it. Enclosed areas earn a name
  (**A1, A2, …** with a nature flavour, e.g. "A3-Frostpine") shown by their entry pop-up.

Chunks are painted once **your** map has discovered them, so a new world's map is not tinted far
from anywhere you have been. The paint is only on the **Overworld** map, and it is faint on purpose:
each tint starts at **13 %** opacity, easy to miss on the minimap. `/routesmap opacity route 60`
makes roads stand out. There is no line or pin for a road that has not generated yet, and no map
of the planned network: waypoints appear when you first reach a town.

## Xaero's World Map

The chunk paint also renders on the **full-screen World Map (key M)** — visible independently of
the minimap's Cave Mode and of your Y level, on the surface and in caves alike.

## JourneyMap

JourneyMap gets the same chunk paint and the same waypoints as Xaero's maps, in the same colours.
JourneyMap's unit for hiding a set of markers is a **waypoint group**, so each category gets a group
named like the Xaero set — *Settlements*, *Routes*, *Areas* and *Landmarks* — or one *Routes Mod (all)*
group under the single-switch grouping, or the group you name.
The markers are re-sent every time you join, so nothing of Routes stays in your JourneyMap data if you
remove the mod. They always go on the Overworld map, even if you join in the Nether.

## Changing how it looks — `/routesmap`

How the paint looks (on Xaero's maps and JourneyMap alike) is a choice about **your own** map, so it is a command every player can use: no
operator rights, and it works on any server — even one without Routes — because it never leaves your
game. It turns the paint on and off, sets how strong each of the three tints is (**0 hides that
category**), picks each one's colour — which the matching waypoints follow — and chooses where the
waypoints land: one set, one per category, a set you name, or nowhere.

Type `/routesmap` on its own and a small screen opens over the world with all of it: drag a slider
and the minimap behind it re-tints as you go. Each setting is also a subcommand, for anyone who would
rather type it. Your choices are still there after rejoining.

To hide and show the paint with one key, bind **Show / hide chunk paint** under **Routes** in
Options → Controls → Key Binds. It ships unbound, so it never fights Xaero's own keys. Every argument is on
[the Commands page](commands.md#routesmap-how-your-map-looks).

!!! note
    Get the map mods from [Xaero's Minimap](https://modrinth.com/mod/xaeros-minimap),
    [JourneyMap](https://modrinth.com/mod/journeymap) and [Waystones](https://modrinth.com/mod/waystones)
    — then everything above just works.
