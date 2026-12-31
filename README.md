# Blender AI Modeling Skills

[简体中文](README.md) · [English](README.en.md)

让 AI agent 在 Blender 里做**可编辑、可贴图、可动画**的 3D 资产，而不是只能看一帧的泥塑。

两个配套 skill：

## 1. blender-ai-modeling

管每个模型/部件的质量。核心三条底线：

- **结构先于外形**：四边面为主，眼眶、嘴角、关节处要有功能 loop；禁止经纬柱面硬凑人脸、高斯高度场冒充五官。
- **形体、贴图、动画分开编辑**：颜色走 UV 加贴图，不焊死在顶点色上；保留修改器与非破坏结构。
- **多角度、多模式验收**：正/侧/背/俯/仰加线框、白模、棋盘格 UV、动作帧；单张正面渲染图不算完成。

包含路线判定、规格模板、八个阶段门禁、迭代与 token 纪律、验收证据包、翻车速查、启动提示词和交付报告模板。

- Skill 本体：[`skills/blender-ai-modeling/SKILL.md`](skills/blender-ai-modeling/SKILL.md)
- 第一条建模需求示例：[`skills/blender-ai-modeling/first-request.md`](skills/blender-ai-modeling/first-request.md)
- 场景审计脚本：[`skills/blender-ai-modeling/scripts/scene_audit.py`](skills/blender-ai-modeling/scripts/scene_audit.py)，在 Blender 内生成对象数、面数、四边面占比、UV 与顶点色检查的 JSON 报告。

```bash
blender -b your_file.blend --python skills/blender-ai-modeling/scripts/scene_audit.py -- audit.json
```

## 2. character-parts-modeling

管人物建模的顺序。禁止一次性生成整个人物，模拟正常建模流程：

```text
人物三视图设定图 → 部件拆分表 → 每部件三视图 → 整体比例人偶
→ 逐部件建模 → 每完成一个部件就装回整体验收 → 组装交付
```

带接口合同（连接位置、loop 数、重叠余量、枢轴点）和逐部件装配门禁，防止部件单独好看、装起来比例漂移。

- Skill 本体：[`skills/character-parts-modeling/SKILL.md`](skills/character-parts-modeling/SKILL.md)

## 怎么用

把需要的 `SKILL.md` 发给你的 AI agent（ChatGPT、Codex、Claude Code 等），或放进项目目录，再用 skill 末尾的启动提示词开工，填上模型需求和参考图说明。做人物时两个 skill 一起给：character-parts-modeling 管流程，blender-ai-modeling 管每个部件的质量。

## 来源

blender-ai-modeling 由两条 B 站视频的方法论蒸馏而成，规则为原创转述：

- 《纯干货！！同样是AI建模，为什么别人做的超级好看，你做的却依托答辩？》https://www.bilibili.com/video/BV15i2GzFEeC/
- 《GPT 6.3从零建模流萤：从建模到mmd成片(个人AI 3D工作流展示)》https://www.bilibili.com/video/BV1vkUQzLEa3/

character-parts-modeling 为原创流程设计。视频未展示的具体参数不在 skill 中编造，实际项目应实测确定。

## License

MIT
