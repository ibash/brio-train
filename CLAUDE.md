# CLAUDE.md

Read `README.md` first. It has the specs, measurements, constraints, design history and open issues for this train.

## Working on the design

- The design is `cad/n20_train.sc`. Edit it through the SolidCraft MCP server (`solidcraft`).
  - Load `skill_reference {"skill":"solidcraft-modeling"}` before modelling.
  - Run `inspect_design` to see the current state.
- The user watches edits live in the SolidCraft app. If the MCP server reports headless mode, ask the user to open the app and reconnect with `/mcp` before building anything.
- Change parameters or feature expressions; don't hard-code numbers. Every size in the model follows the parameters listed in the README.
- After a change:
  - run `inspect.interference` (expect 0);
  - save;
  - re-export the changed printed bodies to `stl/` with the existing file names.
  - Tell the user which STLs changed.
- If SolidCraft refuses to save, export or insert in this folder, it is the allowed-folders restriction described in the README. Tell the user rather than working around it silently.
- `tools/curve_fit.py` checks wheelbase and wheel width against curved track. Run it before changing `WB`, `W` or the wheel/rim sizes. The current design scores 0.52 at R90; the BRIO-like reference is 0.56.

## How the user wants changes handled

These preferences come from earlier sessions on this train:

- **Shape or cosmetic requests** ("make it look better", "fillet it", "smoother transition"):
  - Take the minimal reading.
  - Confirm which part they mean.
  - Propose one clean, uniform shape, with a cross-section preview if the shape is in doubt.
- **Don't touch parts they didn't name.**
  - Asked to fillet the motor pocket, Claude once filleted the battery box and the outer edges.
  - Asked for wheels "a little further apart", Claude once built a steam-engine body shell.
  - Both were wrong.
- **Don't stack features.** Layering slopes, ramps and partial fillets produced a shape the user called "horrible". The fix they liked was a single shallow arch.
- **Keep verification silent.** Do volume and interference checks, but report results, not the arithmetic. Quote: "who cares about the volume? just do a fillet".
- **Be honest about printability.** Don't claim an overhang or bridge prints without supports unless it clearly does. The user prints on a Bambu printer and avoids supports, because their support interface material forces a prime tower.
- **Hardware on hand:** M3 socket cap screws in many lengths, and no countersunk screws.
- **Writing style:** plain, literal language. No metaphors or flourishes.
