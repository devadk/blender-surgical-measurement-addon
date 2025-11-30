import bpy
import csv
import os
"""
# somewhere in the add-on code

import messagebox

msg = 'Message Text'
bpy.ops.message.messagebox('INVOKE_DEFAULT', message = msg)
"""

"""
class DialogOperator(bpy.types.Operator):
    bl_idname = "object.dialog_operator"
    bl_label = "Simple Dialog Operator"

    my_float: bpy.props.FloatProperty(name="Some Floating Point")
    my_bool: bpy.props.BoolProperty(name="Toggle Option")
    my_string: bpy.props.StringProperty(name="String Value")

    def execute(self, context):
        message = (
            "Popup Values: %f, %d, '%s'" %
            (self.my_float, self.my_bool, self.my_string)
        )
        self.report({'INFO'}, message)
        return {'FINISHED'}

    def invoke(self, context, event):
        wm = context.window_manager
        return wm.invoke_props_dialog(self)


bpy.utils.register_class(DialogOperator)

# Test call.
bpy.ops.object.dialog_operator('INVOKE_DEFAULT')

"""

class OBJECT_OT_csv_reportgen(bpy.types.Operator):
    bl_idname = "object.csv_reportgen"
    bl_label = "Minimal Operator"
    bl_description = "Generate the CSV Output File to save the Rotation and Transform Data."


    
    def execute(self, context):
        #save measured data using a keyframe.
        bpy.ops.anim.keyframe_insert_menu(type='BUILTIN_KSI_LocRot')
        
        #GATHER BLENDER DATA IN LISTS

        #collect Quaternion in Quaternion value list
        quat = bpy.context.active_object.rotation_quaternion
        quatlist = []
        for angle in quat:
            quatlist.append(round(angle,5))
        print("quatlist: "+ str(quatlist))

        #convert Quat into Euler and store Euler values in list
        euler = quat.to_euler('XYZ')
        eulerlist = []
        for angle in euler:
            eulerlist.append(round(angle,5))
        print("eulerlist: "+str(eulerlist))

        #collect location data in location value list
        location = bpy.context.active_object.location
        locatlist = []
        for loc in location:
            locatlist.append(round(loc,5))
        print("locationlist: "+str(locatlist))
        
        nametemp = bpy.context.active_object.name
        eul_headerlist = ["X Axis","Y Axis","Z Axis"]
        quat_headerlist = ["W Axis","X Axis","Y Axis","Z Axis"]

        #Set CSV PATH
        if not os.path.isdir(bpy.path.abspath("//Tabellenauswertung/")):
            os.mkdir(bpy.path.abspath("//Tabellenauswertung/"))
        nametemp = bpy.context.active_object.name
        csvpath =bpy.path.abspath("//Tabellenauswertung/"+str(nametemp))
        #generate CSV
        with open(csvpath+"_transform.csv", "w", newline='') as fp:
            wr = csv.writer(fp, dialect='excel',delimiter=';')
            #Location output
            wr.writerow(eul_headerlist)
            wr.writerow(locatlist)
            fp.close()

        with open(csvpath+"_euler_rotation.csv", "w", newline='') as fp:
            wr = csv.writer(fp, dialect='excel',delimiter=';')
            #Location output
            wr.writerow(eul_headerlist)
            wr.writerow(eulerlist)
            fp.close()

        with open(csvpath+"_quaternion_rotation.csv", "w", newline='') as fp:
            wr = csv.writer(fp, dialect='excel',delimiter=';')
            #Location output
            wr.writerow(quat_headerlist)
            wr.writerow(quatlist)
            fp.close()
            
        print("Created CSV  Files")

        
        nametemp = bpy.context.active_object.name
        screenpath =bpy.path.abspath("//screenshots/"+str(nametemp)+".png")
        try:
            bpy.ops.screen.screenshot(filepath=screenpath, check_existing=True)
            print("screenshot saved under "+str(screenpath))
        except:
            print("could not save screenshot")
        return {'FINISHED'}

class OBJECT_OT_csv_gen_all_reports(bpy.types.Operator):
    bl_idname = "object.csv_all_reports"
    bl_label = "Minimal Operator"
    bl_description = "Generate the CSV Output File to save the Rotation and Transform Data for every object in collection."


    def execute(self,context):
        for object in bpy.context.collection.all_objects:
                #save measured data using a keyframe.
            bpy.ops.anim.keyframe_insert_menu(type='BUILTIN_KSI_LocRot')
            
            #GATHER BLENDER DATA IN LISTS

            #collect Quaternion in Quaternion value list
            quat = object.rotation_quaternion
            quatlist = []
            for angle in quat:
                quatlist.append(round(angle,5))
            print("quatlist: "+ str(quatlist))

            #convert Quat into Euler and store Euler values in list
            euler = quat.to_euler('XYZ')
            eulerlist = []
            for angle in euler:
                eulerlist.append(round(angle,5))
            print("eulerlist: "+str(eulerlist))

            #collect location data in location value list
            location = object.location
            locatlist = []
            for loc in location:
                locatlist.append(round(loc,5))
            print("locationlist: "+str(locatlist))
            
            nametemp = object.name
            eul_headerlist = ["X Axis","Y Axis","Z Axis"]
            quat_headerlist = ["W Axis","X Axis","Y Axis","Z Axis"]

            #Set CSV PATH
            if not os.path.isdir(bpy.path.abspath("//Tabellenauswertung/")):
                os.mkdir(bpy.path.abspath("//Tabellenauswertung/"))
            nametemp = object.name
            csvpath =bpy.path.abspath("//Tabellenauswertung/"+str(nametemp))
            #generate CSV
            with open(csvpath+"_transform.csv", "w", newline='') as fp:
                wr = csv.writer(fp, dialect='excel',delimiter=';')
                #Location output
                wr.writerow(eul_headerlist)
                wr.writerow(locatlist)
                fp.close()

            with open(csvpath+"_euler_rotation.csv", "w", newline='') as fp:
                wr = csv.writer(fp, dialect='excel',delimiter=';')
                #Location output
                wr.writerow(eul_headerlist)
                wr.writerow(eulerlist)
                fp.close()

            with open(csvpath+"_quaternion_rotation.csv", "w", newline='') as fp:
                wr = csv.writer(fp, dialect='excel',delimiter=';')
                #Location output
                wr.writerow(quat_headerlist)
                wr.writerow(quatlist)
                fp.close()
                
            print("Created CSV  Files")
            return {'FINISHED'}

