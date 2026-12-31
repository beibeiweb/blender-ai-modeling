# Blender AI Modeling Skills

[简体中文](README.md) · [English](README.en.md)

Skills that make an AI agent build **editable, textureable, animatable** 3D assets in Blender, instead of a clay sculpture that only looks right in one frame.

Two companion skills:

## 1. blender-ai-modeling

Governs the quality of each model or part. Three hard rules:

- **Structure before shape**: quad-dominant topology with functional loops around eyes, mouth and joints; no latitude-longitude spheres faking a head, no Gaussian heightfields faking facial features.
- **Shape, texture and animation edited separately**: color goes through UVs and textures, never welded into vertex colors; modifiers and non-destructive structure stay intact.
- **Multi-angle, multi-mode acceptance**: front/side/back/top/bottom plus wireframe, white model, checkerboard UV and action frames; a single front render never counts as done.

Includes route selection, a spec template, eight stage gates, iteration and token discipline, an acceptance evidence pack, a failure-mode cheat sheet, a kickoff prompt and a delivery report template.

- Skill: [`skills/blender-ai-modeling/SKILL.en.md`](skills/blender-ai-modeling/SKILL.en.md) ([中文](skills/blender-ai-modeling/SKILL.md))
- First modeling request example: [`skills/blender-ai-modeling/first-request.md`](skills/blender-ai-modeling/first-request.md) (Chinese)
- Scene audit script: [`skills/blender-ai-modeling/scripts/scene_audit.py`](skills/blender-ai-modeling/scripts/scene_audit.py) — generates a JSON report inside Blender with object counts, face counts, quad ratio, UV and vertex-color checks.

```bash
blender -b your_file.blend --python skills/blender-ai-modeling/scripts/scene_audit.py -- audit.json
```

## 2. character-parts-modeling

Governs the order of character modeling. Never generate a whole character in one shot; follow the normal modeling workflow:

```text
Character turnaround sheet → parts breakdown table → per-part view sheets
→ master proportion mannequin → model part by part
→ assemble and accept after each part → final assembly
```

Includes interface contracts (connection position, loop counts, overlap allowance, pivot points) and per-part assembly gates, so parts do not look fine alone and drift when assembled.

- Skill: [`skills/character-parts-modeling/SKILL.en.md`](skills/character-parts-modeling/SKILL.en.md) ([中文](skills/character-parts-modeling/SKILL.md))

## How to use

Send the `SKILL.md` (or `SKILL.en.md`) you need to your AI agent (ChatGPT, Codex, Claude Code, etc.), or drop it into your project directory, then start with the kickoff prompt at the end of the skill and fill in your model requirements and reference images. For characters, give both skills together: character-parts-modeling governs the workflow, blender-ai-modeling governs each part's quality.

## Sources

blender-ai-modeling distills the methodology of two Bilibili videos, paraphrased in original wording:

- https://www.bilibili.com/video/BV15i2GzFEeC/
- https://www.bilibili.com/video/BV1vkUQzLEa3/

character-parts-modeling is an original workflow design. Parameters the videos did not show are not invented in the skills; measure them in real projects.

## License

MIT
