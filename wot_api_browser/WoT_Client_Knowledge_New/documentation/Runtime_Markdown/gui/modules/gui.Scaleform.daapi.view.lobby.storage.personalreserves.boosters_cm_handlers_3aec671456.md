# gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers
- **Objects:** 39
- **Updated:** 2026-12-02 11:02:06

## Objects

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/storage/personalreserves/boosters_cm_handlers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "CMLabel", 
    "CM_BUY_COLOR", 
    "ContextMenu", 
    "IGoodiesCache", 
    "PersonalReservesCMHandler", 
    "SequenceIDGenerator", 
    "_ORIGIN", 
    "_SOURCE", 
    "absolute_import", 
    "adisp_process", 
    "dependency", 
    "option", 
    "shared_events", 
    "shop"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.CMLabel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "ACTIVATE", 
    "ADD_TO_COMPARE", 
    "BUY", 
    "BUY_MORE", 
    "CONVERT_BLUEPRINT", 
    "CONVERT_BLUEPRINT_MAX", 
    "DECONSTRUCT", 
    "EXCHANGE", 
    "GO_TO_COLLECTION", 
    "INFORMATION", 
    "NATION_CHANGE", 
    "PREVIEW", 
    "PREVIEW_CUSTOMIZATION", 
    "REMOVE", 
    "RESTORE", 
    "SALE_OPTION", 
    "SELL", 
    "SHOW_BLUEPRINT", 
    "SHOW_IN_HANGAR", 
    "STATS", 
    "UPGRADE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.CM_BUY_COLOR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

13347959

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.ContextMenu

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_generateOptions", 
    "_getOptionCustomData", 
    "_initFlashValues", 
    "_isVisible", 
    "_makeOption"
  ], 
  "bases": [
    "gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.ContextMenu._generateOptions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.ContextMenu"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.ContextMenu._getOptionCustomData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.ContextMenu"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.ContextMenu._initFlashValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.ContextMenu"
}

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.ContextMenu._isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.ContextMenu"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.ContextMenu._makeOption

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, label, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.ContextMenu"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.IGoodiesCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "clear", 
    "fini", 
    "getDemountKit", 
    "getDemountKits", 
    "getDiscount", 
    "getDiscounts", 
    "getGoodie", 
    "getGoodieByID", 
    "getItemByTargetValue", 
    "getMentoringLicense", 
    "getMentoringLicenses", 
    "getRecertificationForm", 
    "getRecertificationForms", 
    "init"
  ], 
  "bases": [
    "skeletons.gui.goodies.IBoostersStateProvider"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.IGoodiesCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.IGoodiesCache"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.IGoodiesCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.IGoodiesCache"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.IGoodiesCache.getDemountKit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.IGoodiesCache"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.IGoodiesCache.getDemountKits

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.IGoodiesCache"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.IGoodiesCache.getDiscount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, discoutID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.IGoodiesCache"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.IGoodiesCache.getDiscounts

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.IGoodiesCache"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.IGoodiesCache.getGoodie

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, goodieID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.IGoodiesCache"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.IGoodiesCache.getGoodieByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, goodieID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.IGoodiesCache"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.IGoodiesCache.getItemByTargetValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, targetValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.IGoodiesCache"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.IGoodiesCache.getMentoringLicense

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.IGoodiesCache"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.IGoodiesCache.getMentoringLicenses

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.IGoodiesCache"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.IGoodiesCache.getRecertificationForm

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.IGoodiesCache"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.IGoodiesCache.getRecertificationForms

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.IGoodiesCache"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.IGoodiesCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.IGoodiesCache"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.PersonalReservesCMHandler

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_PersonalReservesCMHandler__goodiesCache", 
    "_PersonalReservesCMHandler__sqGen", 
    "_getOptionCustomData", 
    "activate", 
    "buy", 
    "showInfo"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.shared.cm_handlers.ContextMenu"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.PersonalReservesCMHandler._getOptionCustomData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.PersonalReservesCMHandler"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.PersonalReservesCMHandler.activate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.PersonalReservesCMHandler"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.PersonalReservesCMHandler.buy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.PersonalReservesCMHandler"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.PersonalReservesCMHandler.showInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.PersonalReservesCMHandler"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.SequenceIDGenerator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "clear", 
    "currSequenceID", 
    "max", 
    "next", 
    "nextSequenceID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.SequenceIDGenerator.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.SequenceIDGenerator"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.SequenceIDGenerator.currSequenceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.SequenceIDGenerator"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.SequenceIDGenerator.max

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.SequenceIDGenerator"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.SequenceIDGenerator.next

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.SequenceIDGenerator"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.SequenceIDGenerator.nextSequenceID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.SequenceIDGenerator"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers._ORIGIN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

storage

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers._SOURCE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

external

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.option

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (order, label)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

## Relationships

- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers - **IMPORTS** -> gui.shop (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.PersonalReservesCMHandler - **INHERITS** -> gui.Scaleform.daapi.view.lobby.shared.cm_handlers.ContextMenu (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.PersonalReservesCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.PersonalReservesCMHandler.showInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.PersonalReservesCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.PersonalReservesCMHandler.activate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.PersonalReservesCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.PersonalReservesCMHandler.buy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.PersonalReservesCMHandler - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.PersonalReservesCMHandler._getOptionCustomData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.ContextMenu - **INHERITS** -> gui.Scaleform.framework.managers.context_menu.AbstractContextMenuHandler (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.ContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.ContextMenu._initFlashValues (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.ContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.ContextMenu._isVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.ContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.ContextMenu._generateOptions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.ContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.ContextMenu._makeOption (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.ContextMenu - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.ContextMenu._getOptionCustomData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.IGoodiesCache - **INHERITS** -> skeletons.gui.goodies.IBoostersStateProvider (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.IGoodiesCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.IGoodiesCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.IGoodiesCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.IGoodiesCache.getDemountKits (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.IGoodiesCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.IGoodiesCache.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.IGoodiesCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.IGoodiesCache.getRecertificationForm (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.IGoodiesCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.IGoodiesCache.getItemByTargetValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.IGoodiesCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.IGoodiesCache.getDiscount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.IGoodiesCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.IGoodiesCache.getDiscounts (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.IGoodiesCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.IGoodiesCache.getDemountKit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.IGoodiesCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.IGoodiesCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.IGoodiesCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.IGoodiesCache.getRecertificationForms (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.IGoodiesCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.IGoodiesCache.getGoodie (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.IGoodiesCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.IGoodiesCache.getMentoringLicenses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.IGoodiesCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.IGoodiesCache.getGoodieByID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.IGoodiesCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.IGoodiesCache.getMentoringLicense (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers - **IMPORTS** -> gui.shared.event_dispatcher (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.SequenceIDGenerator - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.SequenceIDGenerator - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.SequenceIDGenerator.currSequenceID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.SequenceIDGenerator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.SequenceIDGenerator.max (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.SequenceIDGenerator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.SequenceIDGenerator.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.SequenceIDGenerator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.SequenceIDGenerator.next (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.SequenceIDGenerator - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.SequenceIDGenerator.nextSequenceID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.storage.personalreserves.boosters_cm_handlers.CMLabel - **INHERITS** -> __builtin__.object (Runtime class __bases__)