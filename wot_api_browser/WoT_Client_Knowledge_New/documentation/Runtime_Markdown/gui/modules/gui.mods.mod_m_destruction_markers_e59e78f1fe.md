# gui.mods.mod_m_destruction_markers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.mods.mod_m_destruction_markers
- **Objects:** 70
- **Updated:** 2026-12-02 11:14:41

## Objects

### gui.mods.mod_m_destruction_markers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/mods/mod_m_destruction_markers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 53, 
  "attribute_names": [
    "AreaDestructibles", 
    "BigWorld", 
    "MARKER_BIT_MASK", 
    "MARKER_DURATION", 
    "MARKER_HEIGHT_OFFSET", 
    "MARKER_STYLE", 
    "MINIMAP_MARKER_CONTAINER", 
    "MINIMAP_MARKER_ENABLED", 
    "MINIMAP_MARKER_SCALE", 
    "MINIMAP_MARKER_TYPE", 
    "Math", 
    "MinimapComponent", 
    "MinimapSettings", 
    "SOUND_ENABLED", 
    "SOUND_EVENT", 
    "SoundGroups", 
    "UPDATE_INTERVAL", 
    "WORLD_MARKER_ENABLED", 
    "_SETTERS", 
    "_as_position", 
    "_cached_minimap_component", 
    "_clear_battle_state", 
    "_create_minimap_marker", 
    "_delete_minimap_marker", 
    "_enabled", 
    "_find_ground_position", 
    "_get_area_marker_controller", 
    "_get_minimap_component", 
    "_inside_minimap_bounds", 
    "_install", 
    "_loop_callback", 
    "_make_setter_wrapper", 
    "_markers", 
    "_next_marker_key", 
    "_on_new_destruction", 
    "_patch_area_destructibles", 
    "_patch_battle_lifecycle", 
    "_play_marker_sound", 
    "_seen_destructions", 
    "_show_chunk_marker", 
    "_start_loop", 
    "_stop_loop", 
    "_tick", 
    "create_world_marker", 
    "delete_all_world_markers", 
    "delete_world_marker", 
    "minimap_utils"
  ]
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Battle Interface and HUD

### gui.mods.mod_m_destruction_markers.MARKER_BIT_MASK

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Battle Interface and HUD

### gui.mods.mod_m_destruction_markers.MARKER_DURATION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

5.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Battle Interface and HUD

### gui.mods.mod_m_destruction_markers.MARKER_HEIGHT_OFFSET

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Battle Interface and HUD

### gui.mods.mod_m_destruction_markers.MARKER_STYLE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

DEFAULT

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Vehicle Customization, Damage and Destruction, Equipment and Consumables, Battle Interface and HUD

### gui.mods.mod_m_destruction_markers.MINIMAP_MARKER_CONTAINER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

EQUIPMENTS

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Interface and HUD, Damage and Destruction, Equipment and Consumables

### gui.mods.mod_m_destruction_markers.MINIMAP_MARKER_ENABLED

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

True

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Battle Interface and HUD, Damage and Destruction, Equipment and Consumables

### gui.mods.mod_m_destruction_markers.MINIMAP_MARKER_SCALE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.7

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Battle Interface and HUD, Damage and Destruction, Equipment and Consumables

### gui.mods.mod_m_destruction_markers.MINIMAP_MARKER_TYPE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

NAVIGATION_POINT_MARKER

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Interface and HUD, Damage and Destruction, Equipment and Consumables

