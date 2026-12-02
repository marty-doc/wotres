# gui.shared.utils.requesters.DossierRequester

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/gui.shared.utils.requesters.DossierRequester
- **Objects:** 53
- **Updated:** 2026-12-02 11:17:25

## Objects

### gui.shared.utils.requesters.DossierRequester

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/utils/requesters/DossierRequester.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "AbstractSyncDataRequester", 
    "AccountCommands", 
    "BigWorld", 
    "DossierRequester", 
    "IDossierRequester", 
    "LOG_ERROR", 
    "RequestProcessor", 
    "UserDossier", 
    "absolute_import", 
    "adisp_async", 
    "code2str", 
    "constants", 
    "dossiers2", 
    "iteritems", 
    "partial", 
    "time", 
    "viewitems"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.DossierRequester.AbstractSyncDataRequester

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_getDefaultDataValue", 
    "_preprocessValidData", 
    "getCacheValue", 
    "getCacheValueByPath"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.AbstractRequester"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.DossierRequester.AbstractSyncDataRequester._getDefaultDataValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.DossierRequester.AbstractSyncDataRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.DossierRequester.AbstractSyncDataRequester._preprocessValidData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.DossierRequester.AbstractSyncDataRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.utils.requesters.DossierRequester.AbstractSyncDataRequester.getCacheValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.DossierRequester.AbstractSyncDataRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.DossierRequester.AbstractSyncDataRequester.getCacheValueByPath

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.DossierRequester.AbstractSyncDataRequester"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Missions and Objectives

### gui.shared.utils.requesters.DossierRequester.DossierRequester

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_requestCache", 
    "closeUserDossier", 
    "getUserDossierRequester", 
    "getVehDossiersIterator", 
    "getVehicleDossier", 
    "onCenterIsLongDisconnected"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.AbstractSyncDataRequester", 
    "skeletons.gui.shared.utils.requesters.IDossierRequester"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.DossierRequester.DossierRequester._requestCache

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.DossierRequester.DossierRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.DossierRequester.DossierRequester.closeUserDossier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, databaseID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.DossierRequester.DossierRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.DossierRequester.DossierRequester.getUserDossierRequester

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, databaseID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.DossierRequester.DossierRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.DossierRequester.DossierRequester.getVehDossiersIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.DossierRequester.DossierRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.DossierRequester.DossierRequester.getVehicleDossier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehTypeCompDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.DossierRequester.DossierRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.DossierRequester.DossierRequester.onCenterIsLongDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isLongDisconnected)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.DossierRequester.DossierRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.DossierRequester.IDossierRequester

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "closeUserDossier", 
    "getUserDossierRequester", 
    "getVehDossiersIterator", 
    "getVehicleDossier", 
    "onCenterIsLongDisconnected"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.DossierRequester.IDossierRequester.closeUserDossier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, databaseID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.DossierRequester.IDossierRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.DossierRequester.IDossierRequester.getUserDossierRequester

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, databaseID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.DossierRequester.IDossierRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.DossierRequester.IDossierRequester.getVehDossiersIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.DossierRequester.IDossierRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.DossierRequester.IDossierRequester.getVehicleDossier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehTypeCompDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.DossierRequester.IDossierRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.DossierRequester.IDossierRequester.onCenterIsLongDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isLongDisconnected)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.DossierRequester.IDossierRequester"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.DossierRequester.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.DossierRequester.RequestProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_RequestProcessor__cooldownCallback", 
    "cancel", 
    "isFired"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.utils.requesters.DossierRequester.RequestProcessor._RequestProcessor__cooldownCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.DossierRequester.RequestProcessor"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Missions and Objectives

