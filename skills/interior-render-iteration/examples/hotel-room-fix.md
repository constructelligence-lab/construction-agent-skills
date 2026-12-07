# Worked example: fixing a hotel room image

*Synthetic. The image and project are invented to show the shape of a good answer. It is not a recorded
model run.*

## What the user said

> Hotel guest room image for the operator's review. Layout and camera are good, they liked the green
> headboard. But the bed looks huge, the ceiling looks about 4 m high, and there's sunlight coming from the
> corridor side as well as the window. Also the carpet is too busy. Using an editor that does masks.

## A good answer

**Three changes, in this order.** Scale and light first, because the carpet looks different once they are
fixed.

1. **Ceiling height and bed scale** — global, so use the whole image at low strength (about 0.35):

   ```text
   Same hotel guest room, same camera and layout. Ceiling height about 2.6 m: the top of the window
   frame is close to the ceiling. King-size bed in correct proportion to the 2.1 m door. Keep the green
   upholstered headboard, the bedside lamps, the desk and the window position exactly as they are.
   ```

2. **One light direction** — mask the corridor-side wall and floor:

   ```text
   Soft indirect light only, no direct sunlight, shadows falling away from the window.
   ```

3. **Calmer carpet** — mask the floor only:

   ```text
   Low-pile carpet in muted grey-green with a very subtle texture, no pattern.
   ```

**Keep:** camera, layout, the green headboard, the window, the lamps. **Avoid:** text, logos, fisheye
distortion, duplicated lamps, furniture cut by walls, light from two directions.

**Check before you accept it:** the door is still about 2.1 m against the bed and ceiling; every shadow
falls away from the window; the headboard has not changed colour (masks often shift nearby colours);
the bed has not lost its legs or merged with the floor.
