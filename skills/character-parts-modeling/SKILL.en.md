---
name: character-parts-modeling
description: Use when making a character 3D model. Never generate the whole character in one shot; first produce front/back/side turnaround reference sheets, then break the limbs and body into parts and produce front/back/side sheets for each part, then model the parts one by one, fitting each back into the whole for acceptance, and finally assemble and deliver. Use together with the blender-ai-modeling skill, which covers each part's topology, UV, material, rigging and acceptance rules.
---

# Character Parts Modeling Skill

[简体中文](SKILL.md) · [English](SKILL.en.md)

## Core idea

In the pre-AI era, modelers did not make a whole character in one shot either: first came design sheets and turnaround views, then part-by-part modeling, then assembly. Generating a whole character with AI in one go skips every intermediate acceptance step, so proportion, topology and interface problems all explode at the end, and fixing one place means redoing everything.

This skill breaks the workflow back into the normal steps:

```text
Character turnaround sheets → Parts breakdown table → Per-part turnaround sheets → Whole-body proportion mannequin
→ Model parts one by one → Fit each finished part back into the whole for acceptance → Assemble and deliver
```

But one correction must be obeyed: **modeling in parts does not mean modeling parts in isolation**. Each part looking good on its own, only for proportions to drift and interfaces to mismatch once assembled, is the most common failure of this route. The prevention is to first set up a whole-body proportion mannequin as the assembly frame, make each part in the context of the whole, and fit it back for checking as soon as it is done. Assembly is not the last step; it is every step.

## Hard rules

- Never generate or model the whole character in one shot and deliver it directly. Turnaround reference sheets and a parts breakdown table must come first.
- Never model from a single front view or a single 3/4 view. A 3/4 view is only a style reference; the modeling basis is the orthographic front/back/side views.
- Never accept a part in isolation. When each part is finished, it must be fitted back onto the whole-body proportion mannequin and its silhouette compared against the turnaround views from multiple angles.
- Never leave assembly to the end. The later interface problems are found, the bigger the rework.
- Never boolean-merge all parts into one dead mesh for delivery. Assembled delivery means a scene with clear part separation that stays editable and riggable; only continuous skin areas with aligned loops are candidates for welding.
- Each part's modeling quality follows the blender-ai-modeling skill: structure before shape, quads and functional loops, shape/texture/animation kept in separate layers, multi-angle multi-mode acceptance.

## Stage 1: Character turnaround reference sheets

Generate or prepare the reference sheets first, then talk about modeling. If the reference sheets fail, everything after them is rework.

Requirements:

- Complete views: front, back, left side, right side. A fully left-right symmetric character may provide one side only, marked as mirrored; asymmetric designs (side-parted hair, single-side accessories, weapons) must provide both sides.
- Orthographic projection, no perspective distortion; all four views at the same scale, in the same stance, on the same baseline, with the top of the head and the soles of the feet aligned.
- Use an A-pose (arms lowered about 30 to 45 degrees) or an explicitly agreed T-pose. The A-pose is friendlier for shoulder modeling and weighting; decide which one before starting and keep it consistent throughout.
- Neutral expression, fingers naturally spread or explicitly agreed; no fists, and no poses or clothing that hide the joints.
- Include proportion guide lines: mark the head-to-body ratio in head lengths, and align horizontal lines for the chin, shoulders, elbows, wrists, hips, knees and ankles. The same landmark must sit at the same height in all four views.
- Layered sheets: one turnaround sheet each for the body base, hair, clothing and accessories, or clear layer labels on a single sheet. Hair and skirt hems hide body structure; drawing them mixed together is the same as not drawing them.
- Attach a color palette: swatches and color values for the main color, secondary color, skin tone and hair color, shared by all later part sheets.

Gate: landmarks aligned across the four views, consistent proportions, joints unobscured, complete palette. If any item fails, regenerate the reference sheets first; do not model from wrong sheets.

Reference sheet generation prompt template (replace the bracketed content per character):

