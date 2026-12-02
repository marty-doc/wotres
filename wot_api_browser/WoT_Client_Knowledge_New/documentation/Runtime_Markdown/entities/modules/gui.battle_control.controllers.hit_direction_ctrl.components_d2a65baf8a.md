# gui.battle_control.controllers.hit_direction_ctrl.components

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/gui.battle_control.controllers.hit_direction_ctrl.components
- **Objects:** 15
- **Updated:** 2026-12-02 11:04:06

## Objects

### gui.battle_control.controllers.hit_direction_ctrl.components

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/battle_control/controllers/hit_direction_ctrl/components.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "BaseHitComponent", 
    "DAMAGE_INDICATOR", 
    "GRAPHICS", 
    "HitDamageComponent", 
    "_VISUAL_DAMAGE_INDICATOR_SETTINGS", 
    "absolute_import", 
    "typing", 
    "weakref"
  ]
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### gui.battle_control.controllers.hit_direction_ctrl.components.BaseHitComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "clear", 
    "invalidateSettings", 
    "pull", 
    "setUI", 
    "setVisible", 
    "ui"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### gui.battle_control.controllers.hit_direction_ctrl.components.BaseHitComponent.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.components.BaseHitComponent"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### gui.battle_control.controllers.hit_direction_ctrl.components.BaseHitComponent.invalidateSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.components.BaseHitComponent"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Resources and Configuration

### gui.battle_control.controllers.hit_direction_ctrl.components.BaseHitComponent.pull

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.components.BaseHitComponent"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### gui.battle_control.controllers.hit_direction_ctrl.components.BaseHitComponent.setUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ui, isVisible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.components.BaseHitComponent"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### gui.battle_control.controllers.hit_direction_ctrl.components.BaseHitComponent.setVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisible)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.components.BaseHitComponent"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### gui.battle_control.controllers.hit_direction_ctrl.components.BaseHitComponent.ui

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.components.BaseHitComponent"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables

### gui.battle_control.controllers.hit_direction_ctrl.components.DAMAGE_INDICATOR

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "ANIMATION", 
    "DAMAGE_VALUE", 
    "DYNAMIC_INDICATOR", 
    "PRESET_ALLIES", 
    "PRESET_CRITS", 
    "TYPE", 
    "VEHICLE_INFO"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** User Interface, Battle Logic, Damage and Destruction, Equipment and Consumables

### gui.battle_control.controllers.hit_direction_ctrl.components.GRAPHICS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 70, 
  "attribute_names": [
    "BORDERLESS_SIZE", 
    "BRIGHTNESS_CORRECTION", 
    "COLOR_BLIND", 
    "COLOR_FILTER_IMAGES", 
    "COLOR_FILTER_INTENSITY", 
    "COLOR_FILTER_SETTING", 
    "COLOR_GRADING_TECHNIQUE", 
    "CONTRAST_CORRECTION", 
    "CUSTOM_AA_MODE", 
    "DECOR_LEVEL", 
    "DRR_AUTOSCALER_ENABLED", 
    "DYNAMIC_FOV_ENABLED", 
    "DYNAMIC_RENDERER", 
    "EFFECTS_QUALITY", 
    "FAR_PLANE", 
    "FLORA_QUALITY", 
    "FOV", 
    "GAMMA_SETTING", 
    "GRAPHICS_QUALITY_HD_SD", 
    "GRAPHICS_QUALITY_HD_SD_HIGH", 
    "GRAPHICS_SETTINGS_LIST", 
    "HAVOK_ENABLED", 
    "HAVOK_QUALITY", 
    "IGB_HARDWARE_ACCELERATION", 
    "INCREASE_EFFECTS_CONTRAST_ENABLED", 
    "INTERFACE_SCALE", 
    "IS_SD_QUALITY", 
    "LIGHTING_QUALITY", 
    "MONITOR", 
    "MOTION_BLUR_QUALITY", 
    "MSAA_QUALITY", 
    "NATIVE_RESOLUTION", 
    "OBJECT_LOD", 
    "POST_PROCESSING_QUALITY", 
    "PRESETS", 
    "QUALITY_PRESET", 
    "REFRESH_RATE", 
    "RENDER_PIPELINE", 
    "RENDER_PIPELINE_QUALITY", 
    "RESOLUTION", 
    "SATURATION_CORRECTON", 
    "SEMITRANSPARENT_LEAVES_ENABLED", 
    "SHADER_DEBUG", 
    "SHADOWS_QUALITY", 
    "SHOW_PREBATTLE_HIGHLIGHTS", 
    "SNIPER_MODE_EFFECTS_QUALITY", 
    "SNIPER_MODE_GRASS_ENABLED", 
    "SNIPER_MODE_SWINGING_ENABLED", 
    "SNIPER_MODE_TERRAIN_TESSELLATION_ENABLED", 
    "SPEEDTREE_QUALITY", 
    "TERRAIN_QUALITY", 
    "TERRAIN_TESSELLATION_ENABLED", 
    "TESSELLATION_SUPPORTED", 
    "TEXTURE_QUALITY", 
    "TRACK_PHYSICS_QUALITY", 
    "TRIPLE_BUFFERED", 
    "VEHICLE_DUST_ENABLED", 
    "VEHICLE_TRACES_ENABLED", 
    "VERTICAL_SYNC", 
    "VIDEO_MODE", 
    "VISIBILITY_TUNNEL", 
    "WATER_QUALITY", 
    "WINDOW_MODE", 
    "WINDOW_SIZE", 
    "getColorSettings", 
    "getCustomColorSettings", 
    "getScreenConstants", 
    "presets"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Graphics and Rendering

### gui.battle_control.controllers.hit_direction_ctrl.components.GRAPHICS.getColorSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.components.GRAPHICS"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Graphics and Rendering

### gui.battle_control.controllers.hit_direction_ctrl.components.GRAPHICS.getCustomColorSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.components.GRAPHICS"
}

