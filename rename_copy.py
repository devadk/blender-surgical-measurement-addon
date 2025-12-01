import bpy
import logging

logger = logging.getLogger(__name__)

# FUNCTION DEFINITIONS

def lock_parameters(act_ob):
    bpy.ops.object.transform_apply(location=True, rotation=True, scale=True)
    act_ob.rotation_mode = 'QUATERNION'
    act_ob.lock_rotations_4d = True
    act_ob.lock_rotation_w = True
    for value in range(0,3):
        act_ob.lock_scale[value] = True
        act_ob.lock_rotation[value] = True
        act_ob.lock_location[value] = True

#OPERATOR DEFINITIONS

#Operator for measuring object

class OBJECT_OT_rename_copy(bpy.types.Operator):
    bl_idname = "object.rename_copy"
    bl_label = "Setup actual Measurement Object"
    bl_description = "Rename Object and Setup Rotation Mode."
    bl_options = {'REGISTER','UNDO'}

    def execute(self, context):
        try:
            rename_item = "MEASURE_OBJ"
            mat_color = (0, 0.2, 1, 1)
            act_ob = context.active_object

            if not act_ob:
                self.report({'ERROR'}, "No active object selected")
                return {'CANCELLED'}

            # Get filename for naming
            if bpy.data.is_saved:
                filename = bpy.path.basename(bpy.data.filepath)
                filename = filename[:-6]
            else:
                filename = "Unsaved"

            # Rename object
            new_name = f"{rename_item}_{filename}"
            act_ob.name = new_name
            logger.info(f"Renamed object to: {new_name}")

            # Create or get material
            mat = bpy.data.materials.get(rename_item)
            if mat is None:
                mat = bpy.data.materials.new(name=rename_item)
                logger.info(f"Created new material: {rename_item}")

            # Set material color
            mat.diffuse_color = mat_color

            # Assign material to object
            if act_ob.type == 'MESH':
                if act_ob.data.materials:
                    act_ob.data.materials[0] = mat
                else:
                    act_ob.data.materials.append(mat)
                logger.info(f"Assigned material to {new_name}")
            else:
                logger.warning(f"Object {new_name} is not a mesh, skipping material assignment")

            # Set rotation mode for ICP matching
            act_ob.rotation_mode = 'QUATERNION'

            self.report({'INFO'}, f"Setup measurement object: {new_name}")
            return {'FINISHED'}

        except Exception as e:
            error_msg = f"Failed to setup measurement object: {e}"
            self.report({'ERROR'}, error_msg)
            logger.error(error_msg)
            return {'CANCELLED'}

#Operator for gold standard object
class OBJECT_OT_rename_gold_standard(bpy.types.Operator):
    bl_idname = "object.gold_standard"
    bl_label = "Setup Gold Standard Object"
    bl_description = "Rename Object and set color to gold standard."
    bl_options = {'REGISTER','UNDO'}
    def execute(self, context):
        rename_item ="Gold_Standard"
        mat_color = (0.1, 1.0, 0.1, 1)
        act_ob = context.active_object

        #get filename, check for filename
        if bpy.data.is_saved:
            filename = bpy.path.basename(bpy.data.filepath)
            filename = filename[:-6]
        else:
            filename = "Unsaved"
        new_name = rename_item + "_" + filename
        #rename with filename
        act_ob.name = new_name

        #change material for better viewport visibility
        # Get material
        mat = bpy.data.materials.get(rename_item)
        if mat is None:
            # create material
            mat = bpy.data.materials.new(name=rename_item)
        # Assign it to object
        mat.diffuse_color =  mat_color
        if act_ob.data.materials:
            # assign to 1st material slot
            act_ob.data.materials[0] = mat
        else:
            # no slots
            act_ob.data.materials.append(mat)
        lock_parameters(act_ob)

        return {'FINISHED'}
        #bpy.context.object.active_material.diffuse_color = (0.1, 1.0, 0.1, 1)

#Operator for Post Op object

class OBJECT_OT_rename_post_op(bpy.types.Operator):
    bl_idname = "object.post_op"
    bl_label = "Setup Post-OP Measurement object"
    bl_description = "Rename Object and set color to Post OP."
    bl_options = {'REGISTER','UNDO'}

    def execute(self, context):
        rename_item ="Post_Op"
        act_ob = context.active_object

        mat_color = (1.0, 0.1, 0.1, 1)
        if bpy.data.is_saved:
            filename = bpy.path.basename(bpy.data.filepath)
            filename = filename[:-6]
        else:
            filename = "Unsaved"
        new_name = rename_item + "_" + filename
        act_ob.name = new_name
        ob = bpy.context.active_object
        # Get material
        mat = bpy.data.materials.get(rename_item)
        if mat is None:
            # create material
            mat = bpy.data.materials.new(name=rename_item)
        # Assign it to object
        mat.diffuse_color = mat_color
        if ob.data.materials:
            # assign to 1st material slot
            ob.data.materials[0] = mat
        elif act_ob.type == 'EMPTY':
            print('empty has no materials')
        else:
            # no slots
            ob.data.materials.append(mat)
        context.active_object.rotation_mode = 'QUATERNION'
        for value in range(0,3):
            context.active_object.lock_scale[value] = True
        return {'FINISHED'}

class OBJECT_OT_lock_parameters(bpy.types.Operator):
    bl_idname = "object.lock_parameters"
    bl_label = "Lock relevant measurement parameters"
    bl_description = "Locks object transform rotation and scale."
    bl_options = {'REGISTER','UNDO'}

    
    @classmethod
    def poll(cls, context):
        return context.object is not None

    def execute(self, context):
        lock_parameters(context.active_object)
        return {'FINISHED'}