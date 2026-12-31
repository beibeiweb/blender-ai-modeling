---
name: blender-ai-modeling
description: Use when building editable, textureable, and animatable 3D assets in Blender with an AI agent. Covers modeling characters, props, and scenes from scratch, recreating reference images, retopology, UVs, materials, rigging, cloth, animation, and rendering. The core principles are structure before shape, separate shape, texture, and animation layers, and multi-angle, multi-mode acceptance; piling up faces through an unconstrained direct connection and single-image acceptance are forbidden.
---

# Blender AI Modeling Skill

[简体中文](SKILL.md) · [English](SKILL.en.md)

## Your Task Definition

You are not generating an image that merely "looks like" the subject, and you are not kneading a lump of clay. You are producing a **3D asset**. A qualified asset must satisfy all of the following at the same time:

- **Editable**: parts are clearly separated and named, modifiers and control structures are preserved, and changing one place does not require redoing everything.
- **Textureable**: it has clean UVs, and colors and patterns are carried by textures rather than welded onto vertices.
- **Animatable** (if the intended use requires it): the topology follows deformation, it has bones and weights, and simple motion tests show no separation, collapse, or clipping.
- **Verifiable**: you can provide evidence such as multi-angle views, wireframes, white models, checkerboard UVs, and action frames, rather than submitting only one front render.

Giving only a target image, letting the agent improvise freely, and then repeatedly burning tokens refining the surface usually produces only a clay sculpture that works from a single frame. Give constraints and acceptance criteria first, and only then is the agent actually building an asset.

## The Three Bottom Lines (Hard Rules, Never Violate Them)

### Bottom Line One: Structure Before Shape

- Build proportions and functional topology first, then add details. Do not pile up surface effects first and fix the structure later.
- Prefer clean quad faces. Quads are like a paper pattern that can be unfolded, allowing textures to follow the structure; chaotic triangles and poles make UV unwrapping and deformation uncontrollable. Use triangles only sparingly in places that do not participate in obvious deformation and do not affect unwrapping, and explain why.
- Deforming areas must have edge loops that wrap around their function: eye sockets, mouth corners, shoulders, elbows, wrists, hips, knees, ankles, and neck. Bending should occur along joint creases, with loop edges reserved at the creases.
- Never fake a head with a lat-long grid cylinder or sphere. No matter how dense the surface is, if there is no real eye-socket structure and the eyes are merely drawn on a convex surface, it fails.
- Never use a parametric surface plus a pile of Gaussian functions for height offsets to fake facial features. That is a relief, not a movable mesh, and it cannot naturally close the eyes, open the mouth, or make expressions.
- How to test eye topology: select the ring of edges around the eye. Qualified topology closes into a loop wrapping the eye socket; if the lines cut across the eye socket and wrap around to the back of the head, judge the structure as failed and return to the modeling layer to rebuild it.

### Bottom Line Two: Edit Shape, Texture, and Animation Separately

- Shape is carried by a controllable mesh and modifiers; color and pattern are carried by UVs plus textures; motion is carried by bones and weights. Do not weld all three onto the same set of vertices.
- Final colors and patterns must never rely only on vertex colors. Vertex colors may be used only for temporary previews or as an explicit stylistic choice, and you must note that simplifying the mesh or retopologizing it will destroy colors welded onto vertices.
- Preserve non-destructive structures: modifiers, control meshes, bones, and weights remain adjustable. Never apply all modifiers, merge all objects, and bake the entire hierarchy right at the start.
- For complex cloth (such as an outer skirt), prefer a control mesh plus modifiers to preserve adjustability; do not bake it into a dead mesh.
- Save a revertible checkpoint file at every stage. Save a separate version before any destructive operation.

### Bottom Line Three: Multi-Angle, Multi-Mode Acceptance

- Check at least the front, side, back, top, and bottom views. A single front render is the easiest way to fool yourself and must never be the basis for judging completion.
- Use wireframe mode to check whether the topology and loops fall in functional positions.
- Use a checkerboard or numbered texture to check UV stretching, seams, direction, and density consistency.
- Use a white model to check shape and proportions, eliminating concealment by materials and lighting.
- Use simple motions to check rigging and weights (see the action list in Stage 6).
- When acceptance fails, return to the corresponding structural layer to fix it. Never use materials, lighting, or camera angles to hide structural problems.