**Additional Topics:** User Interface, Battle Logic, Equipment and Consumables, Graphics and Rendering

### gui.battle_control.controllers.hit_direction_ctrl.components.GRAPHICS.getScreenConstants

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.components.GRAPHICS"
}

**Additional Topics:** User Interface

### gui.battle_control.controllers.hit_direction_ctrl.components.HitDamageComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "invalidateSettings"
  ], 
  "bases": [
    "gui.battle_control.controllers.hit_direction_ctrl.components.BaseHitComponent"
  ]
}

**Additional Topics:** User Interface, Battle Logic, Damage and Destruction, Equipment and Consumables

### gui.battle_control.controllers.hit_direction_ctrl.components.HitDamageComponent.invalidateSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.battle_control.controllers.hit_direction_ctrl.components.HitDamageComponent"
}

**Additional Topics:** User Interface, Battle Logic, Damage and Destruction, Equipment and Consumables

## Relationships

- gui.battle_control.controllers.hit_direction_ctrl.components.BaseHitComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.battle_control.controllers.hit_direction_ctrl.components.BaseHitComponent - **DECLARES_PROPERTY** -> gui.battle_control.controllers.hit_direction_ctrl.components.BaseHitComponent.pull (Runtime property descriptor)
- gui.battle_control.controllers.hit_direction_ctrl.components.BaseHitComponent - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.components.BaseHitComponent.clear (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.components.BaseHitComponent - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.components.BaseHitComponent.setUI (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.components.BaseHitComponent - **DECLARES_PROPERTY** -> gui.battle_control.controllers.hit_direction_ctrl.components.BaseHitComponent.ui (Runtime property descriptor)
- gui.battle_control.controllers.hit_direction_ctrl.components.BaseHitComponent - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.components.BaseHitComponent.invalidateSettings (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.components.BaseHitComponent - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.components.BaseHitComponent.setVisible (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.components.DAMAGE_INDICATOR - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.battle_control.controllers.hit_direction_ctrl.components - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.battle_control.controllers.hit_direction_ctrl.components.GRAPHICS - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.battle_control.controllers.hit_direction_ctrl.components.GRAPHICS - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.components.GRAPHICS.getColorSettings (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.components.GRAPHICS - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.components.GRAPHICS.getCustomColorSettings (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.components.GRAPHICS - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.components.GRAPHICS.getScreenConstants (Runtime class dictionary)
- gui.battle_control.controllers.hit_direction_ctrl.components - **IMPORTS** -> weakref (Runtime module namespace reference)
- gui.battle_control.controllers.hit_direction_ctrl.components.HitDamageComponent - **INHERITS** -> gui.battle_control.controllers.hit_direction_ctrl.components.BaseHitComponent (Runtime class __bases__)
- gui.battle_control.controllers.hit_direction_ctrl.components.HitDamageComponent - **DECLARES_METHOD** -> gui.battle_control.controllers.hit_direction_ctrl.components.HitDamageComponent.invalidateSettings (Runtime class dictionary)