### gui.mods.mod_m_destruction_markers.MinimapComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 35, 
  "attribute_names": [
    "_MinimapComponent__createComponent", 
    "_MinimapComponent__destroyComponent", 
    "_MinimapComponent__logEntryError", 
    "_createFlashComponent", 
    "_dispose", 
    "_getFlashName", 
    "_getMinimapSize", 
    "_getMinimapTexture", 
    "_populate", 
    "_processMinimapSize", 
    "_setupPlugins", 
    "addEntry", 
    "applyNewSize", 
    "canChangeAlpha", 
    "delEntry", 
    "getBoundingBox", 
    "getCellIdFromPosition", 
    "getCellName", 
    "getComponent", 
    "getImagePath", 
    "getMinimapDimensions", 
    "getPlugin", 
    "getPlugins", 
    "hasMinimapGrid", 
    "invoke", 
    "isModalViewShown", 
    "move", 
    "onMinimapClicked", 
    "playSound2D", 
    "sessionProvider", 
    "setActive", 
    "setMatrix"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.MinimapMeta.MinimapMeta", 
    "gui.Scaleform.daapi.view.battle.shared.minimap.component.IMinimapComponent"
  ]
}

**Additional Topics:** Battle Interface and HUD, Damage and Destruction, Entities and Components, Equipment and Consumables

### gui.mods.mod_m_destruction_markers.MinimapComponent._MinimapComponent__createComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaVisitor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_destruction_markers.MinimapComponent"
}

**Additional Topics:** Battle Interface and HUD, Damage and Destruction, Entities and Components, Equipment and Consumables

### gui.mods.mod_m_destruction_markers.MinimapComponent._MinimapComponent__destroyComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_destruction_markers.MinimapComponent"
}

**Additional Topics:** Damage and Destruction, Battle Interface and HUD, Entities and Components, Equipment and Consumables

### gui.mods.mod_m_destruction_markers.MinimapComponent._MinimapComponent__logEntryError

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_destruction_markers.MinimapComponent"
}

**Additional Topics:** Battle Interface and HUD, Damage and Destruction, Entities and Components, Equipment and Consumables

### gui.mods.mod_m_destruction_markers.MinimapComponent._createFlashComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_destruction_markers.MinimapComponent"
}

**Additional Topics:** Battle Interface and HUD

### gui.mods.mod_m_destruction_markers.MinimapComponent._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_destruction_markers.MinimapComponent"
}

**Additional Topics:** Battle Interface and HUD, Damage and Destruction, Entities and Components, Equipment and Consumables

### gui.mods.mod_m_destruction_markers.MinimapComponent._getFlashName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_destruction_markers.MinimapComponent"
}

**Additional Topics:** Battle Interface and HUD

### gui.mods.mod_m_destruction_markers.MinimapComponent._getMinimapSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_destruction_markers.MinimapComponent"
}

**Additional Topics:** Battle Interface and HUD, Damage and Destruction, Entities and Components, Equipment and Consumables

### gui.mods.mod_m_destruction_markers.MinimapComponent._getMinimapTexture

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaVisitor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_destruction_markers.MinimapComponent"
}

**Additional Topics:** Battle Interface and HUD, Damage and Destruction, Entities and Components, Equipment and Consumables

### gui.mods.mod_m_destruction_markers.MinimapComponent._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_destruction_markers.MinimapComponent"
}

**Additional Topics:** Battle Interface and HUD, Damage and Destruction, Entities and Components, Equipment and Consumables

### gui.mods.mod_m_destruction_markers.MinimapComponent._processMinimapSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, minSize, maxSize)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_destruction_markers.MinimapComponent"
}

**Additional Topics:** Battle Interface and HUD, Damage and Destruction, Entities and Components, Equipment and Consumables

### gui.mods.mod_m_destruction_markers.MinimapComponent._setupPlugins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaVisitor)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_destruction_markers.MinimapComponent"
}

**Additional Topics:** Battle Interface and HUD, Damage and Destruction, Entities and Components, Equipment and Consumables

### gui.mods.mod_m_destruction_markers.MinimapComponent.addEntry

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_destruction_markers.MinimapComponent"
}

**Additional Topics:** Battle Interface and HUD, Damage and Destruction, Entities and Components, Equipment and Consumables

### gui.mods.mod_m_destruction_markers.MinimapComponent.applyNewSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sizeIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_destruction_markers.MinimapComponent"
}

**Additional Topics:** Battle Interface and HUD, Damage and Destruction, Entities and Components, Equipment and Consumables

