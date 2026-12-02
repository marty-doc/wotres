# gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver
- **Objects:** 338
- **Updated:** 2026-12-02 11:01:09

## Objects

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/crewOperations/CrewOperationsPopOver.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 32, 
  "attribute_names": [
    "BigWorld", 
    "CREW_OPERATIONS", 
    "CrewOperationsPopOver", 
    "CrewOperationsPopOverMeta", 
    "GUI_ITEM_TYPE", 
    "IItemsCache", 
    "NotificationPriorityLevel", 
    "OPERATION_DROP_IN_BARRACK", 
    "OPERATION_RETRAIN", 
    "OPERATION_RETURN", 
    "SystemMessages", 
    "TankmanAutoReturn", 
    "TankmanReturn", 
    "Vehicle", 
    "VehicleAutoReturnProcessor", 
    "absolute_import", 
    "decorators", 
    "dependency", 
    "factory", 
    "g_clientUpdateManager", 
    "g_currentVehicle", 
    "getLowEfficiencyCrew", 
    "i18n", 
    "prb_getters", 
    "showRetrainMassiveDialog", 
    "showRetrainSingleDialog"
  ]
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CREW_OPERATIONS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 50, 
  "attribute_names": [
    "CREWBOOKS_BUTTON_LABEL", 
    "CREWBOOKS_DESCRIPTION", 
    "CREWBOOKS_ERROR_LOCKED", 
    "CREWBOOKS_TITLE", 
    "CREWBOOKS_TUTORIAL_CREWOPERATIONS", 
    "CREWBOOKS_TUTORIAL_READBOOK", 
    "CREWBOOKS_WARNING_MEMBERSINBATTLE_TOOLTIP", 
    "CREWBOOKS_WARNING_MEMBERSINBATTLE_TOOLTIP_BODY", 
    "CREWBOOKS_WARNING_MEMBERSINBATTLE_TOOLTIP_HEADER", 
    "CREWOPERATIONS_BTN_TOOLTIP_BODY", 
    "CREWOPERATIONS_BTN_TOOLTIP_HEADER", 
    "DROPINBARRACK_BUTTON_LABEL", 
    "DROPINBARRACK_DESCRIPTION", 
    "DROPINBARRACK_ERROR_NOCREW", 
    "DROPINBARRACK_TITLE", 
    "DROPINBARRACK_WARNING_CREWISLOCKED_TOOLTIP", 
    "DROPINBARRACK_WARNING_CREWISLOCKED_TOOLTIP_BODY", 
    "DROPINBARRACK_WARNING_CREWISLOCKED_TOOLTIP_HEADER", 
    "DROPINBARRACK_WARNING_INBATTLE_TOOLTIP", 
    "DROPINBARRACK_WARNING_INBATTLE_TOOLTIP_BODY", 
    "DROPINBARRACK_WARNING_INBATTLE_TOOLTIP_HEADER", 
    "DROPINBARRACK_WARNING_NOSPACE_TOOLTIP", 
    "DROPINBARRACK_WARNING_NOSPACE_TOOLTIP_BODY", 
    "DROPINBARRACK_WARNING_NOSPACE_TOOLTIP_HEADER", 
    "RETRAIN_BUTTON_LABEL", 
    "RETRAIN_DESCRIPTION", 
    "RETRAIN_ERROR_ALREADYRETRAINED", 
    "RETRAIN_ERROR_LOCKED", 
    "RETRAIN_ERROR_NOCREW", 
    "RETRAIN_TITLE", 
    "RETURN_BUTTON_LABEL", 
    "RETURN_DESCRIPTION", 
    "RETURN_ERROR_ALLDEMOBILIZED", 
    "RETURN_ERROR_ALREADYONPLACES", 
    "RETURN_ERROR_NOPREVIOUS", 
    "RETURN_ERROR_VEHICLEINBATTLE", 
    "RETURN_TITLE", 
    "RETURN_TOGGLE_DESCRIPTION", 
    "RETURN_TOGGLE_LABEL", 
    "RETURN_WARNING_MEMBERDEMOBILIZED_TOOLTIP", 
    "RETURN_WARNING_MEMBERDEMOBILIZED_TOOLTIP_BODY", 
    "RETURN_WARNING_MEMBERDEMOBILIZED_TOOLTIP_HEADER", 
    "RETURN_WARNING_MEMBERSINBATTLE_TOOLTIP", 
    "RETURN_WARNING_MEMBERSINBATTLE_TOOLTIP_BODY", 
    "RETURN_WARNING_MEMBERSINBATTLE_TOOLTIP_HEADER", 
    "WINDOW_TITLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "_CrewOperationsPopOver__autoReturnToggleSwitch", 
    "_CrewOperationsPopOver__getDropInBarrackOperationData", 
    "_CrewOperationsPopOver__getInitCrewOperationObject", 
    "_CrewOperationsPopOver__getRetrainOperationData", 
    "_CrewOperationsPopOver__getReturnOperationData", 
    "_CrewOperationsPopOver__isNoCrew", 
    "_CrewOperationsPopOver__isNotEnoughSpaceInBarrack", 
    "_CrewOperationsPopOver__isTopCrewForCurrentVehicle", 
    "_CrewOperationsPopOver__processReturnCrew", 
    "_CrewOperationsPopOver__unitMgrOnUnitLeft", 
    "_CrewOperationsPopOver__unloadCrew", 
    "_CrewOperationsPopOver__update", 
    "_ctxData", 
    "_destroy", 
    "_dispose", 
    "_populate", 
    "invokeOperation", 
    "itemsCache", 
    "onInventoryUpdate", 
    "onToggleClick", 
    "onWindowClose"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.CrewOperationsPopOverMeta.CrewOperationsPopOverMeta"
  ]
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver._CrewOperationsPopOver__autoReturnToggleSwitch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver._CrewOperationsPopOver__getDropInBarrackOperationData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver._CrewOperationsPopOver__getInitCrewOperationObject

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver._CrewOperationsPopOver__getRetrainOperationData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver._CrewOperationsPopOver__getReturnOperationData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver._CrewOperationsPopOver__isNoCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, crew)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver._CrewOperationsPopOver__isNotEnoughSpaceInBarrack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, crew)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver._CrewOperationsPopOver__isTopCrewForCurrentVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver._CrewOperationsPopOver__processReturnCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver._CrewOperationsPopOver__unitMgrOnUnitLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, __)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver._CrewOperationsPopOver__unloadCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver._CrewOperationsPopOver__update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver._destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver.invokeOperation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, operationName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver.onInventoryUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, invDiff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver.onToggleClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, operationName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver.onWindowClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOverMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "as_updateS", 
    "invokeOperation", 
    "onToggleClick"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView.SmartPopOverView"
  ]
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOverMeta.as_updateS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOverMeta"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOverMeta.invokeOperation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, operationName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOverMeta"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOverMeta.onToggleClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, operationName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOverMeta"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.GUI_ITEM_TYPE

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

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.IItemsCache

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

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.NotificationPriorityLevel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "HIGH", 
    "LOW", 
    "MEDIUM", 
    "NC_MAPPING", 
    "RANGE", 
    "convertFromNC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.NotificationPriorityLevel.convertFromNC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, priority)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.NotificationPriorityLevel"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.OPERATION_DROP_IN_BARRACK

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

