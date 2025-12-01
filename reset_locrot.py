import bpy
import logging

class OBJECT_OT_reset_locrot(bpy.types.Operator):
    bl_idname = "object.reset_locrot"
    bl_label = "Reset Location and Rotation and insert keyframe"
    bl_description = "Reset Location and Transform for active Object. Set Keyframe at Frame 1. Set Active Frame to End."

    @classmethod
    def poll(cls, context):
        return context.active_object is not None

    def execute(self, context):
        try:
            active_obj = context.active_object

            # Set origin to 3D cursor
            bpy.ops.object.origin_set(type='ORIGIN_CURSOR')
            logging.info(f"Set origin of {active_obj.name} to 3D cursor")

            # Convert location to delta transforms
            bpy.ops.object.transforms_to_deltas(mode='LOC')

            # Apply rotation
            bpy.ops.object.transform_apply(location=False, rotation=True, scale=False)

            # Set keyframe at start frame
            context.scene.frame_set(context.scene.frame_start)
            bpy.ops.anim.keyframe_insert_menu(type='BUILTIN_KSI_LocRot')
            logging.info(f"Inserted keyframe at frame {context.scene.frame_start}")

            # Jump to end frame for user to set new position
            context.scene.frame_set(context.scene.frame_end)

            self.report({'INFO'}, f"Reset location and rotation for {active_obj.name}")
            logging.info(f"Location and rotation reset for {active_obj.name}")

            return {'FINISHED'}

        except Exception as e:
            error_msg = f"Failed to reset location/rotation: {e}"
            self.report({'ERROR'}, error_msg)
            logging.error(error_msg)
            return {'CANCELLED'}

