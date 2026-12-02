# gui.Scaleform.managers.PopoverManager

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.managers.PopoverManager
- **Objects:** 14
- **Updated:** 2026-12-02 11:03:46

## Objects

### gui.Scaleform.managers.PopoverManager

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/managers/PopoverManager.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "HidePopoverEvent", 
    "LOG_ERROR", 
    "PopoverManager", 
    "PopoverManagerMeta", 
    "SFViewLoadParams", 
    "absolute_import"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.managers.PopoverManager.HidePopoverEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "HIDE_POPOVER", 
    "POPOVER_DESTROYED"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.Scaleform.managers.PopoverManager.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.managers.PopoverManager.PopoverManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_PopoverManager__handlerDestroyPopover", 
    "destroy", 
    "requestHidePopover", 
    "requestShowPopover"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.abstract.PopoverManagerMeta.PopoverManagerMeta"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.managers.PopoverManager.PopoverManager._PopoverManager__handlerDestroyPopover

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.PopoverManager.PopoverManager"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Events and Handlers

### gui.Scaleform.managers.PopoverManager.PopoverManager.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.PopoverManager.PopoverManager"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables

### gui.Scaleform.managers.PopoverManager.PopoverManager.requestHidePopover

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.PopoverManager.PopoverManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Missions and Objectives

### gui.Scaleform.managers.PopoverManager.PopoverManager.requestShowPopover

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, alias, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.PopoverManager.PopoverManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Missions and Objectives

### gui.Scaleform.managers.PopoverManager.PopoverManagerMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "as_onPopoverDestroyS", 
    "requestHidePopover", 
    "requestShowPopover"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.managers.PopoverManager.PopoverManagerMeta.as_onPopoverDestroyS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.PopoverManager.PopoverManagerMeta"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables

### gui.Scaleform.managers.PopoverManager.PopoverManagerMeta.requestHidePopover

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.PopoverManager.PopoverManagerMeta"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Missions and Objectives

### gui.Scaleform.managers.PopoverManager.PopoverManagerMeta.requestShowPopover

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, alias, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.managers.PopoverManager.PopoverManagerMeta"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Missions and Objectives

### gui.Scaleform.managers.PopoverManager.SFViewLoadParams

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "uiImpl", 
    "window"
  ], 
  "bases": [
    "gui.Scaleform.framework.managers.loaders.ViewLoadParams"
  ]
}

### gui.Scaleform.managers.PopoverManager.SFViewLoadParams.uiImpl

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.managers.PopoverManager.SFViewLoadParams"
}

## Relationships

- gui.Scaleform.managers.PopoverManager.HidePopoverEvent - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- gui.Scaleform.managers.PopoverManager.PopoverManager - **INHERITS** -> gui.Scaleform.framework.entities.abstract.PopoverManagerMeta.PopoverManagerMeta (Runtime class __bases__)
- gui.Scaleform.managers.PopoverManager.PopoverManager - **DECLARES_METHOD** -> gui.Scaleform.managers.PopoverManager.PopoverManager.requestHidePopover (Runtime class dictionary)
- gui.Scaleform.managers.PopoverManager.PopoverManager - **DECLARES_METHOD** -> gui.Scaleform.managers.PopoverManager.PopoverManager._PopoverManager__handlerDestroyPopover (Runtime class dictionary)
- gui.Scaleform.managers.PopoverManager.PopoverManager - **DECLARES_METHOD** -> gui.Scaleform.managers.PopoverManager.PopoverManager.requestShowPopover (Runtime class dictionary)
- gui.Scaleform.managers.PopoverManager.PopoverManager - **DECLARES_METHOD** -> gui.Scaleform.managers.PopoverManager.PopoverManager.destroy (Runtime class dictionary)
- gui.Scaleform.managers.PopoverManager.SFViewLoadParams - **INHERITS** -> gui.Scaleform.framework.managers.loaders.ViewLoadParams (Runtime class __bases__)
- gui.Scaleform.managers.PopoverManager.SFViewLoadParams - **DECLARES_PROPERTY** -> gui.Scaleform.managers.PopoverManager.SFViewLoadParams.uiImpl (Runtime property descriptor)
- gui.Scaleform.managers.PopoverManager.PopoverManagerMeta - **INHERITS** -> gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- gui.Scaleform.managers.PopoverManager.PopoverManagerMeta - **DECLARES_METHOD** -> gui.Scaleform.managers.PopoverManager.PopoverManagerMeta.requestHidePopover (Runtime class dictionary)
- gui.Scaleform.managers.PopoverManager.PopoverManagerMeta - **DECLARES_METHOD** -> gui.Scaleform.managers.PopoverManager.PopoverManagerMeta.requestShowPopover (Runtime class dictionary)
- gui.Scaleform.managers.PopoverManager.PopoverManagerMeta - **DECLARES_METHOD** -> gui.Scaleform.managers.PopoverManager.PopoverManagerMeta.as_onPopoverDestroyS (Runtime class dictionary)