dropInBarrack

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.OPERATION_RETRAIN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

retrain

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.OPERATION_RETURN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

return

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.TankmanAutoReturn

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_errorHandler", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.tankman.TankmanReturn"
  ]
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.TankmanAutoReturn._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.TankmanAutoReturn"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.TankmanAutoReturn._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.TankmanAutoReturn"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.TankmanReturn

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_errorHandler", 
    "_request", 
    "_successHandler", 
    "vehicle"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.TankmanReturn._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.TankmanReturn"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.TankmanReturn._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.TankmanReturn"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.TankmanReturn._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.TankmanReturn"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.TankmanReturn.vehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.TankmanReturn"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 351, 
  "attribute_names": [
    "CAN_SELL_STATES", 
    "GROUP_STATES", 
    "TRADE_OFF_NOT_READY_STATES", 
    "VEHICLE_STATE", 
    "VEHICLE_STATE_LEVEL", 
    "_Vehicle__calcMinMaxRentDuration", 
    "_Vehicle__calcSellPrice", 
    "_Vehicle__createModules", 
    "_Vehicle__customState", 
    "_Vehicle__customizationService", 
    "_Vehicle__getCrewSkills", 
    "_Vehicle__getCustomOutfitComponent", 
    "_Vehicle__getEmptyOutfitComponent", 
    "_Vehicle__getOutfit", 
    "_Vehicle__getRentableState", 
    "_Vehicle__getStateLevel", 
    "_Vehicle__hasModulesToSelect", 
    "_Vehicle__initAnchors", 
    "_Vehicle__postProgressionCtrl", 
    "_Vehicle__prbDispatcher", 
    "_bonuses", 
    "_buildCrew", 
    "_calcDefaultSellPrice", 
    "_calcSellPrice", 
    "_chassis", 
    "_clanLock", 
    "_compare", 
    "_crew", 
    "_crewIndices", 
    "_dailyXPFactor", 
    "_engine", 
    "_equipment", 
    "_extraSettings", 
    "_fuelTank", 
    "_getDescriptor", 
    "_getShortInfo", 
    "_groupIDs", 
    "_gun", 
    "_hasModulesToSelect", 
    "_hasNationGroup", 
    "_health", 
    "_invData", 
    "_inventoryID", 
    "_isDisabledForBuy", 
    "_isElite", 
    "_isFullyElite", 
    "_isInfiniteRotationGroup", 
    "_isRotationGroupLocked", 
    "_isSelected", 
    "_isUnique", 
    "_lastCrew", 
    "_lock", 
    "_maxRentDuration", 
    "_mayPurchase", 
    "_minRentDuration", 
    "_outfitComponents", 
    "_parseCompDescr", 
    "_parserOptDevs", 
    "_personalDiscountPrice", 
    "_postProgression", 
    "_proxy", 
    "_radio", 
    "_rentPackages", 
    "_rentPackagesInfo", 
    "_repairCost", 
    "_restorePrice", 
    "_rotationBattlesLeft", 
    "_rotationGroupNum", 
    "_searchableUserName", 
    "_settings", 
    "_slotsAnchors", 
    "_slotsAnchorsById", 
    "_sortByType", 
    "_turret", 
    "_unlockedBy", 
    "_wotPlusCtrl", 
    "_xp", 
    "activeInNationGroup", 
    "ammoMaxSize", 
    "ammoMinSize", 
    "battleAbilities", 
    "battleBoosters", 
    "bonuses", 
    "buyPrices", 
    "calcCrewBonuses", 
    "canNotBeSold", 
    "canSell", 
    "canTradeIn", 
    "canTradeOff", 
    "chassis", 
    "checkUndamagedState", 
    "clanLock", 
    "clearCustomState", 
    "clearPostProgression", 
    "compactDescr", 
    "consumables", 
    "copyCrew", 
    "createAppliedOutfits", 
    "crew", 
    "crewIndices", 
    "currentSeasonRent", 
    "dailyXPFactor", 
    "discountPercentage", 
    "engine", 
    "eventsCache", 
    "fuelTank", 
    "fullDescription", 
    "getAllNationGroupVehs", 
    "getAnchorBySlotId", 
    "getAnchors", 
    "getAnyOutfitSeason", 
    "getAutoUnlockedItems", 
    "getAutoUnlockedItemsMap", 
    "getBonusCamo", 
    "getBuiltInEquipmentIDs", 
    "getC11nItemNoveltyCounter", 
    "getC11nItemsNoveltyCounter", 
    "getCrewBySkillLevels", 
    "getCrewWithSkills", 
    "getCrewWithoutAllSkills", 
    "getCrewWithoutSelectedSkills", 
    "getCrystalsEarnedInfo", 
    "getCustomState", 
    "getDisclaimerTag", 
    "getDisclaimerUrl", 
    "getEliteStatusProgress", 
    "getExtraIconInfo", 
    "getGUIEmblemID", 
    "getMechanics", 
    "getNewC11nItems", 
    "getOutfit", 
    "getOutfitComponent", 
    "getPerfectCrew", 
    "getPersonalDiscountPrice", 
    "getRentPackage", 
    "getRentPackageActionPrc", 
    "getRentPackagesInfo", 
    "getShopIcon", 
    "getSimilarCrew", 
    "getState", 
    "getTankmanBySlotIdx", 
    "getTankmanIDBySlotIdx", 
    "getUnlockDescrByIntCD", 
    "getUnlocksDescr", 
    "getUnlocksDescrs", 
    "getVehicleMechanicItems", 
    "groupIDs", 
    "gun", 
    "hasBattleTurrets", 
    "hasBonusCamo", 
    "hasConsumables", 
    "hasCrew", 
    "hasDisclaimer", 
    "hasLimitedRestore", 
    "hasLockMode", 
    "hasModulesToSelect", 
    "hasNationGroup", 
    "hasOptionalDevices", 
    "hasOutfit", 
    "hasOutfitWithItems", 
    "hasRentPackages", 
    "hasRestoreCooldown", 
    "hasShells", 
    "hasStyle", 
    "hasTurrets", 
    "health", 
    "icon", 
    "iconContour", 
    "iconSmall", 
    "iconUnique", 
    "iconUniqueLight", 
    "ignoreRoleIncompatibility", 
    "igrCtrl", 
    "initCrew", 
    "installPostProgression", 
    "installPostProgressionItem", 
    "invID", 
    "isAlive", 
    "isAmmoCanSwitch", 
    "isAmmoEmpty", 
    "isAmmoFull", 
    "isAmmoFullInSetups", 
    "isAmmoNotFullInSetups", 
    "isAutoBattleBoosterEquip", 
    "isAutoEquip", 
    "isAutoEquipFull", 
    "isAutoLoad", 
    "isAutoLoadFull", 
    "isAutoRentStyle", 
    "isAutoRepair", 
    "isAutoReturn", 
    "isAwaitingBattle", 
    "isBroken", 
    "isCollectible", 
    "isCrewFull", 
    "isCrewFullyTrained", 
    "isCrewHidden", 
    "isCrewLocked", 
    "isCustomStateSet", 
    "isCustomizationEnabled", 
    "isDisabled", 
    "isDisabledForBuy", 
    "isDisabledInPremIGR", 
    "isDisabledInRoaming", 
    "isEarnCrystals", 
    "isElite", 
    "isEpicActionVehicle", 
    "isEquipmentLocked", 
    "isEvent", 
    "isExcludedFromSandbox", 
    "isExternalRent", 
    "isFavorite", 
    "isForbiddenToBattle", 
    "isFreeExchange", 
    "isFreeXpReserve", 
    "isFullyElite", 
    "isGroupReady", 
    "isInBattle", 
    "isInPrebattle", 
    "isInUnit", 
    "isInfiniteRotationGroup", 
    "isLocked", 
    "isModeHidden", 
    "isNationChangeAvailable", 
    "isObserver", 
    "isOnlyForBattleRoyaleBattles", 
    "isOnlyForClanWarsBattles", 
    "isOnlyForComp7Battles", 
    "isOnlyForEpicBattles", 
    "isOnlyForEventBattles", 
    "isOnlyForMapsTrainingBattles", 
    "isOptionalDevicesLocked", 
    "isOutfitLocked", 
    "isPostProgressionActive", 
    "isPostProgressionExists", 
    "isPremium", 
    "isPremiumIGR", 
    "isPreviewAllowed", 
    "isProgressionDecalsOnly", 
    "isPurchased", 
    "isReadyToFight", 
    "isReadyToPrebattle", 
    "isReadyToTradeOff", 
    "isRecentlyRestored", 
    "isRentAvailable", 
    "isRentPromotion", 
    "isRentable", 
    "isRented", 
    "isRestoreAvailable", 
    "isRestorePossible", 
    "isRoleSlotActive", 
    "isRoleSlotExists", 
    "isRotationApplied", 
    "isRotationGroupLocked", 
    "isScout", 
    "isSeasonRent", 
    "isSecret", 
    "isSelected", 
    "isSetupSwitchActive", 
    "isSpecial", 
    "isStorageHidden", 
    "isTelecom", 
    "isTelecomDealOver", 
    "isTelecomRent", 
    "isTrackWithinTrack", 
    "isTradeInAvailable", 
    "isTradeOffAvailable", 
    "isUnique", 
    "isUnrecoverable", 
    "isUnsuitableToQueue", 
    "isWheeledTech", 
    "isWotPlus", 
    "isXPToTman", 
    "itemsCache", 
    "lastCrew", 
    "level", 
    "lobbyContext", 
    "lock", 
    "longDescriptionSpecial", 
    "longUserName", 
    "maxRentDuration", 
    "mayPurchase", 
    "mayRent", 
    "mayRestore", 
    "mayRestoreWithExchange", 
    "minRentDuration", 
    "minRentPrice", 
    "miscAttrs", 
    "modelState", 
    "modules", 
    "name", 
    "optDevices", 
    "outfits", 
    "postProgression", 
    "postProgressionAvailability", 
    "radio", 
    "removeOutfitForSeason", 
    "rentCompensation", 
    "rentExpiryState", 
    "rentExpiryTime"
  ], 
  "bases": [
    "gui.shared.gui_items.fitting_item.FittingItem"
  ]
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.VEHICLE_STATE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.VEHICLE_STATE_LEVEL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle._Vehicle__calcMinMaxRentDuration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle._Vehicle__calcSellPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy, price)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle._Vehicle__createModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle._Vehicle__getCrewSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

