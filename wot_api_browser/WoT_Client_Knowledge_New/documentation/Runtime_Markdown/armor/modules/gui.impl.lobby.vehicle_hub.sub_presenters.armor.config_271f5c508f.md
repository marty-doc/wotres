# gui.impl.lobby.vehicle_hub.sub_presenters.armor.config

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Armor and Protection
- **Identifier:** REPL://module/gui.impl.lobby.vehicle_hub.sub_presenters.armor.config
- **Objects:** 3
- **Updated:** 2026-12-02 11:14:06

## Objects

### gui.impl.lobby.vehicle_hub.sub_presenters.armor.config

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/vehicle_hub/sub_presenters/armor/config/__init__.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "CONFIG_PATH", 
    "ResMgr", 
    "absolute_import", 
    "configSchema", 
    "getConfig", 
    "models", 
    "schemas", 
    "section2dict", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Vehicles

### gui.impl.lobby.vehicle_hub.sub_presenters.armor.config.CONFIG_PATH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

gui/armor_inspector.xml

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Resources and Configuration

### gui.impl.lobby.vehicle_hub.sub_presenters.armor.config.getConfig

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Vehicles

## Relationships

- gui.impl.lobby.vehicle_hub.sub_presenters.armor.config - **IMPORTS** -> gui.impl.lobby.vehicle_hub.sub_presenters.armor.config.models (Runtime module namespace reference)
- gui.impl.lobby.vehicle_hub.sub_presenters.armor.config - **IMPORTS** -> ResMgr (Runtime module namespace reference)
- gui.impl.lobby.vehicle_hub.sub_presenters.armor.config - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.vehicle_hub.sub_presenters.armor.config - **IMPORTS** -> section2dict (Runtime module namespace reference)
- gui.impl.lobby.vehicle_hub.sub_presenters.armor.config - **IMPORTS** -> gui.impl.lobby.vehicle_hub.sub_presenters.armor.config.schemas (Runtime module namespace reference)