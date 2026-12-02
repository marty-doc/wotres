# gui.Scaleform.daapi.view.lobby.referral_program.referral_program_helpers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.referral_program.referral_program_helpers
- **Objects:** 15
- **Updated:** 2026-12-02 11:01:52

## Objects

### gui.Scaleform.daapi.view.lobby.referral_program.referral_program_helpers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/referral_program/referral_program_helpers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "GUI_SETTINGS", 
    "IItemsCache", 
    "RECRUITER_SPA_ID_ATTR", 
    "_getUrl", 
    "absolute_import", 
    "dependency", 
    "getObtainVehicleURL", 
    "getReferralProgramURL", 
    "isCurrentUserRecruit"
  ]
}

### gui.Scaleform.daapi.view.lobby.referral_program.referral_program_helpers.GUI_SETTINGS

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_GuiSettings__settings", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "gui.GuiSettings.GuiSettings"
}

### gui.Scaleform.daapi.view.lobby.referral_program.referral_program_helpers.IItemsCache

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

### gui.Scaleform.daapi.view.lobby.referral_program.referral_program_helpers.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.referral_program.referral_program_helpers.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.referral_program.referral_program_helpers.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.referral_program.referral_program_helpers.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.referral_program.referral_program_helpers.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.referral_program.referral_program_helpers.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.referral_program.referral_program_helpers.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.referral_program.referral_program_helpers.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.referral_program.referral_program_helpers.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.referral_program.referral_program_helpers.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.referral_program.referral_program_helpers.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.referral_program.referral_program_helpers.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.referral_program.referral_program_helpers.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.referral_program.referral_program_helpers.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.referral_program.referral_program_helpers.RECRUITER_SPA_ID_ATTR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

/wot/game/ref/recruiterSpaId

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.referral_program.referral_program_helpers._getUrl

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (urlName=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.referral_program.referral_program_helpers.getObtainVehicleURL

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.referral_program.referral_program_helpers.getReferralProgramURL

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.referral_program.referral_program_helpers.isCurrentUserRecruit

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.lobby.referral_program.referral_program_helpers - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.referral_program.referral_program_helpers.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.referral_program.referral_program_helpers.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.referral_program.referral_program_helpers.IItemsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.referral_program.referral_program_helpers.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.referral_program.referral_program_helpers.IItemsCache.items (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.referral_program.referral_program_helpers.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.referral_program.referral_program_helpers.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.referral_program.referral_program_helpers.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.referral_program.referral_program_helpers.IItemsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.referral_program.referral_program_helpers.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.referral_program.referral_program_helpers.IItemsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.referral_program.referral_program_helpers.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.referral_program.referral_program_helpers.IItemsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.referral_program.referral_program_helpers.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.referral_program.referral_program_helpers.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.referral_program.referral_program_helpers - **EXPOSES_RUNTIME_INSTANCE** -> gui.GuiSettings.GuiSettings (Instance found in module global namespace)