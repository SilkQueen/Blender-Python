bl_info = {
    "name": "Daily Warmup Challenge Generator",
    "author": "Silk",
    "version": (1, 0),
    "blender": (4, 2, 0),
    "location": "View3D > Sidebar > Animation Tab",
    "description": "Gives a daily random animation challenge with a daily lock feature",
    "category": "Animation challenge",
}

import bpy
import random
import datetime

# --- Challenge list ---
challenges = [
    "Animate a cube tripping.",
    "Animate a laugh in 3 poses.",
    "Make a ball bounce with personality.",
    "Character waves at someone across the street.",
    # ... (add all 90+ challenges here) ...
]

# Storage
last_date = None
last_challenge = None

def get_daily_challenge():
    global last_date, last_challenge
    today = datetime.date.today().isoformat()
    if last_date != today:
        last_challenge = random.choice(challenges)
        last_date = today
    return last_challenge

class DAILY_OT_Challenge(bpy.types.Operator):
    bl_idname = "daily.challenge"
    bl_label = "Get Daily Challenge"

    def execute(self, context):
        challenge = get_daily_challenge()
        self.report({'INFO'}, challenge)
        return {'FINISHED'}

class DAILY_PT_ChallengePanel(bpy.types.Panel):
    bl_label = "Daily Warmup Challenge"
    bl_idname = "DAILY_PT_challenge_panel"
    bl_space_type = 'VIEW_3D'
    bl_region_type = 'UI'
    bl_category = "Animation challenge"

    def draw(self, context):
        layout = self.layout
        layout.operator("daily.challenge", text="Get Today's Challenge")
        layout.label(text=get_daily_challenge())

def register():
    bpy.utils.register_class(DAILY_OT_Challenge)
    bpy.utils.register_class(DAILY_PT_ChallengePanel)

def unregister():
    bpy.utils.unregister_class(DAILY_OT_Challenge)
    bpy.utils.unregister_class(DAILY_PT_ChallengePanel)

if __name__ == "__main__":
    register()