```text
Character turnaround sheet, orthographic front view, back view, left side view
and right side view of the same character in one row, identical proportions,
same height, aligned on one baseline, A-pose, neutral expression,
[character description: hairstyle, clothing, accessories, style], clean anime style, flat colors,
white background, no perspective, no shadow, model sheet, character design
```

## Stage 2: Parts breakdown table

Write the breakdown table before modeling. Breakdown granularity serves deformation and editing needs; do not split for splitting's sake: small structures such as fingers and clothing folds usually stay with their parent part instead of becoming separate parts.

Reference breakdown (add or remove per character):

- Head and face, front/back/side hair locks, hair accessories
- Neck, torso, pelvis
- Upper arm, forearm, hand (mirrored left/right)
- Thigh, shin, foot and shoe (mirrored left/right)
- Top, skirt or trousers, coat, belt and accessories

For each part, the breakdown table must state clearly:

```text
Part ID and name:
Layer: body / hair / clothing / accessory
Mirroring: modeled independently / mirrored copy (state the mirror axis)
Dependent parts: what it fits against or covers (for example, hair covers the head, sleeves cover the upper arms)
Interface: connection position and orientation with neighboring parts, interface loop count, interface radius or size
Overlap allowance: how much larger a covering part must be than what it covers (for example, hair shell, skirt hem, shoes)
Pivot point: center of rotation (required for joint parts)
Acceptance focus: what this part most easily gets wrong
```

The interface contract is the core of the breakdown table. Neighboring parts' interface loop counts, radii and positions are agreed before modeling; two parts each made their own way, only to find the interfaces do not match at the end, is the inevitable result of having no contract.

## Stage 3: Per-part turnaround sheets

Generate or prepare front/back/side sheets for each part. Part sheets are not a fresh freehand redraw; they are broken out and refined from the character turnaround sheets, to prevent proportion drift.

Requirements:

- Use the character turnaround sheets as the sole source of proportions. When a part sheet conflicts with the turnaround sheets, the turnaround sheets win and the part sheet is corrected.
- Each part sheet includes faint outlines (ghost outlines) of neighboring parts, marking its position in the whole and how it fits against them. Drawing an isolated part alone throws away the interface information.
- Mark dimensions: part length, width and thickness in head lengths or centimeters, plus interface positions and sizes.
- Mark pivot points and bend directions (joint parts) and mirroring relationships (left/right parts).
- Share the Stage 1 color palette; colors must not be redrawn differently on each part sheet.

Gate: part sheets consistent in proportion with the character turnaround sheets, complete interface annotations, complete neighbor outlines.

Part sheet generation prompt template:

```text
Model sheet of [part name] only, orthographic front view, back view and side
view, same character design and color palette as the reference turnaround,
neighboring body parts shown as faint ghost outlines, attachment points
marked, flat colors, white background, no perspective, no shadow
```

## Stage 4: Whole-body proportion mannequin (assembly frame)

Before making any detailed part, build a whole-body proportion mannequin in Blender from simple block shapes:

- Use capsules, boxes or low-poly shapes as placeholders for the head, torso and limbs, with dimensions strictly matching the turnaround sheets.
- Joint pivot points in the correct positions, part bounding boxes consistent with the breakdown table.
- The mannequin is the assembly frame and proportion referee for the whole project. Every part is made against it and fitted back onto it for acceptance.
- Keep the mannequin in its own locked collection; hide it after the detailed parts are done, but do not delete it, as it is the reference baseline for rework.

Gate: mannequin front/side/back silhouettes overlaid against the turnaround sheets, proportions and landmarks consistent.

## Stage 5: Model parts one by one

Order from core to outer layers: torso and pelvis → head → limbs → hair → clothing → accessories. Outer parts depend on inner dimensions; reversing the order guarantees rework.

For each part:

- Model against the part turnaround sheets while showing the mannequin and already-finished neighboring parts as locked references, adjusting in the context of the whole instead of working behind closed doors.
- Topology, UV and materials follow the blender-ai-modeling skill's stage gates; joint part loops sit on the crease lines.
- Interfaces strictly follow the breakdown table contract: position, orientation, loop count, radius, overlap allowance. If the contract must change, change the breakdown table first and notify the neighboring parts; do not change it unilaterally.
- For symmetric parts, model one side only and mirror-copy the other; after mirroring, check normal and weight directions.
- One part per round; deliver that part's evidence and stop for confirmation before making the next. Do not make the whole body in one go.

