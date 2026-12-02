# last_stand.gui.prb_control.entities

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/last_stand.gui.prb_control.entities
- **Objects:** 4
- **Updated:** 2026-12-02 11:21:11

## Objects

### last_stand.gui.prb_control.entities

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/last_stand/gui/prb_control/entities/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "absolute_import", 
    "adisp_process", 
    "checkVehicleAbilitiesFull", 
    "pre_queue", 
    "squad", 
    "utils", 
    "vehicleAbilitiesCheck", 
    "vehicles_watcher"
  ]
}

**Additional Topics:** User Interface

### last_stand.gui.prb_control.entities.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Platform and System Integration

### last_stand.gui.prb_control.entities.checkVehicleAbilitiesFull

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

### last_stand.gui.prb_control.entities.vehicleAbilitiesCheck

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Vehicles

## Relationships

- last_stand.gui.prb_control.entities - **IMPORTS** -> last_stand.gui.shared.utils (Runtime module namespace reference)
- last_stand.gui.prb_control.entities - **IMPORTS** -> last_stand.gui.prb_control.entities.pre_queue (Runtime module namespace reference)
- last_stand.gui.prb_control.entities - **IMPORTS** -> last_stand.gui.prb_control.entities.squad (Runtime module namespace reference)
- last_stand.gui.prb_control.entities - **IMPORTS** -> last_stand.gui.prb_control.entities.vehicles_watcher (Runtime module namespace reference)