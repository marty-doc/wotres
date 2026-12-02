# battleground

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/battleground
- **Objects:** 2
- **Updated:** 2026-12-02 10:57:49

## Objects

### battleground

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/battleground/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "BorderVisual", 
    "absolute_import", 
    "airdrops", 
    "berserker_effect", 
    "bot_drop_object", 
    "component_loading", 
    "components", 
    "getKamikazeEquipmentDescr", 
    "iself_assembler", 
    "kill_cam_visuals", 
    "location_point_manager", 
    "loot_drop_object", 
    "loot_object", 
    "mines_object", 
    "simulated_scene", 
    "simulation_movement_tracker", 
    "vehicles"
  ]
}

**Additional Topics:** Equipment and Consumables

### battleground.getKamikazeEquipmentDescr

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

## Relationships

- battleground - **IMPORTS** -> battleground.simulated_scene (Runtime module namespace reference)
- battleground - **IMPORTS** -> battleground.BorderVisual (Runtime module namespace reference)
- battleground - **IMPORTS** -> battleground.bot_drop_object (Runtime module namespace reference)
- battleground - **IMPORTS** -> battleground.airdrops (Runtime module namespace reference)
- battleground - **IMPORTS** -> battleground.component_loading (Runtime module namespace reference)
- battleground - **IMPORTS** -> battleground.berserker_effect (Runtime module namespace reference)
- battleground - **IMPORTS** -> battleground.location_point_manager (Runtime module namespace reference)
- battleground - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- battleground - **IMPORTS** -> battleground.kill_cam_visuals (Runtime module namespace reference)
- battleground - **IMPORTS** -> battleground.loot_drop_object (Runtime module namespace reference)
- battleground - **IMPORTS** -> battleground.mines_object (Runtime module namespace reference)
- battleground - **IMPORTS** -> battleground.simulation_movement_tracker (Runtime module namespace reference)
- battleground - **IMPORTS** -> battleground.components (Runtime module namespace reference)
- battleground - **IMPORTS** -> battleground.iself_assembler (Runtime module namespace reference)
- battleground - **IMPORTS** -> battleground.loot_object (Runtime module namespace reference)