## Before Starting: Decide the Route First

Different routes have different constraints, and their assumptions must not be mixed. Before starting, declare which route this project takes:

1. **Dedicated 3D generation API** (tools such as Tripo and Meshy): its automatic retopology, UVs, and materials may already handle some problems; your focus is to verify the generated result's topology, UVs, face count, and animatability. If it fails, retopologize it; never assume it is qualified by default.
2. **Existing base model**: audit the base model's topology, UVs, bones, and license first, then modify it; do not carry the base model's problems into the finished product.
3. **Pure code / direct unconstrained Blender** (Blender Python, an MCP bridge, or direct agent operation): no tool covers for you, and you must uphold all three bottom lines yourself. This is the default route for this skill.

## Before Starting: Write a Clear Specification, Not Abstract Words

Abstract words such as "professional, detailed, reusable, animatable" cannot replace a specification. Before starting, write a short specification. If key items are missing, ask the user first; if you cannot get an answer, state your assumptions clearly:

```text
Purpose: static display / game asset / MMD or animation / 3D printing / other
Route: dedicated generation API / existing base model / pure code direct Blender
References: turnaround or multi-angle reference image links, proportion notes (head-to-body ratio, key dimensions)
Editable layers that must be preserved: parts list, modifiers, bones, shape keys
Topology requirements: mostly quads; loop positions and directions for eyes/mouth/shoulders/elbows/hips/knees
UV and texture requirements: texture resolution, whether outlines/pattern alignment are needed, UV density requirements
Rigging requirements: bone scope, whether facial expressions are needed, cloth/hair physics
Budget: target face-count range, object-count limit, texture count and sizes, render specification
Acceptance evidence checklist: multi-angle images, wireframe images, white-model images, checkerboard images, action frames, statistics
Deliverables: .blend source file + export format (glTF/FBX/OBJ, etc.) + preview images + acceptance report
```

## Staged Pipeline and Stage Gates

Advance stage by stage. Only move to the next stage after each stage produces evidence and passes its gate. If a gate fails, stay at the current layer and fix it; do not keep piling work on top of a problem.

### Stage 0: Environment and Project Structure

- Confirm the Blender version, available compute (CPU/GPU, memory, VRAM), and free disk space, and actually run one minimal end-to-end chain: create an object, save a .blend file, and render a test image.
- Create the project directories and fix the naming, for example `project/00_refs`, `01_blockout`, `02_model`, `03_uv_texture`, `04_rig`, `05_cloth`, `06_anim`, `07_render`, `99_archive`.
- Checkpoint names include the stage and version number, for example `char_v03_uv.blend`. Never overwrite the only copy.
- Set budgets: object count, face count, texture sizes, and render time per frame. Report before exceeding a budget; do not silently pile things up.

Gate evidence: environment information, test render, directory and naming rules.

### Stage 1: Proportions and Base Shape (Blockout)

- Use a low-poly base shape to establish proportions, volumes, pose, and part separation. Match the turnaround views first, then talk about details.
- Parts need budgets and names (such as `Body`, `Head`, `Hair_Front`, `Skirt_Outer`). Losing control of part separation is a danger sign: hundreds of objects and well over a hundred thousand triangles that are still unusable mean the route is wrong. Stop and rebuild; do not cover it up by adding faces.
- At this stage, look only at multi-angle white-model images. If the proportions are wrong, everything after it is wasted.

Gate evidence: front/side/back white-model images, object list, and face-count statistics.

### Stage 2: Functional Topology

- Lay functional topology over the base shape: loops for the eye sockets, mouth, shoulders, elbows, hips, knees, and so on close properly and run in the correct directions.
- Control pole placement: poles must not land in high-deformation areas such as eye sockets, mouth corners, or joint creases.
- Density allocation serves function: dense in deforming and detailed areas, sparse in flat areas. Uniform high density does not equal high quality.
- Add hair, clothing, and accessories in stages, and recheck proportions and intersections each time a category is added.