### gui.mods.mod_m_destruction_markers.MinimapComponent.canChangeAlpha

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_destruction_markers.MinimapComponent"
}

**Additional Topics:** Battle Interface and HUD, Damage and Destruction, Entities and Components, Equipment and Consumables

### gui.mods.mod_m_destruction_markers.MinimapComponent.delEntry

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_destruction_markers.MinimapComponent"
}

**Additional Topics:** Battle Interface and HUD, Damage and Destruction, Entities and Components, Equipment and Consumables

### gui.mods.mod_m_destruction_markers.MinimapComponent.getBoundingBox

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_destruction_markers.MinimapComponent"
}

**Additional Topics:** Battle Interface and HUD, Damage and Destruction, Entities and Components, Equipment and Consumables

### gui.mods.mod_m_destruction_markers.MinimapComponent.getCellIdFromPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, position, boundingBox)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_destruction_markers.MinimapComponent"
}

**Additional Topics:** Battle Interface and HUD, Damage and Destruction, Entities and Components, Equipment and Consumables

### gui.mods.mod_m_destruction_markers.MinimapComponent.getCellName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cellId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_destruction_markers.MinimapComponent"
}

**Additional Topics:** Battle Interface and HUD, Damage and Destruction, Entities and Components, Equipment and Consumables

### gui.mods.mod_m_destruction_markers.MinimapComponent.getComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_destruction_markers.MinimapComponent"
}

**Additional Topics:** Battle Interface and HUD, Damage and Destruction, Entities and Components, Equipment and Consumables

### gui.mods.mod_m_destruction_markers.MinimapComponent.getImagePath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, minimapTexture)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_destruction_markers.MinimapComponent"
}

**Additional Topics:** Battle Interface and HUD, Damage and Destruction, Entities and Components, Equipment and Consumables

### gui.mods.mod_m_destruction_markers.MinimapComponent.getMinimapDimensions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_destruction_markers.MinimapComponent"
}

**Additional Topics:** Battle Interface and HUD, Damage and Destruction, Entities and Components, Equipment and Consumables

### gui.mods.mod_m_destruction_markers.MinimapComponent.getPlugin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_destruction_markers.MinimapComponent"
}

**Additional Topics:** Battle Interface and HUD, Damage and Destruction, Entities and Components, Equipment and Consumables

### gui.mods.mod_m_destruction_markers.MinimapComponent.getPlugins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_destruction_markers.MinimapComponent"
}

**Additional Topics:** Battle Interface and HUD, Damage and Destruction, Entities and Components, Equipment and Consumables

### gui.mods.mod_m_destruction_markers.MinimapComponent.hasMinimapGrid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_destruction_markers.MinimapComponent"
}

**Additional Topics:** Battle Interface and HUD, Damage and Destruction, Entities and Components, Equipment and Consumables

### gui.mods.mod_m_destruction_markers.MinimapComponent.invoke

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entryID, *signature)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_destruction_markers.MinimapComponent"
}

**Additional Topics:** Battle Interface and HUD, Damage and Destruction, Entities and Components, Equipment and Consumables

### gui.mods.mod_m_destruction_markers.MinimapComponent.isModalViewShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_destruction_markers.MinimapComponent"
}

**Additional Topics:** Battle Interface and HUD

### gui.mods.mod_m_destruction_markers.MinimapComponent.move

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entryID, container)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_destruction_markers.MinimapComponent"
}

**Additional Topics:** Battle Interface and HUD, Damage and Destruction, Entities and Components, Equipment and Consumables

### gui.mods.mod_m_destruction_markers.MinimapComponent.onMinimapClicked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, x, y, buttonIdx, mapScaleIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_destruction_markers.MinimapComponent"
}

**Additional Topics:** Battle Interface and HUD, Damage and Destruction, Entities and Components, Equipment and Consumables

### gui.mods.mod_m_destruction_markers.MinimapComponent.playSound2D

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, soundID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_destruction_markers.MinimapComponent"
}

**Additional Topics:** Battle Interface and HUD, Sound and Audio, Damage and Destruction, Entities and Components

