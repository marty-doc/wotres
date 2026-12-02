# holiday_ops_client_cgf_module

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/holiday_ops_client_cgf_module
- **Objects:** 26
- **Updated:** 2026-12-02 11:19:54

## Objects

### holiday_ops_client_cgf_module

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

holiday_ops/scripts/client/holiday_ops_client_cgf_module.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "AppearanceDelayComponent", 
    "CGF", 
    "GraphicsPreferenceComponent", 
    "HangEffectsOwner", 
    "HolidayOpsModule", 
    "LobbyCustomizableObjectsSystem", 
    "NySlotComponent", 
    "NyToyInfoComponent", 
    "absolute_import", 
    "registerModule"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops_client_cgf_module.AppearanceDelayComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "category", 
    "delay", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicle Customization, Entities and Components, Equipment and Consumables, User Interface

### holiday_ops_client_cgf_module.GraphicsPreferenceComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "category", 
    "editorTitle", 
    "graphicsPreset"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Graphics and Rendering

### holiday_ops_client_cgf_module.HangEffectsOwner

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "category", 
    "editorTitle"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Visual Effects, Equipment and Consumables

### holiday_ops_client_cgf_module.HolidayOpsModule

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "components", 
    "desc", 
    "group", 
    "name", 
    "systems"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 32, 
  "attribute_names": [
    "DelayActivated", 
    "DelayDeactivated", 
    "GunEffectsActivated", 
    "PreferencesActivated", 
    "Reactions", 
    "SlotActivated", 
    "SlotComponentAccess", 
    "SlotDeactivated", 
    "ToyInfoActivated", 
    "ToyInfoHandlerAccess", 
    "_LobbyCustomizableObjectsSystem__clearToys", 
    "_LobbyCustomizableObjectsSystem__isUnderNoEffectNode", 
    "_LobbyCustomizableObjectsSystem__loadToys", 
    "_LobbyCustomizableObjectsSystem__removeToys", 
    "_hoController", 
    "onAppearanceDelayAdded", 
    "onAppearanceDelayRemoved", 
    "onCustomizableSlotAdded", 
    "onCustomizableSlotRemoved", 
    "onGraphicsPreferenceAdded", 
    "onHangEffectsOwnerAdded", 
    "onMappingLoaded", 
    "onMappingUnloaded", 
    "onToyInfoAdded", 
    "update", 
    "updateSlot", 
    "updateSlotHighlight", 
    "updateSlots"
  ], 
  "bases": [
    "CGF.System"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem._LobbyCustomizableObjectsSystem__clearToys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem._LobbyCustomizableObjectsSystem__isUnderNoEffectNode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, go)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, Platform and System Integration, XML and Game Configuration

### holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem._LobbyCustomizableObjectsSystem__loadToys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId, nodeId, toyDesc)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem._LobbyCustomizableObjectsSystem__removeToys

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem.onAppearanceDelayAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, go, delay)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Platform and System Integration, Timers and Scheduling

### holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem.onAppearanceDelayRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, go)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Platform and System Integration, Timers and Scheduling

### holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem.onCustomizableSlotAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotComponent, go)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem.onCustomizableSlotRemoved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotComponent, go)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem.onGraphicsPreferenceAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, go, graphicsPreference)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Graphics and Rendering

### holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem.onHangEffectsOwnerAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, go)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem"
}

**Additional Topics:** Visual Effects, Equipment and Consumables, Platform and System Integration

### holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem.onMappingLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem.onMappingUnloaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem.onToyInfoAdded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, toyInfo, go, toyInfoHandlerAccess)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem.updateSlot

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem.updateSlotHighlight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotId, isEnabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem.updateSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotsInfoList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### holiday_ops_client_cgf_module.NySlotComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "category", 
    "defaultToy", 
    "editorTitle", 
    "hoverEffect", 
    "id", 
    "toyType"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### holiday_ops_client_cgf_module.NyToyInfoComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "category", 
    "editorTitle", 
    "type"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### holiday_ops_client_cgf_module.registerModule

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

## Relationships

- holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem - **INHERITS** -> CGF.System (Runtime class __bases__)
- holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem - **DECLARES_METHOD** -> holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem._LobbyCustomizableObjectsSystem__loadToys (Runtime class dictionary)
- holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem - **DECLARES_METHOD** -> holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem.update (Runtime class dictionary)
- holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem - **DECLARES_METHOD** -> holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem._LobbyCustomizableObjectsSystem__removeToys (Runtime class dictionary)
- holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem - **DECLARES_METHOD** -> holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem._LobbyCustomizableObjectsSystem__clearToys (Runtime class dictionary)
- holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem - **DECLARES_METHOD** -> holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem.onHangEffectsOwnerAdded (Runtime class dictionary)
- holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem - **DECLARES_METHOD** -> holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem.onMappingLoaded (Runtime class dictionary)
- holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem - **DECLARES_METHOD** -> holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem.updateSlots (Runtime class dictionary)
- holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem - **DECLARES_METHOD** -> holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem.onAppearanceDelayAdded (Runtime class dictionary)
- holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem - **DECLARES_METHOD** -> holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem.onCustomizableSlotAdded (Runtime class dictionary)
- holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem - **DECLARES_METHOD** -> holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem.onMappingUnloaded (Runtime class dictionary)
- holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem - **DECLARES_METHOD** -> holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem.updateSlotHighlight (Runtime class dictionary)
- holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem - **DECLARES_METHOD** -> holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem.updateSlot (Runtime class dictionary)
- holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem - **DECLARES_METHOD** -> holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem.onCustomizableSlotRemoved (Runtime class dictionary)
- holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem - **DECLARES_METHOD** -> holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem._LobbyCustomizableObjectsSystem__isUnderNoEffectNode (Runtime class dictionary)
- holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem - **DECLARES_METHOD** -> holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem.onAppearanceDelayRemoved (Runtime class dictionary)
- holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem - **DECLARES_METHOD** -> holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem.onGraphicsPreferenceAdded (Runtime class dictionary)
- holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem - **DECLARES_METHOD** -> holiday_ops_client_cgf_module.LobbyCustomizableObjectsSystem.onToyInfoAdded (Runtime class dictionary)
- holiday_ops_client_cgf_module.GraphicsPreferenceComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops_client_cgf_module.HangEffectsOwner - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops_client_cgf_module.HolidayOpsModule - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops_client_cgf_module.NyToyInfoComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops_client_cgf_module.NySlotComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops_client_cgf_module.AppearanceDelayComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops_client_cgf_module - **IMPORTS** -> CGF (Runtime module namespace reference)