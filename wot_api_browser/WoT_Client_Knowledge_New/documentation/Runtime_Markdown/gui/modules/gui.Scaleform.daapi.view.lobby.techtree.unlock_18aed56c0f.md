# gui.Scaleform.daapi.view.lobby.techtree.unlock

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.techtree.unlock
- **Objects:** 46
- **Updated:** 2026-12-02 11:02:16

## Objects

### gui.Scaleform.daapi.view.lobby.techtree.unlock

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/techtree/unlock.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "BigWorld", 
    "GUI_ITEM_TYPE", 
    "LOG_DEBUG", 
    "LOG_ERROR", 
    "Processor", 
    "RequestState", 
    "UnlockItemConfirmator", 
    "UnlockItemCtx", 
    "UnlockItemProcessor", 
    "UnlockItemValidator", 
    "UnlockStats", 
    "absolute_import", 
    "backport", 
    "dialogs", 
    "event_dispatcher", 
    "g_clientUpdateManager", 
    "g_techTreeDP", 
    "makeCostCtx", 
    "namedtuple", 
    "proc_plugs", 
    "text_styles"
  ]
}

### gui.Scaleform.daapi.view.lobby.techtree.unlock.GUI_ITEM_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 55, 
  "attribute_names": [
    "ACCOUNT_DOSSIER", 
    "ACHIEVEMENT", 
    "ARTEFACTS", 
    "ATTACHMENT", 
    "ATTACHMENT_TYPES", 
    "BADGE", 
    "BATTLE_ABILITY", 
    "BATTLE_BOOSTER", 
    "CAMOUFLAGE", 
    "CHASSIS", 
    "COMMON", 
    "COMMON_C11NS", 
    "COMMON_C11N_COMPATIBLE_WITH_3D_STYLES", 
    "CREW_BOOKS", 
    "CREW_SKINS", 
    "CUSTOMIZATION", 
    "CUSTOMIZATIONS", 
    "CUSTOMIZATIONS_WITHOUT_STYLE", 
    "DECAL", 
    "DEMOUNT_KIT", 
    "EMBLEM", 
    "ENGINE", 
    "EQUIPMENT", 
    "FUEL_TANK", 
    "GUI", 
    "GUN", 
    "INSCRIPTION", 
    "INSIGNIA", 
    "LOOT_BOX", 
    "MENTORING_LICENSE", 
    "MODIFICATION", 
    "MODULE_MECHANIC", 
    "OPTIONALDEVICE", 
    "OUTFIT", 
    "PAINT", 
    "PERSONAL_NUMBER", 
    "PROJECTION_DECAL", 
    "RADIO", 
    "RECERTIFICATION_FORM", 
    "SEQUENCE", 
    "SHELL", 
    "SKILL", 
    "STAT_TRACKER", 
    "STYLE", 
    "TANKMAN", 
    "TANKMAN_DOSSIER", 
    "TURRET", 
    "VEHICLE", 
    "VEHICLE_COMPONENTS", 
    "VEHICLE_DOSSIER", 
    "VEHICLE_MECHANIC", 
    "VEHICLE_MODULES", 
    "VEH_POST_PROGRESSION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.techtree.unlock.LOG_DEBUG

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.techtree.unlock.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.techtree.unlock.Processor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "PLUGIN_RES_CODE", 
    "_Processor__confirm", 
    "_Processor__validate", 
    "_errorHandler", 
    "_getResCodeHandler", 
    "_lockedVehicleHandler", 
    "_request", 
    "_response", 
    "_successHandler", 
    "addPlugin", 
    "addPlugins", 
    "getPluginsByType", 
    "itemsCache", 
    "request"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.techtree.unlock.Processor._Processor__confirm

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.unlock.Processor"
}

### gui.Scaleform.daapi.view.lobby.techtree.unlock.Processor._Processor__validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.unlock.Processor"
}

### gui.Scaleform.daapi.view.lobby.techtree.unlock.Processor._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.unlock.Processor"
}

### gui.Scaleform.daapi.view.lobby.techtree.unlock.Processor._getResCodeHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, code, baseHandler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.unlock.Processor"
}

### gui.Scaleform.daapi.view.lobby.techtree.unlock.Processor._lockedVehicleHandler

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.unlock.Processor"
}

### gui.Scaleform.daapi.view.lobby.techtree.unlock.Processor._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.unlock.Processor"
}

### gui.Scaleform.daapi.view.lobby.techtree.unlock.Processor._response

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.unlock.Processor"
}

### gui.Scaleform.daapi.view.lobby.techtree.unlock.Processor._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.unlock.Processor"
}

### gui.Scaleform.daapi.view.lobby.techtree.unlock.Processor.addPlugin

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, plugin)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.unlock.Processor"
}

### gui.Scaleform.daapi.view.lobby.techtree.unlock.Processor.addPlugins

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, plugins)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.unlock.Processor"
}

### gui.Scaleform.daapi.view.lobby.techtree.unlock.Processor.getPluginsByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, pluginType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.unlock.Processor"
}

### gui.Scaleform.daapi.view.lobby.techtree.unlock.Processor.request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.unlock.Processor"
}

### gui.Scaleform.daapi.view.lobby.techtree.unlock.RequestState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_RequestState__states", 
    "inProcess", 
    "received", 
    "sent"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.techtree.unlock.RequestState.inProcess

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.unlock.RequestState"
}

### gui.Scaleform.daapi.view.lobby.techtree.unlock.RequestState.received

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.unlock.RequestState"
}

