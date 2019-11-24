import bpy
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
    bl_label = "Minimal Operator"
    bl_description = "Rename Object and Setup Rotation Mode."

    def execute(self, context):
        rename_item ="POST_OP_COPY"
        mat_color = (0, 0.2, 1, 1)

        if bpy.data.is_saved:
            filename = bpy.path.basename(bpy.data.filepath)
            filename = filename[:-6]
        else:
            filename = "Unsaved"

        new_name = rename_item + "_" + filename
        bpy.context.active_object.name = new_name
        #bpy.context.object.active_material.diffuse_color = (0, 0.2, 1, 1)
        #change material for better viewport visibility
        ob = bpy.context.active_object
        # Get material
        mat = bpy.data.materials.get(rename_item)
        if mat is None:
            # create material
            mat = bpy.data.materials.new(name=rename_item)
        # Assign it to object
        mat.diffuse_color =  mat_color
        if ob.data.materials:
            # assign to 1st material slot
            ob.data.materials[0] = mat
        else:
            # no slots
            ob.data.materials.append(mat)

        #Set rotation mode for ICP match
        bpy.context.active_object.rotation_mode = 'QUATERNION'
        return {'FINISHED'}

#Operator for gold standard object
class OBJECT_OT_rename_gold_standard(bpy.types.Operator):
    bl_idname = "object.gold_standard"
    bl_label = "Minimal Operator"
    bl_description = "Rename Object and set color to gold standard."

    def execute(self, context):
        rename_item ="Gold_Standard"
        mat_color = (0.1, 1.0, 0.1, 1)
        #get filename, check for filename
        if bpy.data.is_saved:
            filename = bpy.path.basename(bpy.data.filepath)
            filename = filename[:-6]
        else:
            filename = "Unsaved"
        new_name = rename_item + "_" + filename
        #rename with filename
        bpy.context.active_object.name = new_name

        #change material for better viewport visibility
        ob = bpy.context.active_object
        # Get material
        mat = bpy.data.materials.get(rename_item)
        if mat is None:
            # create material
            mat = bpy.data.materials.new(name=rename_item)
        # Assign it to object
        mat.diffuse_color =  mat_color
        if ob.data.materials:
            # assign to 1st material slot
            ob.data.materials[0] = mat
        else:
            # no slots
            ob.data.materials.append(mat)
        lock_parameters(ob)

        return {'FINISHED'}
        #bpy.context.object.active_material.diffuse_color = (0.1, 1.0, 0.1, 1)

#Operator for Post Op object

class OBJECT_OT_rename_post_op(bpy.types.Operator):
    bl_idname = "object.post_op"
    bl_label = "Minimal Operator"
    bl_description = "Rename Object and set color to Post OP."
    
    def execute(self, context):
        rename_item ="Post_Op"
        mat_color = (1.0, 0.1, 0.1, 1)
        if bpy.data.is_saved:
            filename = bpy.path.basename(bpy.data.filepath)
            filename = filename[:-6]
        else:
            filename = "Unsaved"
        new_name = rename_item + "_" + filename
        bpy.context.active_object.name = new_name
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
        else:
            # no slots
            ob.data.materials.append(mat)
        lock_parameters(ob)
        return {'FINISHED'}