**Additional Topics:** Crew and Skills

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle._Vehicle__getCustomOutfitComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle._Vehicle__getEmptyOutfitComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle._Vehicle__getOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, component, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle._Vehicle__getRentableState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state, isCurrentPlayer)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle._Vehicle__getStateLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle._Vehicle__hasModulesToSelect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle._Vehicle__initAnchors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle._Vehicle__prbDispatcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle._buildCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, crew, proxy, fromBattle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle._calcDefaultSellPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle._calcSellPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle._compare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle._getDescriptor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle._getShortInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle._mayPurchase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, price, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle._parseCompDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compactDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle._parserOptDevs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, layoutList, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle._sortByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, other)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.activeInNationGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.ammoMaxSize

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.ammoMinSize

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.battleAbilities

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.battleBoosters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.bonuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.buyPrices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.calcCrewBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, crew, proxy, fromBattle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.canNotBeSold

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.canSell

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.canTradeIn

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.canTradeOff

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.chassis

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.checkUndamagedState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.clanLock

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.clearCustomState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.clearPostProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.compactDescr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.consumables

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.copyCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, otherVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.createAppliedOutfits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.crew

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.crewIndices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.currentSeasonRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.dailyXPFactor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.discountPercentage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.engine

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.fuelTank

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.fullDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getAllNationGroupVehs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getAnchorBySlotId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotType, areaId, regionIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getAnchors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotType, areaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getAnyOutfitSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getAutoUnlockedItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getAutoUnlockedItemsMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getBonusCamo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getBuiltInEquipmentIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getC11nItemNoveltyCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getC11nItemsNoveltyCounter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getCrewBySkillLevels

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

