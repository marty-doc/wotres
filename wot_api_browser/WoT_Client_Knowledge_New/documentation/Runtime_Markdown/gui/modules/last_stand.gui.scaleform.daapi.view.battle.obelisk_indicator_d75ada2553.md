# last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator
- **Objects:** 26
- **Updated:** 2026-12-02 11:21:22

## Objects

### last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/battle/obelisk_indicator.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "IItemsCache", 
    "LSObeliskIndicator", 
    "LSObeliskInfoComponent", 
    "ObeliskInfoStates", 
    "ObeliskMeta", 
    "absolute_import", 
    "dependency"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.IItemsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.IItemsCache"
}

### last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.IItemsCache"
}

### last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.IItemsCache"
}

### last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.IItemsCache"
}

### last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.IItemsCache"
}

### last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.IItemsCache"
}

### last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.IItemsCache"
}

### last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.LSObeliskIndicator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_LSObeliskIndicator__itemsCache", 
    "_dispose", 
    "_onObeliskObserved", 
    "_onStateChange", 
    "_populate"
  ], 
  "bases": [
    "last_stand.gui.scaleform.daapi.view.meta.ObeliskMeta.ObeliskMeta"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.LSObeliskIndicator._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.LSObeliskIndicator"
}

### last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.LSObeliskIndicator._onObeliskObserved

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, obeliskIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.LSObeliskIndicator"
}

### last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.LSObeliskIndicator._onStateChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.LSObeliskIndicator"
}

### last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.LSObeliskIndicator._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.LSObeliskIndicator"
}

### last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.LSObeliskInfoComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_onAvatarReady", 
    "getInstance", 
    "onDamageReceived", 
    "onDeath", 
    "onDestroy", 
    "set_isPresent", 
    "set_observedObeliskCD"
  ], 
  "bases": [
    "script_component.DynamicScriptComponent.DynamicScriptComponent"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.LSObeliskInfoComponent._onAvatarReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.LSObeliskInfoComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.LSObeliskInfoComponent.getInstance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.LSObeliskInfoComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.LSObeliskInfoComponent.onDamageReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.LSObeliskInfoComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.LSObeliskInfoComponent.onDeath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.LSObeliskInfoComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.LSObeliskInfoComponent.onDestroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.LSObeliskInfoComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.LSObeliskInfoComponent.set_isPresent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.LSObeliskInfoComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.LSObeliskInfoComponent.set_observedObeliskCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.LSObeliskInfoComponent"
}

### last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.ObeliskInfoStates

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "DEATH", 
    "HIDE", 
    "HIT", 
    "SHOW"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.ObeliskMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "as_setNameS", 
    "as_setStateS"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.ObeliskMeta.as_setNameS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.ObeliskMeta"
}

### last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.ObeliskMeta.as_setStateS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.ObeliskMeta"
}

## Relationships

- last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.LSObeliskInfoComponent - **INHERITS** -> script_component.DynamicScriptComponent.DynamicScriptComponent (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.LSObeliskInfoComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.LSObeliskInfoComponent.set_isPresent (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.LSObeliskInfoComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.LSObeliskInfoComponent.getInstance (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.LSObeliskInfoComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.LSObeliskInfoComponent._onAvatarReady (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.LSObeliskInfoComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.LSObeliskInfoComponent.onDeath (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.LSObeliskInfoComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.LSObeliskInfoComponent.onDamageReceived (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.LSObeliskInfoComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.LSObeliskInfoComponent.set_observedObeliskCD (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.LSObeliskInfoComponent - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.LSObeliskInfoComponent.onDestroy (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.ObeliskInfoStates - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.IItemsCache - **DECLARES_PROPERTY** -> last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.IItemsCache.waitForSync (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.IItemsCache - **DECLARES_PROPERTY** -> last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.IItemsCache.items (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.IItemsCache - **DECLARES_PROPERTY** -> last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.IItemsCache - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.IItemsCache.update (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.IItemsCache - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.IItemsCache.fini (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.IItemsCache - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.IItemsCache.init (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.IItemsCache - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.IItemsCache.onDisconnected (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.ObeliskMeta - **INHERITS** -> gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.ObeliskMeta - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.ObeliskMeta.as_setNameS (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.ObeliskMeta - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.ObeliskMeta.as_setStateS (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.LSObeliskIndicator - **INHERITS** -> last_stand.gui.scaleform.daapi.view.meta.ObeliskMeta.ObeliskMeta (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.LSObeliskIndicator - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.LSObeliskIndicator._populate (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.LSObeliskIndicator - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.LSObeliskIndicator._onObeliskObserved (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.LSObeliskIndicator - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.LSObeliskIndicator._onStateChange (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.LSObeliskIndicator - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.battle.obelisk_indicator.LSObeliskIndicator._dispose (Runtime class dictionary)