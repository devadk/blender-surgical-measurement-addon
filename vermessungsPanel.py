import bpy
import mathutils

bl_info = {
"name": "3DVermessung",
"author": "Adrian Kilian",
"version": (0, 0, 201805230001),
"blender": (2, 79, 0),
"location": "View3D > Tools > 3D Vermessung",
"description": "3D Objekte im räumlichen Bezug vermessen.",
"warning": "Noch keine stabile Version",
"wiki_url": "",
"tracker_url": "",
"category": "Object"}




# Top Level Class um grundlegende Dinge für die Panels zu definieren
class VermessungPanel():
    bl_space_type = 'VIEW_3D'
    bl_region_type = 'TOOLS'
    bl_category = '3D Vermessung'

# 1. Panel mit Vorarbeit: Nuke all objects, import von STL, Spawn Hilfslinien (XRay und unselektierbar)
# aktives Objekt umbenennen können, Menge an Meshes anzeigen. -> Set Messobjekt, Referenzobjekt
class NukeObjects(bpy.types.Operator):
    """Removes all unneeded objects"""
    bl_idname = "object.nuke_objects"
    bl_label = "Deletes all objects"
    bl_options = {'REGISTER', 'UNDO'}
    def execute(self, context):
        bpy.ops.object.select_all(action='SELECT')
        for objects in bpy.data.objects:
            bpy.data.objects.remove(objects)
        for meshes in bpy.data.meshes:
           bpy.data.meshes.remove(meshes)
        return {'FINISHED'}

class OrientationPlanes(bpy.types.Operator):
    """Adds big unselectable XRay Planes for OBJ Orientation"""
    bl_idname = "mesh.orientation_planes"
    bl_label = "Add XRay Planes for Orientation"
    bl_options = {'REGISTER', 'UNDO'}
    def execute(self, context):
         bpy.ops.mesh.primitive_plane_add(radius=100)
         XYPlane = bpy.context.active_object
         XYPlane.show_x_ray = True
         XYPlane.name = 'XYOrientationPlane'
         XYPlane.draw_type = 'WIRE'
         XYPlane.hide_select = True
         bpy.ops.mesh.primitive_plane_add(radius=100,rotation=(1.570796,0,0))
         XZPlane = bpy.context.active_object
         XZPlane.show_x_ray = True
         XZPlane.name = 'XZOrientationPlane'
         XZPlane.draw_type = 'WIRE'
         XZPlane.hide_select = True
         bpy.ops.mesh.primitive_plane_add(radius=100,rotation=(0,1.570796,0))
         YZPlane = bpy.context.active_object
         YZPlane.show_x_ray = True
         YZPlane.name = 'YZOrientationPlane'
         YZPlane.draw_type = 'WIRE'
         YZPlane.hide_select = True
         YZPlane.select = False 
         return {'FINISHED'}

class viewButtonl(bpy.types.Operator):
    bl_idname = 'view3d.view_left'
    bl_label = 'Left View'
    bl_options = {'REGISTER', 'UNDO'}
    def execute(self,context):
        bpy.ops.view3d.viewnumpad(type='LEFT')
        return {'FINISHED'}
class viewButtonr(bpy.types.Operator):
    bl_idname = 'view3d.view_right'
    bl_label = 'Right View'
    bl_options = {'REGISTER', 'UNDO'}
    def execute(self,context):
        bpy.ops.view3d.viewnumpad(type='RIGHT')
        return {'FINISHED'}
class viewButtonf(bpy.types.Operator):
    bl_idname = 'view3d.view_front'
    bl_label = 'Front View'
    bl_options = {'REGISTER', 'UNDO'}
    def execute(self,context):
        bpy.ops.view3d.viewnumpad(type='FRONT')
        return {'FINISHED'}
class viewButtont(bpy.types.Operator):
    bl_idname = 'view3d.view_top'
    bl_label = 'View Top'
    bl_options = {'REGISTER', 'UNDO'}
    def execute(self,context):
        bpy.ops.view3d.viewnumpad(type='TOP')
        return {'FINISHED'}