**Additional Topics:** Crew and Skills

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getCrewWithSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, skillNames)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

**Additional Topics:** Crew and Skills

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getCrewWithoutAllSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

**Additional Topics:** Crew and Skills

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getCrewWithoutSelectedSkills

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

**Additional Topics:** Crew and Skills

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getCrystalsEarnedInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getCustomState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getDisclaimerTag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getDisclaimerUrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getEliteStatusProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getExtraIconInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getGUIEmblemID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getMechanics

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getNewC11nItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proxy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getOutfitComponent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getPerfectCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getPersonalDiscountPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getRentPackage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getRentPackageActionPrc

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getRentPackagesInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getShopIcon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getSimilarCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getState

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getTankmanBySlotIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getTankmanIDBySlotIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getUnlockDescrByIntCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getUnlocksDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, unlockIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getUnlocksDescrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getVehicleMechanicItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.groupIDs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.gun

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.hasBattleTurrets

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.hasBonusCamo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.hasConsumables

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.hasCrew

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.hasDisclaimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.hasLimitedRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.hasLockMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.hasModulesToSelect

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.hasNationGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.hasOptionalDevices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.hasOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.hasOutfitWithItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.hasRentPackages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.hasRestoreCooldown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.hasShells

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.hasStyle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.hasTurrets

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.health

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.icon

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.iconContour

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.iconSmall

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.iconUnique

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.iconUniqueLight

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.ignoreRoleIncompatibility

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.initCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.installPostProgression

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.installPostProgressionItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, postProgressionItem)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.invID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isAlive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isAmmoCanSwitch

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isAmmoEmpty

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isAmmoFull

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isAmmoFullInSetups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isAmmoNotFullInSetups

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isAutoBattleBoosterEquip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isAutoEquip

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isAutoEquipFull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isAutoLoad

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isAutoLoadFull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isAutoRentStyle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isAutoRepair

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isAutoReturn

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isAwaitingBattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isBroken

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isCollectible

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isCrewFull

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isCrewFullyTrained

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isCrewHidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isCrewLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isCustomStateSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isCustomizationEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isDisabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isDisabledForBuy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isDisabledInPremIGR

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isDisabledInRoaming

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isEarnCrystals

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isElite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isEpicActionVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isEquipmentLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isEvent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isExcludedFromSandbox

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isExternalRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isFavorite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isForbiddenToBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isFreeExchange

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isFreeXpReserve

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isFullyElite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isGroupReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isInBattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isInPrebattle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isInUnit

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isInfiniteRotationGroup

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isModeHidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isNationChangeAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isObserver

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isOnlyForBattleRoyaleBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isOnlyForClanWarsBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isOnlyForComp7Battles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isOnlyForEpicBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isOnlyForEventBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isOnlyForMapsTrainingBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isOptionalDevicesLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isOutfitLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isPostProgressionActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isPostProgressionExists

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isPremium

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isPremiumIGR

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isPreviewAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isProgressionDecalsOnly

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isPurchased

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isReadyToFight

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isReadyToPrebattle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isReadyToTradeOff

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isRecentlyRestored

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isRentAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isRentPromotion

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isRentable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isRented

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isRestoreAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isRestorePossible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isRoleSlotActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isRoleSlotExists

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isRotationApplied

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isRotationGroupLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isScout

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isSeasonRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isSecret

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isSelected

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isSetupSwitchActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isStorageHidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isTelecom

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isTelecomDealOver

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isTelecomRent

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isTrackWithinTrack

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isTradeInAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isTradeOffAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isUnique

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isUnrecoverable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isUnsuitableToQueue

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isWheeledTech

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isWotPlus

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isXPToTman

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.lastCrew

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.level

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.lock

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.longDescriptionSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.longUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.maxRentDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.mayPurchase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.mayRent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.mayRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.mayRestoreWithExchange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money, exchangeRate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.minRentDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.minRentPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.miscAttrs

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.modelState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.modules

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.optDevices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.outfits

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.postProgression

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.postProgressionAvailability

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.radio

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.removeOutfitForSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.rentCompensation

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.rentExpiryState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.rentExpiryTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.rentLeftBattles

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.rentLeftTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.rentLeftWins

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.rentPackages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.rentalIsActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.rentalIsOver

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.repairCost

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.restorePrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.role

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.roleActions

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.roleActionsLabels

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.roleLabel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.rotationBattlesLeft

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.rotationGroupIdx

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.rotationGroupNum

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.searchableShortUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.searchableUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.setCustomOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.setCustomState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.setOutfits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fromVehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.settings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.setupLayouts

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.shells

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.shortDescriptionSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.shortUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.tags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.tradeInBuyPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.tradeOffPrice

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.tradeOffPriceFactor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.turret

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.type

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.typeBigIconResource

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.typeDescr

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.typeOfLockingArena

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.typeUserName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.unlockedBy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.userName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.xp

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.VehicleAutoReturnProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_errorHandler", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.vehicle.VehicleSettingsProcessor"
  ]
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.VehicleAutoReturnProcessor._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.VehicleAutoReturnProcessor"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.VehicleAutoReturnProcessor._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.VehicleAutoReturnProcessor"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.g_clientUpdateManager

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

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.g_currentVehicle

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "_CurrentVehicle__vehInvID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentVehicle"
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.getLowEfficiencyCrew

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.showRetrainMassiveDialog

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.showRetrainSingleDialog

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.TankmanReturn - **INHERITS** -> gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.TankmanReturn - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.TankmanReturn._successHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.TankmanReturn - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.TankmanReturn._request (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.TankmanReturn - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.TankmanReturn.vehicle (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.TankmanReturn - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.TankmanReturn._errorHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.TankmanAutoReturn - **INHERITS** -> gui.shared.gui_items.processors.tankman.TankmanReturn (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.TankmanAutoReturn - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.TankmanAutoReturn._successHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.TankmanAutoReturn - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.TankmanAutoReturn._errorHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOverMeta - **INHERITS** -> gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView.SmartPopOverView (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOverMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOverMeta.as_updateS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOverMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOverMeta.invokeOperation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOverMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOverMeta.onToggleClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver - **IMPORTS** -> gui.SystemMessages (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **INHERITS** -> gui.shared.gui_items.fitting_item.FittingItem (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.typeDescr (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isAutoReturn (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.ignoreRoleIncompatibility (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.hasTurrets (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle._calcSellPrice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.roleLabel (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.radio (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isRentPromotion (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.lastCrew (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.tradeOffPriceFactor (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle._getShortInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isGroupReady (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle._Vehicle__calcMinMaxRentDuration (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isLocked (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isReadyToTradeOff (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.longDescriptionSpecial (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getExtraIconInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.roleActions (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isOnlyForEpicBattles (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getBuiltInEquipmentIDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.consumables (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.rentalIsActive (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.searchableShortUserName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.settings (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.gun (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.initCrew (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isRestoreAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.VEHICLE_STATE (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getAutoUnlockedItemsMap (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getAnchors (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle._Vehicle__createModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.clanLock (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.optDevices (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.postProgression (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getDisclaimerUrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.installPostProgressionItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isPostProgressionExists (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isWheeledTech (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle._Vehicle__initAnchors (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle._Vehicle__getEmptyOutfitComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.tags (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle._buildCrew (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.searchableUserName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isSelected (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isPostProgressionActive (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.mayRent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getNewC11nItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.hasNationGroup (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.miscAttrs (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.setOutfits (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isEvent (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isOnlyForBattleRoyaleBattles (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getOutfitComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isPurchased (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.hasOutfitWithItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isAutoRepair (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.chassis (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isAutoLoadFull (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.typeBigIconResource (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.bonuses (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getC11nItemsNoveltyCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle._compare (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isTelecomRent (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.buyPrices (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isTradeOffAvailable (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isStorageHidden (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.canSell (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.tradeOffPrice (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isWotPlus (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.checkUndamagedState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.turret (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isInBattle (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getGUIEmblemID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isEpicActionVehicle (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.lock (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.shortDescriptionSpecial (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isCollectible (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.type (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.engine (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.rotationGroupIdx (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isInUnit (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getPersonalDiscountPrice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.iconContour (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getPerfectCrew (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.battleBoosters (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle._Vehicle__calcSellPrice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.repairCost (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.canNotBeSold (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isOnlyForClanWarsBattles (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.setupLayouts (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isRotationGroupLocked (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getMechanics (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isSeasonRent (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.discountPercentage (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isEarnCrystals (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getCrewWithoutAllSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isNationChangeAvailable (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.hasConsumables (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isAwaitingBattle (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle._parserOptDevs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isCustomizationEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.roleActionsLabels (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isReadyToFight (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isScout (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isRoleSlotExists (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.restorePrice (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getEliteStatusProgress (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getSimilarCrew (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isFreeXpReserve (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle._Vehicle__prbDispatcher (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.hasBonusCamo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.typeOfLockingArena (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getAutoUnlockedItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.rotationGroupNum (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isCrewLocked (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.longUserName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isXPToTman (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.setCustomState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isAutoEquipFull (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getVehicleMechanicItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isAmmoEmpty (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.removeOutfitForSeason (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.hasStyle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.hasRestoreCooldown (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.typeUserName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.hasBattleTurrets (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.currentSeasonRent (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getAllNationGroupVehs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.clearCustomState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle._Vehicle__getOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.rentLeftTime (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.mayPurchase (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.hasOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getRentPackagesInfo (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isFavorite (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getCrewWithoutSelectedSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isInfiniteRotationGroup (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.iconSmall (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.VEHICLE_STATE_LEVEL (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.hasLockMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isObserver (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isRecentlyRestored (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.hasRentPackages (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getTankmanIDBySlotIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.rotationBattlesLeft (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.unlockedBy (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.canTradeIn (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isExternalRent (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isBroken (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.maxRentDuration (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.crew (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isAmmoFullInSetups (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isRented (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getAnchorBySlotId (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isAutoEquip (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isSecret (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.ammoMinSize (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isCrewFullyTrained (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isForbiddenToBattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isCrewHidden (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isRestorePossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.iconUniqueLight (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.postProgressionAvailability (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.dailyXPFactor (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isAmmoNotFullInSetups (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.rentCompensation (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isOnlyForMapsTrainingBattles (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isExcludedFromSandbox (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getUnlocksDescr (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isPremiumIGR (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.name (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isTelecomDealOver (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isReadyToPrebattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.level (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.canTradeOff (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.hasOptionalDevices (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getRentPackage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getCrystalsEarnedInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isPreviewAllowed (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isAutoRentStyle (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isPremium (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.hasLimitedRestore (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isFreeExchange (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.groupIDs (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isTelecom (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.tradeInBuyPrice (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.rentExpiryTime (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getUnlocksDescrs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.rentLeftBattles (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isUnique (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isTradeInAvailable (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.hasModulesToSelect (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.health (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isSetupSwitchActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.setCustomOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.invID (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.rentalIsOver (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle._calcDefaultSellPrice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.ammoMaxSize (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.rentLeftWins (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle._Vehicle__getCustomOutfitComponent (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isRentable (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getTankmanBySlotIdx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.hasShells (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle._getDescriptor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.createAppliedOutfits (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getUnlockDescrByIntCD (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isFullyElite (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.modules (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.outfits (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getCrewWithSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.mayRestoreWithExchange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isDisabledForBuy (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isUnsuitableToQueue (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isAmmoCanSwitch (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle._Vehicle__getRentableState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.iconUnique (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.minRentDuration (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isAmmoFull (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getShopIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isAutoLoad (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.xp (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getAnyOutfitSeason (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.hasDisclaimer (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isInPrebattle (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isCustomStateSet (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.clearPostProgression (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.shells (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isDisabled (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.mayRestore (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isRentAvailable (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isCrewFull (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle._mayPurchase (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isAlive (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle._parseCompDescr (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.compactDescr (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.battleAbilities (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isElite (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isSpecial (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isUnrecoverable (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isAutoBattleBoosterEquip (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isOutfitLocked (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle._Vehicle__getCrewSkills (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.fuelTank (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle._Vehicle__hasModulesToSelect (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.fullDescription (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.rentPackages (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.copyCrew (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getDisclaimerTag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getC11nItemNoveltyCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.crewIndices (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle._sortByType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.hasCrew (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isOptionalDevicesLocked (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isProgressionDecalsOnly (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isEquipmentLocked (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getCustomState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.calcCrewBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isDisabledInPremIGR (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isOnlyForComp7Battles (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isTrackWithinTrack (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.activeInNationGroup (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.modelState (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.role (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isModeHidden (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.minRentPrice (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getCrewBySkillLevels (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isDisabledInRoaming (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getRentPackageActionPrc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isRoleSlotActive (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle._Vehicle__getStateLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.icon (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.userName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isOnlyForEventBattles (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.installPostProgression (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.shortUserName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.rentExpiryState (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.getBonusCamo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.Vehicle.isRotationApplied (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver - **IMPORTS** -> helpers.i18n (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.IItemsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.IItemsCache.items (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.IItemsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.IItemsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.IItemsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver - **IMPORTS** -> gui.prb_control.prb_getters (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver - **INHERITS** -> gui.Scaleform.daapi.view.meta.CrewOperationsPopOverMeta.CrewOperationsPopOverMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver._CrewOperationsPopOver__getInitCrewOperationObject (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver._CrewOperationsPopOver__getReturnOperationData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver._CrewOperationsPopOver__processReturnCrew (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver._CrewOperationsPopOver__autoReturnToggleSwitch (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver._CrewOperationsPopOver__getRetrainOperationData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver._CrewOperationsPopOver__update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver._CrewOperationsPopOver__isNotEnoughSpaceInBarrack (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver._CrewOperationsPopOver__unloadCrew (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver.onToggleClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver._CrewOperationsPopOver__getDropInBarrackOperationData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver.onWindowClose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver._CrewOperationsPopOver__unitMgrOnUnitLeft (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver._destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver.onInventoryUpdate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver.invokeOperation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver._CrewOperationsPopOver__isNoCrew (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CrewOperationsPopOver._CrewOperationsPopOver__isTopCrewForCurrentVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver - **IMPORTS** -> gui.shared.gui_items.items_actions.factory (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.CREW_OPERATIONS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.NotificationPriorityLevel - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.NotificationPriorityLevel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.NotificationPriorityLevel.convertFromNC (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.VehicleAutoReturnProcessor - **INHERITS** -> gui.shared.gui_items.processors.vehicle.VehicleSettingsProcessor (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.VehicleAutoReturnProcessor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.VehicleAutoReturnProcessor._successHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.VehicleAutoReturnProcessor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver.VehicleAutoReturnProcessor._errorHandler (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver - **EXPOSES_RUNTIME_INSTANCE** -> gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver - **IMPORTS** -> gui.shared.utils.decorators (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.crewOperations.CrewOperationsPopOver - **IMPORTS** -> BigWorld (Runtime module namespace reference)