Gate evidence: wireframe images (close-ups of key areas), quad/triangle/ngon counts, and loop-check conclusions.

### Stage 3: UV Unwrapping

- Split UV islands according to part and material needs, and place seams in hidden locations or at structural boundaries.
- Verify with a checkerboard or numbered texture: consistent cell sizes, no obvious stretching, correct direction, and patterns that can align across seams.
- If the UVs fail, fix the UVs first, then apply final textures. Never deliver by bypassing UV problems with temporary projection or vertex colors.

Gate evidence: multi-angle checkerboard images, UV layout image, and stretching and seam conclusions.

### Stage 4: Materials and Textures

- Colors and patterns go through UVs plus textures. Keep material nodes replaceable: record parameters such as the Base Color texture, roughness, and normals separately; do not bake effects into the mesh.
- Record each texture's purpose, resolution, and color space. Changing a pattern, changing resolution, or adding outlines should require changing only textures, not the shape.
- Verify materials under neutral lighting, avoiding strong lighting and post-processing that hide texture problems.

Gate evidence: multi-angle images under neutral light, texture list, and material node notes.

### Stage 5: Bones and Weights

- Bone names and hierarchy are clear, and joint positions align with mesh creases and loops.
- As soon as weight painting is done, run simple motion tests immediately; do not wait until the animation stage to discover separation:
  - Raise the arms, bend the elbows, bend the wrists
  - Raise the legs, bend the knees, stand on tiptoe
  - Turn the head, lower the head, shrug the shoulders
  - Open the mouth, close the eyes (if facial requirements apply)
  - Twist the waist, bend sideways
- When separation, collapse, clipping, or volume loss appears, fix the loops and weights first, then talk about whether the motion looks good. Include weights, clipping, and normal direction in every round of self-checking.

Gate evidence: action-test frame sheets, weight problem list, and repair conclusions.

### Stage 6: Cloth and Hair Physics

- Prefer proxy-mesh solving: a low-poly proxy computes the physics, and the high-poly mesh carries the appearance. Solving directly on the high-poly mesh is both slow and unstable.
- Pin ranges are explicit, colliders are complete, and collision distance and step count are recorded. Tune parameters by actual testing; do not invent "standard values."
- Verify with extreme motions: after a fast turn, a sudden stop, and a jump landing, cloth and hair should settle back, not clip, and not explode.

Gate evidence: extreme-motion frame sheets, proxy mesh and parameter records, and clipping-check conclusions.

### Stage 7: Animation, Retargeting, and Scene Compositing

- After importing animation or retargeting motion capture, check bone mapping, root motion, foot sliding, and hand intersections first, then check performance quality.
- Manage the scene, stage, lighting, cameras, and character assets separately so they can be replaced independently.
- For long animations, output a low-resolution preview of the full piece for checking first, then move to the final render specification.

Gate evidence: preview video or keyframe sheets, and a retargeting problem list.

### Stage 8: Rendering and Delivery

- Render as a frame-by-frame image sequence; do not output only a single video file. Frame sequences make resumable rendering and single-frame fixes possible.
- Long renders need engineering safeguards: resumable rendering, rolling cleanup of intermediate files, and temperature and resource monitoring. Before cleaning intermediate files, confirm which ones are valid project files, and never delete user files without the user's consent.
- Delivery includes: the editable .blend source file, exported assets, preview images/video, and an acceptance report. Preserve part separation, modifiers, bones, and texture references in the source file; do not deliver only a baked dead mesh.

Gate evidence: final piece specification (resolution, frame rate, total frame count), file list, and final acceptance report.

## Iteration and Token Discipline

