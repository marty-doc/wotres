# arena_component_system.client_arena_component_assembler

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/arena_component_system.client_arena_component_assembler
- **Objects:** 20
- **Updated:** 2026-12-02 10:57:25

## Objects

### arena_component_system.client_arena_component_assembler

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client_common/arena_component_system/client_arena_component_assembler.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "ClientArenaComponentAssembler", 
    "ClientArenaComponentSystem", 
    "LOG_WARNING", 
    "absolute_import", 
    "createComponentSystem", 
    "destroyComponentSystem", 
    "getDefaultComponents", 
    "viewitems"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### arena_component_system.client_arena_component_assembler.ClientArenaComponentAssembler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_addArenaComponent", 
    "_addArenaComponents", 
    "_assembleBonusCapsComponents", 
    "assembleComponents", 
    "disassembleComponents"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### arena_component_system.client_arena_component_assembler.ClientArenaComponentAssembler._addArenaComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (componentSystem, name, componentClass)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.client_arena_component_assembler.ClientArenaComponentAssembler"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### arena_component_system.client_arena_component_assembler.ClientArenaComponentAssembler._addArenaComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (componentSystem, componentsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.client_arena_component_assembler.ClientArenaComponentAssembler"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### arena_component_system.client_arena_component_assembler.ClientArenaComponentAssembler._assembleBonusCapsComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (componentSystem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.client_arena_component_assembler.ClientArenaComponentAssembler"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### arena_component_system.client_arena_component_assembler.ClientArenaComponentAssembler.assembleComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (componentSystem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.client_arena_component_assembler.ClientArenaComponentAssembler"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### arena_component_system.client_arena_component_assembler.ClientArenaComponentAssembler.disassembleComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (componentSystem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.client_arena_component_assembler.ClientArenaComponentAssembler"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### arena_component_system.client_arena_component_assembler.ClientArenaComponentSystem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_ClientArenaComponentSystem__onFullSyncObjectReceived", 
    "_ClientArenaComponentSystem__onSyncObjectUpdateReceived", 
    "addSyncDataObjectCallback", 
    "destroy", 
    "getSyncDataObjectData", 
    "removeSyncDataObjectCallback", 
    "update"
  ], 
  "bases": [
    "components_base.component_controller.ComponentController"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### arena_component_system.client_arena_component_assembler.ClientArenaComponentSystem._ClientArenaComponentSystem__onFullSyncObjectReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, argStr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.client_arena_component_assembler.ClientArenaComponentSystem"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### arena_component_system.client_arena_component_assembler.ClientArenaComponentSystem._ClientArenaComponentSystem__onSyncObjectUpdateReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, argStr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.client_arena_component_assembler.ClientArenaComponentSystem"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### arena_component_system.client_arena_component_assembler.ClientArenaComponentSystem.addSyncDataObjectCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, syncDataObjectType, key, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.client_arena_component_assembler.ClientArenaComponentSystem"
}

### arena_component_system.client_arena_component_assembler.ClientArenaComponentSystem.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.client_arena_component_assembler.ClientArenaComponentSystem"
}

**Additional Topics:** Battle Logic, Damage and Destruction, Entities and Components, Equipment and Consumables

### arena_component_system.client_arena_component_assembler.ClientArenaComponentSystem.getSyncDataObjectData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, syncDataObjectType, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.client_arena_component_assembler.ClientArenaComponentSystem"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### arena_component_system.client_arena_component_assembler.ClientArenaComponentSystem.removeSyncDataObjectCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, syncDataObjectType, key, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.client_arena_component_assembler.ClientArenaComponentSystem"
}

### arena_component_system.client_arena_component_assembler.ClientArenaComponentSystem.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, updateType, argStr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "arena_component_system.client_arena_component_assembler.ClientArenaComponentSystem"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### arena_component_system.client_arena_component_assembler.LOG_WARNING

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### arena_component_system.client_arena_component_assembler.createComponentSystem

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (arena, bonusType, arenaType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### arena_component_system.client_arena_component_assembler.destroyComponentSystem

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (componentSystem)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Damage and Destruction, Entities and Components, Equipment and Consumables

### arena_component_system.client_arena_component_assembler.getDefaultComponents

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonusType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### arena_component_system.client_arena_component_assembler.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Battle Logic, Entities and Components, Equipment and Consumables

## Relationships

- arena_component_system.client_arena_component_assembler.ClientArenaComponentSystem - **INHERITS** -> components_base.component_controller.ComponentController (Runtime class __bases__)
- arena_component_system.client_arena_component_assembler.ClientArenaComponentSystem - **DECLARES_METHOD** -> arena_component_system.client_arena_component_assembler.ClientArenaComponentSystem.removeSyncDataObjectCallback (Runtime class dictionary)
- arena_component_system.client_arena_component_assembler.ClientArenaComponentSystem - **DECLARES_METHOD** -> arena_component_system.client_arena_component_assembler.ClientArenaComponentSystem._ClientArenaComponentSystem__onSyncObjectUpdateReceived (Runtime class dictionary)
- arena_component_system.client_arena_component_assembler.ClientArenaComponentSystem - **DECLARES_METHOD** -> arena_component_system.client_arena_component_assembler.ClientArenaComponentSystem._ClientArenaComponentSystem__onFullSyncObjectReceived (Runtime class dictionary)
- arena_component_system.client_arena_component_assembler.ClientArenaComponentSystem - **DECLARES_METHOD** -> arena_component_system.client_arena_component_assembler.ClientArenaComponentSystem.update (Runtime class dictionary)
- arena_component_system.client_arena_component_assembler.ClientArenaComponentSystem - **DECLARES_METHOD** -> arena_component_system.client_arena_component_assembler.ClientArenaComponentSystem.getSyncDataObjectData (Runtime class dictionary)
- arena_component_system.client_arena_component_assembler.ClientArenaComponentSystem - **DECLARES_METHOD** -> arena_component_system.client_arena_component_assembler.ClientArenaComponentSystem.addSyncDataObjectCallback (Runtime class dictionary)
- arena_component_system.client_arena_component_assembler.ClientArenaComponentSystem - **DECLARES_METHOD** -> arena_component_system.client_arena_component_assembler.ClientArenaComponentSystem.destroy (Runtime class dictionary)
- arena_component_system.client_arena_component_assembler.ClientArenaComponentAssembler - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- arena_component_system.client_arena_component_assembler.ClientArenaComponentAssembler - **DECLARES_METHOD** -> arena_component_system.client_arena_component_assembler.ClientArenaComponentAssembler.disassembleComponents (Runtime class dictionary)
- arena_component_system.client_arena_component_assembler.ClientArenaComponentAssembler - **DECLARES_METHOD** -> arena_component_system.client_arena_component_assembler.ClientArenaComponentAssembler._addArenaComponent (Runtime class dictionary)
- arena_component_system.client_arena_component_assembler.ClientArenaComponentAssembler - **DECLARES_METHOD** -> arena_component_system.client_arena_component_assembler.ClientArenaComponentAssembler._assembleBonusCapsComponents (Runtime class dictionary)
- arena_component_system.client_arena_component_assembler.ClientArenaComponentAssembler - **DECLARES_METHOD** -> arena_component_system.client_arena_component_assembler.ClientArenaComponentAssembler._addArenaComponents (Runtime class dictionary)
- arena_component_system.client_arena_component_assembler.ClientArenaComponentAssembler - **DECLARES_METHOD** -> arena_component_system.client_arena_component_assembler.ClientArenaComponentAssembler.assembleComponents (Runtime class dictionary)