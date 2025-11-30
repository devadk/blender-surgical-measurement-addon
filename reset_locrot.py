import bpy
import logging

class OBJECT_OT_reset_locrot(bpy.types.Operator):
    bl_idname = "object.reset_locrot"
    bl_label = "Reset Location and Rotation and insert keyframe"
    bl_description = "Reset Location and Transform for active Object. Set Keyframe at Frame 1. Set Active Frame to End."

    def execute(self, context):
        bpy.ops.object.origin_set(type='ORIGIN_CURSOR')
        logging.info("Origin got set to Median Center.")
        bpy.ops.object.transforms_to_deltas(mode='LOC')
        bpy.ops.object.transform_apply(location=False, rotation=True, scale=False)
        bpy.context.scene.frame_set(bpy.context.scene.frame_start)
        bpy.ops.anim.keyframe_insert_menu(type='BUILTIN_KSI_LocRot')
        bpy.context.scene.frame_set(bpy.context.scene.frame_end)

        print("Location and Rotation reset")
        return {'FINISHED'}