### gui.mods.mod_m_destruction_markers.MinimapComponent.setActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entryID, active)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_destruction_markers.MinimapComponent"
}

**Additional Topics:** Battle Interface and HUD, Damage and Destruction, Entities and Components, Equipment and Consumables

### gui.mods.mod_m_destruction_markers.MinimapComponent.setMatrix

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entryID, matrix)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.mods.mod_m_destruction_markers.MinimapComponent"
}

**Additional Topics:** Battle Interface and HUD, Damage and Destruction, Entities and Components, Equipment and Consumables

### gui.mods.mod_m_destruction_markers.SOUND_ENABLED

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

True

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Sound and Audio, Damage and Destruction, Equipment and Consumables, Battle Interface and HUD

### gui.mods.mod_m_destruction_markers.SOUND_EVENT

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

be_replenishment_full

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Sound and Audio, Damage and Destruction, Equipment and Consumables, Events and Handlers

### gui.mods.mod_m_destruction_markers.UPDATE_INTERVAL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.2

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Battle Interface and HUD

### gui.mods.mod_m_destruction_markers.WORLD_MARKER_ENABLED

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

True

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Battle Interface and HUD

### gui.mods.mod_m_destruction_markers._as_position

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (position)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Battle Interface and HUD

### gui.mods.mod_m_destruction_markers._cached_minimap_component

- Type: constant
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.NoneType"
}

**Additional Topics:** Battle Interface and HUD, Damage and Destruction, Entities and Components, Equipment and Consumables

### gui.mods.mod_m_destruction_markers._clear_battle_state

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, Battle Interface and HUD

### gui.mods.mod_m_destruction_markers._create_minimap_marker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (position, duration)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Interface and HUD, Damage and Destruction, Equipment and Consumables

### gui.mods.mod_m_destruction_markers._delete_minimap_marker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (minimap, handle)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Interface and HUD, Damage and Destruction, Equipment and Consumables

### gui.mods.mod_m_destruction_markers._enabled

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Battle Interface and HUD

### gui.mods.mod_m_destruction_markers._find_ground_position

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (space_id, world_position)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Battle Interface and HUD

### gui.mods.mod_m_destruction_markers._get_area_marker_controller

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables, Battle Interface and HUD

### gui.mods.mod_m_destruction_markers._get_minimap_component

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Interface and HUD, Damage and Destruction, Entities and Components, Equipment and Consumables

### gui.mods.mod_m_destruction_markers._inside_minimap_bounds

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (minimap, position)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Interface and HUD, Damage and Destruction, Equipment and Consumables

### gui.mods.mod_m_destruction_markers._install

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Battle Interface and HUD

### gui.mods.mod_m_destruction_markers._loop_callback

- Type: constant
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.NoneType"
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, Equipment and Consumables, Events and Handlers

### gui.mods.mod_m_destruction_markers._make_setter_wrapper

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (original, previous_attr, method_name)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Battle Interface and HUD

### gui.mods.mod_m_destruction_markers._next_marker_key

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Battle Interface and HUD

