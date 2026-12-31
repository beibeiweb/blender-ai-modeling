"""Blender scene audit for the blender-ai-modeling skill.

Run inside Blender, for example:
    blender -b your_file.blend --python scripts/scene_audit.py -- audit.json

Writes a JSON report with object counts, mesh statistics, quad/triangle/ngon
counts, UV layers, color attributes, modifiers, armatures and shape keys.
Use it as acceptance evidence. It only reads the scene and never edits it.
"""

import json
import sys

import bmesh
import bpy


def mesh_stats(obj):
    mesh = obj.data
    mesh.calc_loop_triangles()
    quads = sum(1 for p in mesh.polygons if len(p.vertices) == 4)
    tris = sum(1 for p in mesh.polygons if len(p.vertices) == 3)
    ngons = sum(1 for p in mesh.polygons if len(p.vertices) > 4)

    bm = bmesh.new()
    try:
        bm.from_mesh(mesh)
        non_manifold_edges = sum(1 for e in bm.edges if not e.is_manifold)
        loose_verts = sum(1 for v in bm.verts if not v.link_edges)
    finally:
        bm.free()

    return {
        "name": obj.name,
        "vertices": len(mesh.vertices),
        "polygons": len(mesh.polygons),
        "triangles": len(mesh.loop_triangles),
        "quads": quads,
        "triangle_polygons": tris,
        "ngons": ngons,
        "non_manifold_edges": non_manifold_edges,
        "loose_vertices": loose_verts,
        "uv_layers": [layer.name for layer in mesh.uv_layers],
        "color_attributes": [attr.name for attr in mesh.color_attributes],
        "materials": [slot.material.name if slot.material else None
                      for slot in obj.material_slots],
        "modifiers": [{"name": m.name, "type": m.type} for m in obj.modifiers],
        "vertex_groups": [g.name for g in obj.vertex_groups],
        "shape_keys": ([kb.name for kb in mesh.shape_keys.key_blocks]
                       if mesh.shape_keys else []),
        "dimensions": [round(float(d), 4) for d in obj.dimensions],
        "parent": obj.parent.name if obj.parent else None,
        "parent_type": obj.parent_type,
    }


def main():
    argv = sys.argv[sys.argv.index("--") + 1:] if "--" in sys.argv else []
    output_path = argv[0] if argv else "scene_audit.json"

    meshes = [obj for obj in bpy.context.scene.objects if obj.type == "MESH"]
    armatures = [obj for obj in bpy.context.scene.objects
                 if obj.type == "ARMATURE"]
    per_mesh = [mesh_stats(obj) for obj in meshes]

    total_polygons = sum(m["polygons"] for m in per_mesh)
    total_quads = sum(m["quads"] for m in per_mesh)
    report = {
        "blend_file": bpy.data.filepath,
        "blender_version": bpy.app.version_string,
        "object_count": len(bpy.context.scene.objects),
        "mesh_object_count": len(meshes),
        "armature_count": len(armatures),
        "armatures": [obj.name for obj in armatures],
        "total_vertices": sum(m["vertices"] for m in per_mesh),
        "total_polygons": total_polygons,
        "total_triangles": sum(m["triangles"] for m in per_mesh),
        "quad_ratio": (round(total_quads / total_polygons, 4)
                       if total_polygons else None),
        "meshes_without_uv": [m["name"] for m in per_mesh if not m["uv_layers"]],
        "meshes_with_color_attributes": [
            m["name"] for m in per_mesh if m["color_attributes"]],
        "meshes": per_mesh,
    }

    with open(output_path, "w", encoding="utf-8") as fh:
        json.dump(report, fh, ensure_ascii=False, indent=2)
    print("Scene audit written to:", output_path)
    print("Objects:", report["object_count"],
          "Meshes:", report["mesh_object_count"],
          "Triangles:", report["total_triangles"],
          "Quad ratio:", report["quad_ratio"])


if __name__ == "__main__":
    main()