#BEGIN UI ######################################################################

class VermessungsPanel1(VermessungPanel, bpy.types.Panel):
    """Creates a Panel in the scene context of the properties editor"""
    bl_label = "1. Setup & Import"
    bl_idname = "SCENE_TOOLS_Vermessung1"
    bl_space_type = 'VIEW_3D'
    bl_region_type = 'TOOLS'
    #bl_context = "scene"

    def draw(self, context):
        layout = self.layout

        obj = context.object

        row = layout.row()
        row.label(text="Alle default Objekte löschen:")

        row = layout.row()
        row.operator("object.nuke_objects",text="DELETE ALL", icon="RADIO")

        box = layout.box()
        box.label(text="Generate Orientation Planes:")
        box.operator('mesh.orientation_planes',text='OrientationPlanes')

        row = layout.row()
        row.operator('import_mesh.stl',text='Import STL')

class VermessungsPanel2(VermessungPanel, bpy.types.Panel):
    """Creates a Panel in the scene context of the properties editor"""
    bl_label = "2. Benennen und Ausrichten"
    bl_idname = "SCENE_TOOLS_Vermessung2"
    bl_space_type = 'VIEW_3D'
    bl_region_type = 'TOOLS'

    @classmethod
    def poll(cls, context):
        return (context.object is not None)


    def draw(self, context):
        layout = self.layout

        obj = context.object

        row = layout.row()
        row.label(text="1. Objekte korrekt benennen.", icon='BORDER_RECT')

        row = layout.row()
        row.label(text=obj.name + 'ist das aktive Objekt')
        row.operator('view3d.view_selected')
        row = layout.row()
        row.prop(obj, "name")

        box = layout.box()
        box.label(text= str(len(bpy.data.meshes)) +" Meshobjekt(e) in der Scene")



# Spawn Bool Box, Bool Calc and automatic rename

class VermessungsPanel3(VermessungPanel, bpy.types.Panel):
    """Spawn Bool Box, Bool Calc and automatic rename"""
    bl_label = "3. Bool & Messung & Export"
    bl_idname = "SCENE_TOOLS_Vermessung3"
    bl_space_type = 'VIEW_3D'
    bl_region_type = 'TOOLS'

    @classmethod
    def poll(cls, context):
        return (context.object is not None)

    def draw(self, context):
        layout = self.layout
        row = layout.row()
        row.label(text="Boolean Box auf Ziel ausrichten", icon='META_CUBE')
        
        box = layout.box()
        box.operator('view3d.view_persportho')
        row = layout.row()
        row.operator('view3d.view_top')
        row = layout.row()
        row.operator('view3d.view_left')
        row.operator('view3d.view_front')
        row.operator('view3d.view_right')
        row = layout.row()
        row.operator('mesh.primitive_cube_add')

        row = layout.row()
        #row.operator()

# 3. Panel eigentliche Messung mit Origin reset und ICP. Dann Rot und Translate messen und einblenden, auto export mit Knopf


def register():
    bpy.utils.register_class(NukeObjects)
    bpy.utils.register_class(OrientationPlanes)
    bpy.utils.register_class(viewButtonl)
    bpy.utils.register_class(viewButtonr)
    bpy.utils.register_class(viewButtonf)
    bpy.utils.register_class(viewButtont)
    bpy.utils.register_class(VermessungsPanel1)
    bpy.utils.register_class(VermessungsPanel2)
    bpy.utils.register_class(VermessungsPanel3)
def unregister():
    bpy.utils.uregister_class(NukeObjects)
    bpy.utils.unregister_class(viewButtonl)
    bpy.utils.unregister_class(viewButtonr)
    bpy.utils.unregister_class(viewButtonf)
    bpy.utils.unregister_class(viewButtont)
    bpy.utils.unregister_class(OrientationPlanes)
    bpy.utils.unregister_class(VermessungsPanel1)
    bpy.utils.unregister_class(VermessungsPanel2)
    bpy.utils.unregister_class(VermessungsPanel3)

if __name__ == "__main__":
    register()