### gui.mods.mod_m_destruction_markers._on_new_destruction

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (entity, previous_attr, method_name, original, args, kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Battle Interface and HUD

### gui.mods.mod_m_destruction_markers._patch_area_destructibles

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Battle Interface and HUD

### gui.mods.mod_m_destruction_markers._patch_battle_lifecycle

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Damage and Destruction, Equipment and Consumables, Battle Interface and HUD

### gui.mods.mod_m_destruction_markers._play_marker_sound

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Sound and Audio, Damage and Destruction, Equipment and Consumables, Battle Interface and HUD

### gui.mods.mod_m_destruction_markers._show_chunk_marker

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Battle Interface and HUD

### gui.mods.mod_m_destruction_markers._start_loop

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Battle Interface and HUD

### gui.mods.mod_m_destruction_markers._stop_loop

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Battle Interface and HUD

### gui.mods.mod_m_destruction_markers._tick

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Battle Interface and HUD, Timers and Scheduling

### gui.mods.mod_m_destruction_markers.create_world_marker

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Battle Interface and HUD

### gui.mods.mod_m_destruction_markers.delete_all_world_markers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Battle Interface and HUD

### gui.mods.mod_m_destruction_markers.delete_world_marker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (marker_key)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Battle Interface and HUD

## Relationships

- gui.mods.mod_m_destruction_markers - **IMPORTS** -> AreaDestructibles (Runtime module namespace reference)
- gui.mods.mod_m_destruction_markers - **IMPORTS** -> gui.battle_control.minimap_utils (Runtime module namespace reference)
- gui.mods.mod_m_destruction_markers - **IMPORTS** -> Math (Runtime module namespace reference)
- gui.mods.mod_m_destruction_markers.MinimapComponent - **INHERITS** -> gui.Scaleform.daapi.view.meta.MinimapMeta.MinimapMeta (Runtime class __bases__)
- gui.mods.mod_m_destruction_markers.MinimapComponent - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.minimap.component.IMinimapComponent (Runtime class __bases__)
- gui.mods.mod_m_destruction_markers.MinimapComponent - **DECLARES_METHOD** -> gui.mods.mod_m_destruction_markers.MinimapComponent.delEntry (Runtime class dictionary)
- gui.mods.mod_m_destruction_markers.MinimapComponent - **DECLARES_METHOD** -> gui.mods.mod_m_destruction_markers.MinimapComponent.setMatrix (Runtime class dictionary)
- gui.mods.mod_m_destruction_markers.MinimapComponent - **DECLARES_METHOD** -> gui.mods.mod_m_destruction_markers.MinimapComponent.move (Runtime class dictionary)
- gui.mods.mod_m_destruction_markers.MinimapComponent - **DECLARES_METHOD** -> gui.mods.mod_m_destruction_markers.MinimapComponent._populate (Runtime class dictionary)
- gui.mods.mod_m_destruction_markers.MinimapComponent - **DECLARES_METHOD** -> gui.mods.mod_m_destruction_markers.MinimapComponent._getMinimapSize (Runtime class dictionary)
- gui.mods.mod_m_destruction_markers.MinimapComponent - **DECLARES_METHOD** -> gui.mods.mod_m_destruction_markers.MinimapComponent.addEntry (Runtime class dictionary)
- gui.mods.mod_m_destruction_markers.MinimapComponent - **DECLARES_METHOD** -> gui.mods.mod_m_destruction_markers.MinimapComponent.canChangeAlpha (Runtime class dictionary)
- gui.mods.mod_m_destruction_markers.MinimapComponent - **DECLARES_METHOD** -> gui.mods.mod_m_destruction_markers.MinimapComponent.getImagePath (Runtime class dictionary)
- gui.mods.mod_m_destruction_markers.MinimapComponent - **DECLARES_METHOD** -> gui.mods.mod_m_destruction_markers.MinimapComponent.isModalViewShown (Runtime class dictionary)
- gui.mods.mod_m_destruction_markers.MinimapComponent - **DECLARES_METHOD** -> gui.mods.mod_m_destruction_markers.MinimapComponent.playSound2D (Runtime class dictionary)
- gui.mods.mod_m_destruction_markers.MinimapComponent - **DECLARES_METHOD** -> gui.mods.mod_m_destruction_markers.MinimapComponent.getCellIdFromPosition (Runtime class dictionary)
- gui.mods.mod_m_destruction_markers.MinimapComponent - **DECLARES_METHOD** -> gui.mods.mod_m_destruction_markers.MinimapComponent.getComponent (Runtime class dictionary)
- gui.mods.mod_m_destruction_markers.MinimapComponent - **DECLARES_METHOD** -> gui.mods.mod_m_destruction_markers.MinimapComponent.setActive (Runtime class dictionary)
- gui.mods.mod_m_destruction_markers.MinimapComponent - **DECLARES_METHOD** -> gui.mods.mod_m_destruction_markers.MinimapComponent.getBoundingBox (Runtime class dictionary)
- gui.mods.mod_m_destruction_markers.MinimapComponent - **DECLARES_METHOD** -> gui.mods.mod_m_destruction_markers.MinimapComponent._processMinimapSize (Runtime class dictionary)
- gui.mods.mod_m_destruction_markers.MinimapComponent - **DECLARES_METHOD** -> gui.mods.mod_m_destruction_markers.MinimapComponent.invoke (Runtime class dictionary)
- gui.mods.mod_m_destruction_markers.MinimapComponent - **DECLARES_METHOD** -> gui.mods.mod_m_destruction_markers.MinimapComponent._setupPlugins (Runtime class dictionary)
- gui.mods.mod_m_destruction_markers.MinimapComponent - **DECLARES_METHOD** -> gui.mods.mod_m_destruction_markers.MinimapComponent._MinimapComponent__destroyComponent (Runtime class dictionary)
- gui.mods.mod_m_destruction_markers.MinimapComponent - **DECLARES_METHOD** -> gui.mods.mod_m_destruction_markers.MinimapComponent.getPlugin (Runtime class dictionary)
- gui.mods.mod_m_destruction_markers.MinimapComponent - **DECLARES_METHOD** -> gui.mods.mod_m_destruction_markers.MinimapComponent._dispose (Runtime class dictionary)
- gui.mods.mod_m_destruction_markers.MinimapComponent - **DECLARES_METHOD** -> gui.mods.mod_m_destruction_markers.MinimapComponent.applyNewSize (Runtime class dictionary)
- gui.mods.mod_m_destruction_markers.MinimapComponent - **DECLARES_METHOD** -> gui.mods.mod_m_destruction_markers.MinimapComponent._createFlashComponent (Runtime class dictionary)
- gui.mods.mod_m_destruction_markers.MinimapComponent - **DECLARES_METHOD** -> gui.mods.mod_m_destruction_markers.MinimapComponent._getMinimapTexture (Runtime class dictionary)
- gui.mods.mod_m_destruction_markers.MinimapComponent - **DECLARES_METHOD** -> gui.mods.mod_m_destruction_markers.MinimapComponent.hasMinimapGrid (Runtime class dictionary)
- gui.mods.mod_m_destruction_markers.MinimapComponent - **DECLARES_METHOD** -> gui.mods.mod_m_destruction_markers.MinimapComponent._MinimapComponent__logEntryError (Runtime class dictionary)
- gui.mods.mod_m_destruction_markers.MinimapComponent - **DECLARES_METHOD** -> gui.mods.mod_m_destruction_markers.MinimapComponent.onMinimapClicked (Runtime class dictionary)
- gui.mods.mod_m_destruction_markers.MinimapComponent - **DECLARES_METHOD** -> gui.mods.mod_m_destruction_markers.MinimapComponent._MinimapComponent__createComponent (Runtime class dictionary)
- gui.mods.mod_m_destruction_markers.MinimapComponent - **DECLARES_METHOD** -> gui.mods.mod_m_destruction_markers.MinimapComponent.getPlugins (Runtime class dictionary)
- gui.mods.mod_m_destruction_markers.MinimapComponent - **DECLARES_METHOD** -> gui.mods.mod_m_destruction_markers.MinimapComponent._getFlashName (Runtime class dictionary)
- gui.mods.mod_m_destruction_markers.MinimapComponent - **DECLARES_METHOD** -> gui.mods.mod_m_destruction_markers.MinimapComponent.getCellName (Runtime class dictionary)
- gui.mods.mod_m_destruction_markers.MinimapComponent - **DECLARES_METHOD** -> gui.mods.mod_m_destruction_markers.MinimapComponent.getMinimapDimensions (Runtime class dictionary)
- gui.mods.mod_m_destruction_markers - **IMPORTS** -> SoundGroups (Runtime module namespace reference)
- gui.mods.mod_m_destruction_markers - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.mods.mod_m_destruction_markers - **IMPORTS** -> gui.Scaleform.daapi.view.battle.shared.minimap.settings (Runtime module namespace reference)