### gui.shared.utils.requesters.DossierRequester.RequestProcessor.cancel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.DossierRequester.RequestProcessor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.utils.requesters.DossierRequester.RequestProcessor.isFired

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.DossierRequester.RequestProcessor"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.utils.requesters.DossierRequester.UserDossier

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "_UserDossier__lastResponseTime", 
    "_UserDossier__nextRequestTime", 
    "_UserDossier__processQueue", 
    "_UserDossier__processValueResponse", 
    "_UserDossier__queue", 
    "_UserDossier__request", 
    "_UserDossier__requestAccountDossier", 
    "_UserDossier__requestClanInfo", 
    "_UserDossier__requestPlayerInfo", 
    "_UserDossier__requestVehicleDossier", 
    "_UserDossier__setLastResponseTime", 
    "getAccountDossier", 
    "getBattleRoyaleStats", 
    "getClanInfo", 
    "getDogTag", 
    "getGlobalRating", 
    "getLayout", 
    "getLayoutState", 
    "getRankedInfo", 
    "getRated7x7Seasons", 
    "getServiceRecordCustomization", 
    "getVehicleDossier", 
    "getWTR", 
    "isAvailable", 
    "isHidden", 
    "isValid"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.DossierRequester.UserDossier._UserDossier__nextRequestTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.DossierRequester.UserDossier"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.DossierRequester.UserDossier._UserDossier__processQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.DossierRequester.UserDossier"
}

**Additional Topics:** Equipment and Consumables, User Interface, Matchmaker and Matchmaking, Missions and Objectives

### gui.shared.utils.requesters.DossierRequester.UserDossier._UserDossier__processValueResponse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback, code, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.DossierRequester.UserDossier"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.utils.requesters.DossierRequester.UserDossier._UserDossier__requestAccountDossier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.DossierRequester.UserDossier"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.DossierRequester.UserDossier._UserDossier__requestClanInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.DossierRequester.UserDossier"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.DossierRequester.UserDossier._UserDossier__requestPlayerInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.DossierRequester.UserDossier"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.DossierRequester.UserDossier._UserDossier__requestVehicleDossier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehCompDescr, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.DossierRequester.UserDossier"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.DossierRequester.UserDossier._UserDossier__setLastResponseTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.DossierRequester.UserDossier"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.DossierRequester.UserDossier.getAccountDossier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.DossierRequester.UserDossier"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.DossierRequester.UserDossier.getBattleRoyaleStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.DossierRequester.UserDossier"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.DossierRequester.UserDossier.getClanInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.DossierRequester.UserDossier"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.DossierRequester.UserDossier.getDogTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.DossierRequester.UserDossier"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.DossierRequester.UserDossier.getGlobalRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.DossierRequester.UserDossier"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.DossierRequester.UserDossier.getLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.DossierRequester.UserDossier"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.DossierRequester.UserDossier.getLayoutState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.DossierRequester.UserDossier"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.DossierRequester.UserDossier.getRankedInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.DossierRequester.UserDossier"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.DossierRequester.UserDossier.getRated7x7Seasons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.DossierRequester.UserDossier"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.DossierRequester.UserDossier.getServiceRecordCustomization

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.DossierRequester.UserDossier"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### gui.shared.utils.requesters.DossierRequester.UserDossier.getVehicleDossier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.DossierRequester.UserDossier"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.DossierRequester.UserDossier.getWTR

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.DossierRequester.UserDossier"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.DossierRequester.UserDossier.isAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.DossierRequester.UserDossier"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.DossierRequester.UserDossier.isHidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.DossierRequester.UserDossier"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.DossierRequester.UserDossier.isValid

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.DossierRequester.UserDossier"
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.DossierRequester.adisp_async

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.DossierRequester.code2str

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (code)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.DossierRequester.iteritems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.DossierRequester.partial

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Missions and Objectives

### gui.shared.utils.requesters.DossierRequester.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables, Missions and Objectives

## Relationships