## Stage 6: Per-part assembly acceptance

As soon as each part is finished, fit it back onto the mannequin for acceptance; only make the next part after it passes:

- Multi-angle white-model views compared against the turnaround silhouettes: have proportion, position or volume drifted?
- Interface check: gaps, interpenetration, insufficient or excessive overlap with neighboring parts.
- Wireframe check: interface loops aligned, joint loops on the crease lines.
- Joint parts get an added bend test: when bending the elbow or knee or raising the arm, does the interface separate, collapse or clip through?
- Statistics update: object count and face count against the breakdown table budget.

If acceptance fails, fix the current part; do not carry the problem into the next part. When two parts each pass alone but fail assembled, suspect the interface contract and the proportion source first, rather than continuing to polish the surface.

## Stage 7: Assembly, rigging and delivery

- Assembly means fitting all parts into one scene while keeping part separation, naming and hierarchy clear, not boolean-merging them into one mesh.
- Continuous skin areas (for example, neck and torso) may be welded if their loops align and they do not need separate editing; hair, clothing and accessories stay as independent objects, for easy restyling and physics.
- UVs and textures are done per part, but share the palette and texel density standard; plan a texture atlas when needed, to avoid one small texture per part.
- After bones and weights cover all parts, run the full motion test set: raise arm, bend elbow, bend knee, turn head, twist waist, open mouth, close eyes, plus extreme motions such as turning around and sudden stops to check hair and skirt clipping.
- Final acceptance: finished multi-angle views side by side with the Stage 1 turnaround sheets, silhouette, proportions and colors consistent; attach wireframe views, checkerboard views, motion frames and statistics.

## Common failure quick reference

- **Parts all look good, assembled it looks cobbled together**: no proportion mannequin, or part sheets drawn freehand causing proportion drift. Go back to Stages 1 and 4 and align the proportion source.
- **Interfaces do not match, seam at the neck, wrist separates**: no interface contract. Complete the breakdown table and fix interfaces per contract; do not force-fit with scaling.
- **Hair like a helmet, skirt clipping through legs**: covering parts have no overlap allowance, or were not made in the context of the whole. Show the covered parts, leave enough allowance, then adjust.
- **Left-right asymmetry**: both sides modeled independently. Switch to modeling one side and mirroring the other.
- **More and more objects, impossible to edit**: breakdown granularity out of control. Go back to the breakdown table and merge small structures.
- **Turnaround sheets themselves have inconsistent proportions**: the reference sheet gate was not held. Regenerate the reference sheets first; do not use modeling to accommodate wrong sheets.

## Kickoff prompt for the agent (copy-paste ready for the user)

```text
Please work according to the character-parts-modeling skill and the blender-ai-modeling skill to make me a character 3D model. Never generate the whole character in one shot; advance step by step following the normal modeling workflow, delivering evidence at each step and stopping to wait for my confirmation.

Step one is only Stages 1 and 2: generate the character turnaround reference sheets (front, back, left side, right side; orthographic, same proportions on the same baseline, A-pose, neutral expression, with head-ratio guide lines, body/hair/clothing layered, with a color palette), then write the parts breakdown table (each part's layer, mirroring relationship, dependencies, interface positions and loop counts, overlap allowance, pivot points).
If the landmarks across the four reference views do not align, regenerate the sheets first; do not proceed from wrong sheets.
When done, stop and hand me the reference sheets and breakdown table for confirmation; do not start modeling.

My character requirements are: [write the character description, style and intended use here, or attach reference image notes]
```

## Delivery report template

```text
Character and intended use:
Reference sheet locations and gate conclusions:
Parts breakdown table location:
Per-part status (done / acceptance passed / known issues):
Interface contract change log:
Statistics (object count / vertices / triangles / quad ratio / texture list):
Final comparison acceptance (finished multi-angle views beside the turnaround sheets):
Delivered file list:
```