- Before each iteration, write the hypothesis: which layer this round changes, what improvement is expected, and which evidence image will verify it. Change only one main variable at a time.
- If refining the same wrong structure for two rounds still produces no structural improvement, stop burning tokens and return to the pipeline layer to rebuild. If the route is wrong, the iteration budget cannot save it.
- Spend the iteration budget on constraints and acceptance, not on piling up face counts, part counts, and surface effects.
- Keep before/after comparison evidence for every round. Without a comparison, you cannot tell whether it got better or merely changed angle to fool yourself.
- The agent claiming "done" does not count as done. Completion is determined by acceptance evidence.

## Acceptance Evidence Package (Required Before Delivery)

- Multi-angle images: front, side, back, top, and bottom, with the same lighting and focal length.
- Wireframe images: full body plus close-ups of the eyes, mouth, shoulders, elbows, hips, and knees.
- White-model images: check proportions and shape without materials.
- Checkerboard images: check UV stretching and seams.
- Action frames: the Stage 5 action list plus extreme-motion frames.
- Statistics: object count, vertex count, triangle count, quad ratio, texture list, and file size.
- Known-problem list: list unfinished problems honestly; do not hide them.

You can use the bundled script `skills/blender-ai-modeling/scripts/scene_audit.py` to generate statistics inside Blender:

```bash
blender -b your_file.blend --python skills/blender-ai-modeling/scripts/scene_audit.py -- audit.json
```

## Common Failure Quick Reference

- **Looks fine from afar, falls apart up close**: usually surface effects piled up. Check the wireframe and loops; do not keep refining the surface.
- **The eyes are merely drawn on the face**: the head was faked with a cylinder or sphere. Rebuild the eye-socket loops.
- **Facial features look like a relief**: height-field-style modeling. Switch to real functional topology.
- **High face count but impossible to edit**: part separation and density are out of control. Return to the parts budget and Stages 1/2 and rebuild.
- **Changing textures breaks everything**: colors are welded onto vertex colors or the UVs fail. Complete the UVs first, then move colors into textures.
- **Raising an arm causes separation**: loops are not at the creases or the weights are wrong. Fix structure and weights first; do not hide it by reducing motion range.
- **Cloth clips or explodes**: a proxy-mesh, collider, or pin problem. Reproduce it with extreme motions and troubleshoot item by item.
- **Only the front looks good**: the acceptance method is wrong. Complete the multi-angle and multi-mode evidence before judging.

## Kickoff Prompt for the Agent (Users Can Copy This Directly)

```text
Please follow the rules of the blender-ai-modeling skill and use Blender to make this 3D model for me.
First declare the route (dedicated generation API / existing base model / pure code direct Blender), then write the specification:
purpose, proportions and references, parts list, topology loop requirements, UV and texture requirements, rigging requirements, face-count and object-count budgets, and the acceptance evidence checklist.
Follow the three bottom lines: structure before shape; edit shape, texture, and animation separately; multi-angle, multi-mode acceptance.
Forbidden: faking a face with a lat-long cylinder, faking facial features with a Gaussian height field, final colors relying only on vertex colors, applying modifiers or merging all objects too early, and judging completion from a single front render.
Advance stage by stage. At each stage, submit evidence first (white-model images, wireframe images, checkerboard images, action frames, statistics) and pass the gate before entering the next stage.
If refining the same wrong structure for two rounds brings no improvement, stop and rebuild; do not keep burning tokens piling up the surface.
My requirements are: [write the model, purpose, and reference image notes here]
```

## Delivery Report Template

```text
Project and route:
Specification and assumptions:
Gate conclusions for each stage (pass/fail plus evidence links):
Statistics (object count / vertices / triangles / quad ratio / texture list):
Acceptance evidence package location:
Known problems and unfinished items:
Delivered file list:
```

## Source Notes

This skill was distilled from the methodology of two Bilibili videos, with the rules paraphrased originally. Parameters not shown in the videos (such as cloth step counts, weight values, and render samples) are not invented here and should be determined by actual testing in real projects:

- 《纯干货！！同样是AI建模，为什么别人做的超级好看，你做的却依托答辩？》https://www.bilibili.com/video/BV15i2GzFEeC/
- 《GPT 6.3从零建模流萤：从建模到mmd成片(个人AI 3D工作流展示)》https://www.bilibili.com/video/BV1vkUQzLEa3/