### gui.Scaleform.daapi.view.lobby.techtree.unlock.RequestState.sent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.unlock.RequestState"
}

### gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockItemConfirmator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_UnlockItemConfirmator__destroy", 
    "_UnlockItemConfirmator__onBlueprintsModeChanged", 
    "_makeMeta"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.plugins.DialogAbstractConfirmator"
  ]
}

### gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockItemConfirmator._UnlockItemConfirmator__destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockItemConfirmator"
}

### gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockItemConfirmator._UnlockItemConfirmator__onBlueprintsModeChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockItemConfirmator"
}

### gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockItemConfirmator._makeMeta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockItemConfirmator"
}

### gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockItemCtx

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

UnlockItemCtx(itemCD, itemTypeID, parentCD, unlockIdx)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "itemCD", 
    "itemTypeID", 
    "parentCD", 
    "unlockIdx"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockItemCtx._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockItemCtx"
}

### gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockItemCtx._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new UnlockItemCtx object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockItemCtx"
}

### gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockItemCtx._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new UnlockItemCtx object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockItemCtx"
}

### gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockItemCtx.itemCD

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockItemCtx"
}

### gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockItemCtx.itemTypeID

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockItemCtx"
}

### gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockItemCtx.parentCD

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockItemCtx"
}

### gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockItemCtx.unlockIdx

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockItemCtx"
}

### gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockItemProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_request", 
    "_response"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

### gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockItemProcessor._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockItemProcessor"
}

### gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockItemProcessor._response

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockItemProcessor"
}

### gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockItemValidator

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_validate"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.plugins.SyncValidator"
  ]
}

### gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockItemValidator._validate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockItemValidator"
}

### gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockStats

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "getVehTotalXP", 
    "getVehXP", 
    "isSeqUnlocked", 
    "isUnlocked"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.techtree.settings.UnlockStats"
  ]
}

### gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockStats.getVehTotalXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nodeCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockStats"
}

### gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockStats.getVehXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nodeCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockStats"
}

### gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockStats.isSeqUnlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seq)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockStats"
}

### gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockStats.isUnlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, nodeCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockStats"
}

### gui.Scaleform.daapi.view.lobby.techtree.unlock.g_clientUpdateManager

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_ClientUpdateManager__handlers", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_ClientUpdateManager__removedHandlers", 
      "type": "__builtin__.set"
    }
  ], 
  "class": "gui.ClientUpdateManager._ClientUpdateManager"
}

### gui.Scaleform.daapi.view.lobby.techtree.unlock.makeCostCtx

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehXP, xpCost, xpDiscount)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.techtree.unlock.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockItemProcessor - **INHERITS** -> gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockItemProcessor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockItemProcessor._request (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockItemProcessor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockItemProcessor._response (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockItemCtx - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockItemCtx - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockItemCtx.unlockIdx (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockItemCtx - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockItemCtx.itemTypeID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockItemCtx - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockItemCtx.parentCD (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockItemCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockItemCtx._make (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockItemCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockItemCtx._replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockItemCtx - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockItemCtx._asdict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockItemCtx - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockItemCtx.itemCD (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.techtree.unlock.RequestState - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.techtree.unlock.RequestState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.unlock.RequestState.received (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.unlock.RequestState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.unlock.RequestState.sent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.unlock.RequestState - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.unlock.RequestState.inProcess (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.unlock - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.techtree.unlock - **IMPORTS** -> gui.shared.event_dispatcher (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.techtree.unlock.Processor - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.techtree.unlock.Processor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.unlock.Processor.getPluginsByType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.unlock.Processor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.unlock.Processor._Processor__validate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.unlock.Processor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.unlock.Processor._request (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.unlock.Processor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.unlock.Processor._lockedVehicleHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.unlock.Processor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.unlock.Processor.addPlugin (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.unlock.Processor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.unlock.Processor._successHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.unlock.Processor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.unlock.Processor._errorHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.unlock.Processor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.unlock.Processor.request (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.unlock.Processor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.unlock.Processor.addPlugins (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.unlock.Processor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.unlock.Processor._Processor__confirm (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.unlock.Processor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.unlock.Processor._getResCodeHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.unlock.Processor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.unlock.Processor._response (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.unlock - **IMPORTS** -> gui.Scaleform.daapi.view.dialogs (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockStats - **INHERITS** -> gui.Scaleform.daapi.view.lobby.techtree.settings.UnlockStats (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockStats - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockStats.getVehXP (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockStats - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockStats.getVehTotalXP (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockStats - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockStats.isSeqUnlocked (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockStats - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockStats.isUnlocked (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.unlock.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.techtree.unlock - **IMPORTS** -> gui.shared.gui_items.processors.plugins (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockItemConfirmator - **INHERITS** -> gui.shared.gui_items.processors.plugins.DialogAbstractConfirmator (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockItemConfirmator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockItemConfirmator._UnlockItemConfirmator__destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockItemConfirmator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockItemConfirmator._makeMeta (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockItemConfirmator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockItemConfirmator._UnlockItemConfirmator__onBlueprintsModeChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.unlock - **EXPOSES_RUNTIME_INSTANCE** -> gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.techtree.unlock - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockItemValidator - **INHERITS** -> gui.shared.gui_items.processors.plugins.SyncValidator (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockItemValidator - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.techtree.unlock.UnlockItemValidator._validate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.techtree.unlock - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)