- gui.shared.utils.requesters.DossierRequester - **IMPORTS** -> dossiers2 (Runtime module namespace reference)
- gui.shared.utils.requesters.DossierRequester.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.utils.requesters.DossierRequester.UserDossier - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.utils.requesters.DossierRequester.UserDossier - **DECLARES_METHOD** -> gui.shared.utils.requesters.DossierRequester.UserDossier.getGlobalRating (Runtime class dictionary)
- gui.shared.utils.requesters.DossierRequester.UserDossier - **DECLARES_METHOD** -> gui.shared.utils.requesters.DossierRequester.UserDossier._UserDossier__requestPlayerInfo (Runtime class dictionary)
- gui.shared.utils.requesters.DossierRequester.UserDossier - **DECLARES_METHOD** -> gui.shared.utils.requesters.DossierRequester.UserDossier._UserDossier__requestAccountDossier (Runtime class dictionary)
- gui.shared.utils.requesters.DossierRequester.UserDossier - **DECLARES_METHOD** -> gui.shared.utils.requesters.DossierRequester.UserDossier.getVehicleDossier (Runtime class dictionary)
- gui.shared.utils.requesters.DossierRequester.UserDossier - **DECLARES_METHOD** -> gui.shared.utils.requesters.DossierRequester.UserDossier.getClanInfo (Runtime class dictionary)
- gui.shared.utils.requesters.DossierRequester.UserDossier - **DECLARES_METHOD** -> gui.shared.utils.requesters.DossierRequester.UserDossier.getRated7x7Seasons (Runtime class dictionary)
- gui.shared.utils.requesters.DossierRequester.UserDossier - **DECLARES_METHOD** -> gui.shared.utils.requesters.DossierRequester.UserDossier.getAccountDossier (Runtime class dictionary)
- gui.shared.utils.requesters.DossierRequester.UserDossier - **DECLARES_METHOD** -> gui.shared.utils.requesters.DossierRequester.UserDossier._UserDossier__processValueResponse (Runtime class dictionary)
- gui.shared.utils.requesters.DossierRequester.UserDossier - **DECLARES_METHOD** -> gui.shared.utils.requesters.DossierRequester.UserDossier.getWTR (Runtime class dictionary)
- gui.shared.utils.requesters.DossierRequester.UserDossier - **DECLARES_METHOD** -> gui.shared.utils.requesters.DossierRequester.UserDossier.getServiceRecordCustomization (Runtime class dictionary)
- gui.shared.utils.requesters.DossierRequester.UserDossier - **DECLARES_METHOD** -> gui.shared.utils.requesters.DossierRequester.UserDossier._UserDossier__nextRequestTime (Runtime class dictionary)
- gui.shared.utils.requesters.DossierRequester.UserDossier - **DECLARES_METHOD** -> gui.shared.utils.requesters.DossierRequester.UserDossier._UserDossier__requestClanInfo (Runtime class dictionary)
- gui.shared.utils.requesters.DossierRequester.UserDossier - **DECLARES_METHOD** -> gui.shared.utils.requesters.DossierRequester.UserDossier._UserDossier__processQueue (Runtime class dictionary)
- gui.shared.utils.requesters.DossierRequester.UserDossier - **DECLARES_METHOD** -> gui.shared.utils.requesters.DossierRequester.UserDossier.getDogTag (Runtime class dictionary)
- gui.shared.utils.requesters.DossierRequester.UserDossier - **DECLARES_METHOD** -> gui.shared.utils.requesters.DossierRequester.UserDossier.getBattleRoyaleStats (Runtime class dictionary)
- gui.shared.utils.requesters.DossierRequester.UserDossier - **DECLARES_METHOD** -> gui.shared.utils.requesters.DossierRequester.UserDossier.getRankedInfo (Runtime class dictionary)
- gui.shared.utils.requesters.DossierRequester.UserDossier - **DECLARES_METHOD** -> gui.shared.utils.requesters.DossierRequester.UserDossier._UserDossier__requestVehicleDossier (Runtime class dictionary)
- gui.shared.utils.requesters.DossierRequester.UserDossier - **DECLARES_METHOD** -> gui.shared.utils.requesters.DossierRequester.UserDossier.getLayoutState (Runtime class dictionary)
- gui.shared.utils.requesters.DossierRequester.UserDossier - **DECLARES_METHOD** -> gui.shared.utils.requesters.DossierRequester.UserDossier._UserDossier__setLastResponseTime (Runtime class dictionary)
- gui.shared.utils.requesters.DossierRequester.UserDossier - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.DossierRequester.UserDossier.isValid (Runtime property descriptor)
- gui.shared.utils.requesters.DossierRequester.UserDossier - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.DossierRequester.UserDossier.isAvailable (Runtime property descriptor)
- gui.shared.utils.requesters.DossierRequester.UserDossier - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.DossierRequester.UserDossier.isHidden (Runtime property descriptor)
- gui.shared.utils.requesters.DossierRequester.UserDossier - **DECLARES_METHOD** -> gui.shared.utils.requesters.DossierRequester.UserDossier.getLayout (Runtime class dictionary)
- gui.shared.utils.requesters.DossierRequester.AbstractSyncDataRequester - **INHERITS** -> gui.shared.utils.requesters.abstract.AbstractRequester (Runtime class __bases__)
- gui.shared.utils.requesters.DossierRequester.AbstractSyncDataRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.DossierRequester.AbstractSyncDataRequester.getCacheValue (Runtime class dictionary)
- gui.shared.utils.requesters.DossierRequester.AbstractSyncDataRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.DossierRequester.AbstractSyncDataRequester.getCacheValueByPath (Runtime class dictionary)
- gui.shared.utils.requesters.DossierRequester.AbstractSyncDataRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.DossierRequester.AbstractSyncDataRequester._preprocessValidData (Runtime class dictionary)
- gui.shared.utils.requesters.DossierRequester.AbstractSyncDataRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.DossierRequester.AbstractSyncDataRequester._getDefaultDataValue (Runtime class dictionary)
- gui.shared.utils.requesters.DossierRequester.RequestProcessor - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.utils.requesters.DossierRequester.RequestProcessor - **DECLARES_METHOD** -> gui.shared.utils.requesters.DossierRequester.RequestProcessor.cancel (Runtime class dictionary)
- gui.shared.utils.requesters.DossierRequester.RequestProcessor - **DECLARES_METHOD** -> gui.shared.utils.requesters.DossierRequester.RequestProcessor._RequestProcessor__cooldownCallback (Runtime class dictionary)
- gui.shared.utils.requesters.DossierRequester.RequestProcessor - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.DossierRequester.RequestProcessor.isFired (Runtime property descriptor)
- gui.shared.utils.requesters.DossierRequester - **IMPORTS** -> AccountCommands (Runtime module namespace reference)
- gui.shared.utils.requesters.DossierRequester.IDossierRequester - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.shared.utils.requesters.DossierRequester.IDossierRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.DossierRequester.IDossierRequester.onCenterIsLongDisconnected (Runtime class dictionary)
- gui.shared.utils.requesters.DossierRequester.IDossierRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.DossierRequester.IDossierRequester.closeUserDossier (Runtime class dictionary)
- gui.shared.utils.requesters.DossierRequester.IDossierRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.DossierRequester.IDossierRequester.getUserDossierRequester (Runtime class dictionary)
- gui.shared.utils.requesters.DossierRequester.IDossierRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.DossierRequester.IDossierRequester.getVehicleDossier (Runtime class dictionary)
- gui.shared.utils.requesters.DossierRequester.IDossierRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.DossierRequester.IDossierRequester.getVehDossiersIterator (Runtime class dictionary)
- gui.shared.utils.requesters.DossierRequester - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.shared.utils.requesters.DossierRequester - **IMPORTS** -> time (Runtime module namespace reference)
- gui.shared.utils.requesters.DossierRequester - **IMPORTS** -> constants (Runtime module namespace reference)
- gui.shared.utils.requesters.DossierRequester.DossierRequester - **INHERITS** -> gui.shared.utils.requesters.abstract.AbstractSyncDataRequester (Runtime class __bases__)
- gui.shared.utils.requesters.DossierRequester.DossierRequester - **INHERITS** -> skeletons.gui.shared.utils.requesters.IDossierRequester (Runtime class __bases__)
- gui.shared.utils.requesters.DossierRequester.DossierRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.DossierRequester.DossierRequester.onCenterIsLongDisconnected (Runtime class dictionary)
- gui.shared.utils.requesters.DossierRequester.DossierRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.DossierRequester.DossierRequester._requestCache (Runtime class dictionary)
- gui.shared.utils.requesters.DossierRequester.DossierRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.DossierRequester.DossierRequester.closeUserDossier (Runtime class dictionary)
- gui.shared.utils.requesters.DossierRequester.DossierRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.DossierRequester.DossierRequester.getVehicleDossier (Runtime class dictionary)
- gui.shared.utils.requesters.DossierRequester.DossierRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.DossierRequester.DossierRequester.getUserDossierRequester (Runtime class dictionary)
- gui.shared.utils.requesters.DossierRequester.DossierRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.DossierRequester.DossierRequester.getVehDossiersIterator (Runtime class dictionary)