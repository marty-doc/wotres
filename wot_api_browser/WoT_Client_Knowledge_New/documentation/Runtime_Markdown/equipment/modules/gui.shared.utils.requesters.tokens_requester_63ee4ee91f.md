# gui.shared.utils.requesters.tokens_requester

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.shared.utils.requesters.tokens_requester
- **Objects:** 148
- **Updated:** 2026-12-02 11:17:32

## Objects

### gui.shared.utils.requesters.tokens_requester

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/utils/requesters/tokens_requester.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "AbstractSyncDataRequester", 
    "BaseDelta", 
    "BigWorld", 
    "IGuiItemsFactory", 
    "ILobbyContext", 
    "ITokensRequester", 
    "LOOTBOX_TOKEN_PREFIX", 
    "QUEST_DELTAS_TOKENS_PROGRESS", 
    "QuestDeltasSettings", 
    "TOTAL_KEY", 
    "Token", 
    "TokensProgressDelta", 
    "TokensRequester", 
    "_logger", 
    "absolute_import", 
    "await_callback", 
    "dependency", 
    "functools", 
    "iteritems", 
    "logging", 
    "time", 
    "typing", 
    "viewitems", 
    "viewvalues", 
    "wg_async"
  ]
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.utils.requesters.tokens_requester.AbstractSyncDataRequester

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

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.utils.requesters.tokens_requester.AbstractSyncDataRequester._getDefaultDataValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.AbstractSyncDataRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.utils.requesters.tokens_requester.AbstractSyncDataRequester._preprocessValidData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.AbstractSyncDataRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.utils.requesters.tokens_requester.AbstractSyncDataRequester.getCacheValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.AbstractSyncDataRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.utils.requesters.tokens_requester.AbstractSyncDataRequester.getCacheValueByPath

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.AbstractSyncDataRequester"
}

**Additional Topics:** Client-Server Communication, File System and Packages, User Interface, Missions and Objectives

### gui.shared.utils.requesters.tokens_requester.BaseDelta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_getDataIterator", 
    "_getDefaultValue", 
    "_hasEntryChanged", 
    "_initializePrevValues", 
    "_removeOutdatedValues", 
    "clear", 
    "eventsCache", 
    "getPrevValue", 
    "hasDiff", 
    "update", 
    "updatePrevValueToCurrentValue"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.utils.requesters.tokens_requester.BaseDelta._getDataIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.BaseDelta"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.utils.requesters.tokens_requester.BaseDelta._getDefaultValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.BaseDelta"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.utils.requesters.tokens_requester.BaseDelta._hasEntryChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entryId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.BaseDelta"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.utils.requesters.tokens_requester.BaseDelta._initializePrevValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.BaseDelta"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.utils.requesters.tokens_requester.BaseDelta._removeOutdatedValues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.BaseDelta"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.utils.requesters.tokens_requester.BaseDelta.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.BaseDelta"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.utils.requesters.tokens_requester.BaseDelta.getPrevValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entryId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.BaseDelta"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.utils.requesters.tokens_requester.BaseDelta.hasDiff

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entryId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.BaseDelta"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.utils.requesters.tokens_requester.BaseDelta.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.BaseDelta"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.utils.requesters.tokens_requester.BaseDelta.updatePrevValueToCurrentValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entryId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.BaseDelta"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "clear", 
    "createAccountDossier", 
    "createBadge", 
    "createCustomization", 
    "createEquipment", 
    "createGuiItem", 
    "createGuiItemFromCompactDescr", 
    "createGuiItemsOfSameType", 
    "createLootBox", 
    "createModuleMechanicItem", 
    "createOptionalDevice", 
    "createOutfit", 
    "createShell", 
    "createTankman", 
    "createTankmanDossier", 
    "createVehPostProgression", 
    "createVehicle", 
    "createVehicleChassis", 
    "createVehicleDossier", 
    "createVehicleEngine", 
    "createVehicleFuelTank", 
    "createVehicleGun", 
    "createVehicleMechanicItem", 
    "createVehicleRadio", 
    "createVehicleTurret"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory.createAccountDossier

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory.createBadge

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory.createCustomization

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory"
}

**Additional Topics:** Client-Server Communication, Vehicle Customization, User Interface, Hangar and Garage

### gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory.createEquipment

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory.createGuiItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeIdx, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory.createGuiItemFromCompactDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compactDescr, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory.createGuiItemsOfSameType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeIdx, compactDecrs, proxy, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory.createLootBox

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, lootBoxID, lootBoxConfig, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory.createModuleMechanicItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mechanic, itemType, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory.createOptionalDevice

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory"
}

### gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory.createOutfit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory.createShell

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory"
}

**Additional Topics:** Ballistics and Shells, Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory.createTankman

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory.createTankmanDossier

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory.createVehPostProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehIntCD, state, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Progression and Economy

### gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory.createVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory.createVehicleChassis

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory.createVehicleDossier

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory.createVehicleEngine

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory.createVehicleFuelTank

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory"
}

**Additional Topics:** Vehicles, Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory.createVehicleGun

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory.createVehicleMechanicItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mechanic, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory.createVehicleRadio

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Vehicles

### gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory.createVehicleTurret

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Turrets and Guns

### gui.shared.utils.requesters.tokens_requester.ILobbyContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 38, 
  "attribute_names": [
    "addFightButtonConfirmator", 
    "addHeaderNavigationConfirmator", 
    "addPlatoonCreationConfirmator", 
    "clear", 
    "collectUiStats", 
    "deleteFightButtonConfirmator", 
    "deleteHeaderNavigationConfirmator", 
    "deletePlatoonCreationConfirmator", 
    "getArenaUniqueIDByClientID", 
    "getBattlesCount", 
    "getClanAbbrev", 
    "getClientIDByArenaUniqueID", 
    "getCredentials", 
    "getGuiCtx", 
    "getPeripheryName", 
    "getPlayerFullName", 
    "getRegionCode", 
    "getServerSettings", 
    "isAccountComplete", 
    "isAnotherPeriphery", 
    "isFightButtonPressPossible", 
    "isHeaderNavigationPossible", 
    "isPeripheryAvailable", 
    "isPlatoonCreationPossible", 
    "needLogUXEvents", 
    "onAccountBecomePlayer", 
    "onAccountShowGUI", 
    "onServerSettingsChanged", 
    "setAccountComplete", 
    "setCredentials", 
    "setServerSettings", 
    "update", 
    "updateBattlesCount", 
    "updateGuiCtx"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Missions and Objectives

### gui.shared.utils.requesters.tokens_requester.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Missions and Objectives

### gui.shared.utils.requesters.tokens_requester.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Missions and Objectives

### gui.shared.utils.requesters.tokens_requester.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Missions and Objectives

### gui.shared.utils.requesters.tokens_requester.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Missions and Objectives

### gui.shared.utils.requesters.tokens_requester.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.tokens_requester.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Missions and Objectives

### gui.shared.utils.requesters.tokens_requester.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Missions and Objectives

### gui.shared.utils.requesters.tokens_requester.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Missions and Objectives

### gui.shared.utils.requesters.tokens_requester.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Missions and Objectives

### gui.shared.utils.requesters.tokens_requester.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Battle Logic, User Interface, Localization and Text

### gui.shared.utils.requesters.tokens_requester.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Localization and Text

### gui.shared.utils.requesters.tokens_requester.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Client-Server Communication, User Interface, Localization and Text

### gui.shared.utils.requesters.tokens_requester.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Battle Logic, User Interface, Localization and Text

### gui.shared.utils.requesters.tokens_requester.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Missions and Objectives

### gui.shared.utils.requesters.tokens_requester.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Missions and Objectives

### gui.shared.utils.requesters.tokens_requester.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Missions and Objectives

### gui.shared.utils.requesters.tokens_requester.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Missions and Objectives

### gui.shared.utils.requesters.tokens_requester.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Missions and Objectives

### gui.shared.utils.requesters.tokens_requester.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Missions and Objectives

### gui.shared.utils.requesters.tokens_requester.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Missions and Objectives

### gui.shared.utils.requesters.tokens_requester.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Missions and Objectives

### gui.shared.utils.requesters.tokens_requester.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Missions and Objectives

### gui.shared.utils.requesters.tokens_requester.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Missions and Objectives

### gui.shared.utils.requesters.tokens_requester.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Missions and Objectives

### gui.shared.utils.requesters.tokens_requester.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Missions and Objectives

### gui.shared.utils.requesters.tokens_requester.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.tokens_requester.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Localization and Text

### gui.shared.utils.requesters.tokens_requester.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Missions and Objectives

### gui.shared.utils.requesters.tokens_requester.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Missions and Objectives

### gui.shared.utils.requesters.tokens_requester.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Missions and Objectives

### gui.shared.utils.requesters.tokens_requester.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Missions and Objectives

### gui.shared.utils.requesters.tokens_requester.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Missions and Objectives

### gui.shared.utils.requesters.tokens_requester.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Missions and Objectives

### gui.shared.utils.requesters.tokens_requester.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Localization and Text

### gui.shared.utils.requesters.tokens_requester.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Missions and Objectives

### gui.shared.utils.requesters.tokens_requester.ITokensRequester

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "getAttemptsAfterGuaranteedRewards", 
    "getFreeLootBoxes", 
    "getLastViewedProgress", 
    "getLootBoxByID", 
    "getLootBoxByTokenID", 
    "getLootBoxRerollHistory", 
    "getLootBoxes", 
    "getLootBoxesCountByType", 
    "getLootBoxesStats", 
    "getRerollState", 
    "getToken", 
    "getTokenCount", 
    "getTokenExpiryTime", 
    "getTokenInfo", 
    "getTokens", 
    "getTokensByPrefixAndPostfix", 
    "hasTokenCountChanged", 
    "isTokenAvailable", 
    "markTokenProgressAsViewed", 
    "onDisconnected"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.utils.requesters.tokens_requester.ITokensRequester.getAttemptsAfterGuaranteedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, box)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.ITokensRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Progression and Economy

### gui.shared.utils.requesters.tokens_requester.ITokensRequester.getFreeLootBoxes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.ITokensRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.utils.requesters.tokens_requester.ITokensRequester.getLastViewedProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.ITokensRequester"
}

**Additional Topics:** User Interface, Client-Server Communication, Missions and Objectives

### gui.shared.utils.requesters.tokens_requester.ITokensRequester.getLootBoxByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, boxID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.ITokensRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.utils.requesters.tokens_requester.ITokensRequester.getLootBoxByTokenID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.ITokensRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.utils.requesters.tokens_requester.ITokensRequester.getLootBoxRerollHistory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.ITokensRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.utils.requesters.tokens_requester.ITokensRequester.getLootBoxes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.ITokensRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.utils.requesters.tokens_requester.ITokensRequester.getLootBoxesCountByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.ITokensRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.utils.requesters.tokens_requester.ITokensRequester.getLootBoxesStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.ITokensRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.utils.requesters.tokens_requester.ITokensRequester.getRerollState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, boxID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.ITokensRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.utils.requesters.tokens_requester.ITokensRequester.getToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.ITokensRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.utils.requesters.tokens_requester.ITokensRequester.getTokenCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.ITokensRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.utils.requesters.tokens_requester.ITokensRequester.getTokenExpiryTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.ITokensRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.utils.requesters.tokens_requester.ITokensRequester.getTokenInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.ITokensRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.utils.requesters.tokens_requester.ITokensRequester.getTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.ITokensRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.utils.requesters.tokens_requester.ITokensRequester.getTokensByPrefixAndPostfix

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.ITokensRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.utils.requesters.tokens_requester.ITokensRequester.hasTokenCountChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.ITokensRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.utils.requesters.tokens_requester.ITokensRequester.isTokenAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.ITokensRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.utils.requesters.tokens_requester.ITokensRequester.markTokenProgressAsViewed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.ITokensRequester"
}

**Additional Topics:** User Interface, Client-Server Communication, Missions and Objectives

### gui.shared.utils.requesters.tokens_requester.ITokensRequester.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.ITokensRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.utils.requesters.tokens_requester.LOOTBOX_TOKEN_PREFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

lootBox:

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.utils.requesters.tokens_requester.QUEST_DELTAS_TOKENS_PROGRESS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

tokensProgress

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.utils.requesters.tokens_requester.QuestDeltasSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_saveToSettings"
  ], 
  "bases": [
    "UserDict.IterableUserDict"
  ]
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Resources and Configuration

### gui.shared.utils.requesters.tokens_requester.QuestDeltasSettings._saveToSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.QuestDeltasSettings"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Resources and Configuration

### gui.shared.utils.requesters.tokens_requester.TOTAL_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

total

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.utils.requesters.tokens_requester.Token

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Token(expireTime, count)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "count", 
    "expireTime"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.utils.requesters.tokens_requester.Token._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.Token"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.utils.requesters.tokens_requester.Token._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new Token object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.Token"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.utils.requesters.tokens_requester.Token._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new Token object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.Token"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.utils.requesters.tokens_requester.Token.count

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.tokens_requester.Token"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.utils.requesters.tokens_requester.Token.expireTime

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.shared.utils.requesters.tokens_requester.Token"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.utils.requesters.tokens_requester.TokensProgressDelta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getDataIterator", 
    "_getDefaultValue"
  ], 
  "bases": [
    "gui.shared.utils.requesters.common.BaseDelta"
  ]
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.utils.requesters.tokens_requester.TokensProgressDelta._getDataIterator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.TokensProgressDelta"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.utils.requesters.tokens_requester.TokensProgressDelta._getDefaultValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.TokensProgressDelta"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.utils.requesters.tokens_requester.TokensRequester

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "_TokensRequester__clearLootBoxes", 
    "_TokensRequester__createLootBoxes", 
    "_TokensRequester__requestTokensCache", 
    "_TokensRequester__updateLootBoxes", 
    "_preprocessValidData", 
    "_requestCache", 
    "clear", 
    "getAttemptsAfterGuaranteedRewards", 
    "getAttemptsAfterRewardsWithBonusProbability", 
    "getFreeLootBoxes", 
    "getLastViewedProgress", 
    "getLootBoxByID", 
    "getLootBoxByTokenID", 
    "getLootBoxRerollHistory", 
    "getLootBoxes", 
    "getLootBoxesCountByType", 
    "getLootBoxesStats", 
    "getRerollState", 
    "getToken", 
    "getTokenCount", 
    "getTokenExpiryTime", 
    "getTokenInfo", 
    "getTokens", 
    "getTokensByPrefixAndPostfix", 
    "hasTokenCountChanged", 
    "isTokenAvailable", 
    "itemsFactory", 
    "lobbyContext", 
    "markTokenProgressAsViewed", 
    "onDisconnected", 
    "updateAllLootBoxes"
  ], 
  "bases": [
    "gui.shared.utils.requesters.abstract.AbstractSyncDataRequester", 
    "skeletons.gui.shared.utils.requesters.ITokensRequester"
  ]
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.utils.requesters.tokens_requester.TokensRequester._TokensRequester__clearLootBoxes

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.TokensRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.utils.requesters.tokens_requester.TokensRequester._TokensRequester__createLootBoxes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.TokensRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.utils.requesters.tokens_requester.TokensRequester._TokensRequester__requestTokensCache

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.TokensRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.utils.requesters.tokens_requester.TokensRequester._TokensRequester__updateLootBoxes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokensCache, rerollHistory)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.TokensRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.utils.requesters.tokens_requester.TokensRequester._preprocessValidData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.TokensRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Platform and System Integration

### gui.shared.utils.requesters.tokens_requester.TokensRequester._requestCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.TokensRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.utils.requesters.tokens_requester.TokensRequester.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.TokensRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.utils.requesters.tokens_requester.TokensRequester.getAttemptsAfterGuaranteedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, box)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.TokensRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Progression and Economy

### gui.shared.utils.requesters.tokens_requester.TokensRequester.getAttemptsAfterRewardsWithBonusProbability

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, box)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.TokensRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives, Progression and Economy

### gui.shared.utils.requesters.tokens_requester.TokensRequester.getFreeLootBoxes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.TokensRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.utils.requesters.tokens_requester.TokensRequester.getLastViewedProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.TokensRequester"
}

**Additional Topics:** User Interface, Client-Server Communication, Missions and Objectives

### gui.shared.utils.requesters.tokens_requester.TokensRequester.getLootBoxByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, boxID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.TokensRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.utils.requesters.tokens_requester.TokensRequester.getLootBoxByTokenID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.TokensRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.utils.requesters.tokens_requester.TokensRequester.getLootBoxRerollHistory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.TokensRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.utils.requesters.tokens_requester.TokensRequester.getLootBoxes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.TokensRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.utils.requesters.tokens_requester.TokensRequester.getLootBoxesCountByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.TokensRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.utils.requesters.tokens_requester.TokensRequester.getLootBoxesStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.TokensRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.utils.requesters.tokens_requester.TokensRequester.getRerollState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, boxID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.TokensRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.utils.requesters.tokens_requester.TokensRequester.getToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.TokensRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.utils.requesters.tokens_requester.TokensRequester.getTokenCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.TokensRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.utils.requesters.tokens_requester.TokensRequester.getTokenExpiryTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.TokensRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.utils.requesters.tokens_requester.TokensRequester.getTokenInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.TokensRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.utils.requesters.tokens_requester.TokensRequester.getTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.TokensRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.utils.requesters.tokens_requester.TokensRequester.getTokensByPrefixAndPostfix

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.TokensRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.utils.requesters.tokens_requester.TokensRequester.hasTokenCountChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.TokensRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.utils.requesters.tokens_requester.TokensRequester.isTokenAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.TokensRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.utils.requesters.tokens_requester.TokensRequester.markTokenProgressAsViewed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.TokensRequester"
}

**Additional Topics:** User Interface, Client-Server Communication, Missions and Objectives

### gui.shared.utils.requesters.tokens_requester.TokensRequester.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.TokensRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.utils.requesters.tokens_requester.TokensRequester.updateAllLootBoxes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.shared.utils.requesters.tokens_requester.TokensRequester"
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.utils.requesters.tokens_requester._logger

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Client-Server Communication, User Interface, Logging and Diagnostics, Missions and Objectives

### gui.shared.utils.requesters.tokens_requester.await_callback

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface, Missions and Objectives

### gui.shared.utils.requesters.tokens_requester.iteritems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

### gui.shared.utils.requesters.tokens_requester.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Client-Server Communication, Missions and Objectives

### gui.shared.utils.requesters.tokens_requester.viewvalues

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Client-Server Communication, Missions and Objectives

### gui.shared.utils.requesters.tokens_requester.wg_async

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, User Interface, Missions and Objectives

## Relationships

- gui.shared.utils.requesters.tokens_requester.BaseDelta - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.utils.requesters.tokens_requester.BaseDelta - **DECLARES_METHOD** -> gui.shared.utils.requesters.tokens_requester.BaseDelta._removeOutdatedValues (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.BaseDelta - **DECLARES_METHOD** -> gui.shared.utils.requesters.tokens_requester.BaseDelta.updatePrevValueToCurrentValue (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.BaseDelta - **DECLARES_METHOD** -> gui.shared.utils.requesters.tokens_requester.BaseDelta._hasEntryChanged (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.BaseDelta - **DECLARES_METHOD** -> gui.shared.utils.requesters.tokens_requester.BaseDelta.clear (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.BaseDelta - **DECLARES_METHOD** -> gui.shared.utils.requesters.tokens_requester.BaseDelta.hasDiff (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.BaseDelta - **DECLARES_METHOD** -> gui.shared.utils.requesters.tokens_requester.BaseDelta.getPrevValue (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.BaseDelta - **DECLARES_METHOD** -> gui.shared.utils.requesters.tokens_requester.BaseDelta.update (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.BaseDelta - **DECLARES_METHOD** -> gui.shared.utils.requesters.tokens_requester.BaseDelta._getDefaultValue (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.BaseDelta - **DECLARES_METHOD** -> gui.shared.utils.requesters.tokens_requester.BaseDelta._initializePrevValues (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.BaseDelta - **DECLARES_METHOD** -> gui.shared.utils.requesters.tokens_requester.BaseDelta._getDataIterator (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.QuestDeltasSettings - **INHERITS** -> UserDict.IterableUserDict (Runtime class __bases__)
- gui.shared.utils.requesters.tokens_requester.QuestDeltasSettings - **DECLARES_METHOD** -> gui.shared.utils.requesters.tokens_requester.QuestDeltasSettings._saveToSettings (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.shared.utils.requesters.tokens_requester - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.shared.utils.requesters.tokens_requester.Token - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.shared.utils.requesters.tokens_requester.Token - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.tokens_requester.Token.count (Runtime property descriptor)
- gui.shared.utils.requesters.tokens_requester.Token - **DECLARES_METHOD** -> gui.shared.utils.requesters.tokens_requester.Token._make (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.Token - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.tokens_requester.Token.expireTime (Runtime property descriptor)
- gui.shared.utils.requesters.tokens_requester.Token - **DECLARES_METHOD** -> gui.shared.utils.requesters.tokens_requester.Token._replace (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.Token - **DECLARES_METHOD** -> gui.shared.utils.requesters.tokens_requester.Token._asdict (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.TokensRequester - **INHERITS** -> gui.shared.utils.requesters.abstract.AbstractSyncDataRequester (Runtime class __bases__)
- gui.shared.utils.requesters.tokens_requester.TokensRequester - **INHERITS** -> skeletons.gui.shared.utils.requesters.ITokensRequester (Runtime class __bases__)
- gui.shared.utils.requesters.tokens_requester.TokensRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.tokens_requester.TokensRequester.isTokenAvailable (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.TokensRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.tokens_requester.TokensRequester.getFreeLootBoxes (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.TokensRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.tokens_requester.TokensRequester._TokensRequester__requestTokensCache (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.TokensRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.tokens_requester.TokensRequester.getLootBoxesCountByType (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.TokensRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.tokens_requester.TokensRequester.getTokenCount (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.TokensRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.tokens_requester.TokensRequester.getTokenExpiryTime (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.TokensRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.tokens_requester.TokensRequester._requestCache (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.TokensRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.tokens_requester.TokensRequester.getAttemptsAfterRewardsWithBonusProbability (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.TokensRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.tokens_requester.TokensRequester._TokensRequester__createLootBoxes (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.TokensRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.tokens_requester.TokensRequester.getAttemptsAfterGuaranteedRewards (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.TokensRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.tokens_requester.TokensRequester.getTokens (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.TokensRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.tokens_requester.TokensRequester._TokensRequester__updateLootBoxes (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.TokensRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.tokens_requester.TokensRequester.getRerollState (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.TokensRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.tokens_requester.TokensRequester.hasTokenCountChanged (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.TokensRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.tokens_requester.TokensRequester.getLootBoxByTokenID (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.TokensRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.tokens_requester.TokensRequester.onDisconnected (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.TokensRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.tokens_requester.TokensRequester.getToken (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.TokensRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.tokens_requester.TokensRequester.getLootBoxByID (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.TokensRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.tokens_requester.TokensRequester._TokensRequester__clearLootBoxes (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.TokensRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.tokens_requester.TokensRequester.getTokensByPrefixAndPostfix (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.TokensRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.tokens_requester.TokensRequester.clear (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.TokensRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.tokens_requester.TokensRequester.getLootBoxes (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.TokensRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.tokens_requester.TokensRequester.updateAllLootBoxes (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.TokensRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.tokens_requester.TokensRequester.markTokenProgressAsViewed (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.TokensRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.tokens_requester.TokensRequester.getTokenInfo (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.TokensRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.tokens_requester.TokensRequester.getLastViewedProgress (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.TokensRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.tokens_requester.TokensRequester._preprocessValidData (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.TokensRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.tokens_requester.TokensRequester.getLootBoxRerollHistory (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.TokensRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.tokens_requester.TokensRequester.getLootBoxesStats (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory.createVehPostProgression (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory.createOutfit (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory.createVehicleMechanicItem (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory.createTankmanDossier (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory.createVehicleEngine (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory.createOptionalDevice (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory.createCustomization (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory.createVehicleChassis (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory.createTankman (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory.createBadge (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory.createGuiItemFromCompactDescr (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory.createVehicleGun (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory.createLootBox (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory.createVehicleDossier (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory.createVehicle (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory.clear (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory.createGuiItem (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory.createAccountDossier (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory.createVehicleTurret (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory.createEquipment (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory.createVehicleFuelTank (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory.createGuiItemsOfSameType (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory.createModuleMechanicItem (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory.createShell (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory - **DECLARES_METHOD** -> gui.shared.utils.requesters.tokens_requester.IGuiItemsFactory.createVehicleRadio (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.shared.utils.requesters.tokens_requester.ILobbyContext - **DECLARES_METHOD** -> gui.shared.utils.requesters.tokens_requester.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.ILobbyContext - **DECLARES_METHOD** -> gui.shared.utils.requesters.tokens_requester.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.ILobbyContext - **DECLARES_METHOD** -> gui.shared.utils.requesters.tokens_requester.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.ILobbyContext - **DECLARES_METHOD** -> gui.shared.utils.requesters.tokens_requester.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.ILobbyContext - **DECLARES_METHOD** -> gui.shared.utils.requesters.tokens_requester.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.ILobbyContext - **DECLARES_METHOD** -> gui.shared.utils.requesters.tokens_requester.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.ILobbyContext - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.tokens_requester.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.shared.utils.requesters.tokens_requester.ILobbyContext - **DECLARES_METHOD** -> gui.shared.utils.requesters.tokens_requester.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.ILobbyContext - **DECLARES_METHOD** -> gui.shared.utils.requesters.tokens_requester.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.ILobbyContext - **DECLARES_METHOD** -> gui.shared.utils.requesters.tokens_requester.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.ILobbyContext - **DECLARES_METHOD** -> gui.shared.utils.requesters.tokens_requester.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.ILobbyContext - **DECLARES_METHOD** -> gui.shared.utils.requesters.tokens_requester.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.ILobbyContext - **DECLARES_METHOD** -> gui.shared.utils.requesters.tokens_requester.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.ILobbyContext - **DECLARES_METHOD** -> gui.shared.utils.requesters.tokens_requester.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.ILobbyContext - **DECLARES_METHOD** -> gui.shared.utils.requesters.tokens_requester.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.ILobbyContext - **DECLARES_METHOD** -> gui.shared.utils.requesters.tokens_requester.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.ILobbyContext - **DECLARES_METHOD** -> gui.shared.utils.requesters.tokens_requester.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.ILobbyContext - **DECLARES_METHOD** -> gui.shared.utils.requesters.tokens_requester.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.ILobbyContext - **DECLARES_METHOD** -> gui.shared.utils.requesters.tokens_requester.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.ILobbyContext - **DECLARES_METHOD** -> gui.shared.utils.requesters.tokens_requester.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.ILobbyContext - **DECLARES_METHOD** -> gui.shared.utils.requesters.tokens_requester.ILobbyContext.update (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.ILobbyContext - **DECLARES_METHOD** -> gui.shared.utils.requesters.tokens_requester.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.ILobbyContext - **DECLARES_METHOD** -> gui.shared.utils.requesters.tokens_requester.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.ILobbyContext - **DECLARES_METHOD** -> gui.shared.utils.requesters.tokens_requester.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.ILobbyContext - **DECLARES_METHOD** -> gui.shared.utils.requesters.tokens_requester.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.ILobbyContext - **DECLARES_METHOD** -> gui.shared.utils.requesters.tokens_requester.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.ILobbyContext - **DECLARES_METHOD** -> gui.shared.utils.requesters.tokens_requester.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.ILobbyContext - **DECLARES_METHOD** -> gui.shared.utils.requesters.tokens_requester.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.ILobbyContext - **DECLARES_METHOD** -> gui.shared.utils.requesters.tokens_requester.ILobbyContext.clear (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.ILobbyContext - **DECLARES_METHOD** -> gui.shared.utils.requesters.tokens_requester.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.ILobbyContext - **DECLARES_METHOD** -> gui.shared.utils.requesters.tokens_requester.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.ILobbyContext - **DECLARES_PROPERTY** -> gui.shared.utils.requesters.tokens_requester.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.shared.utils.requesters.tokens_requester.ILobbyContext - **DECLARES_METHOD** -> gui.shared.utils.requesters.tokens_requester.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.AbstractSyncDataRequester - **INHERITS** -> gui.shared.utils.requesters.abstract.AbstractRequester (Runtime class __bases__)
- gui.shared.utils.requesters.tokens_requester.AbstractSyncDataRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.tokens_requester.AbstractSyncDataRequester.getCacheValue (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.AbstractSyncDataRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.tokens_requester.AbstractSyncDataRequester.getCacheValueByPath (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.AbstractSyncDataRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.tokens_requester.AbstractSyncDataRequester._preprocessValidData (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.AbstractSyncDataRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.tokens_requester.AbstractSyncDataRequester._getDefaultDataValue (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.shared.utils.requesters.tokens_requester.ITokensRequester - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.shared.utils.requesters.tokens_requester.ITokensRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.tokens_requester.ITokensRequester.isTokenAvailable (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.ITokensRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.tokens_requester.ITokensRequester.getTokens (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.ITokensRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.tokens_requester.ITokensRequester.getRerollState (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.ITokensRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.tokens_requester.ITokensRequester.getAttemptsAfterGuaranteedRewards (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.ITokensRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.tokens_requester.ITokensRequester.hasTokenCountChanged (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.ITokensRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.tokens_requester.ITokensRequester.getLootBoxByTokenID (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.ITokensRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.tokens_requester.ITokensRequester.getToken (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.ITokensRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.tokens_requester.ITokensRequester.getFreeLootBoxes (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.ITokensRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.tokens_requester.ITokensRequester.onDisconnected (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.ITokensRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.tokens_requester.ITokensRequester.getLootBoxesCountByType (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.ITokensRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.tokens_requester.ITokensRequester.getTokenExpiryTime (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.ITokensRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.tokens_requester.ITokensRequester.getTokenCount (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.ITokensRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.tokens_requester.ITokensRequester.getLootBoxByID (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.ITokensRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.tokens_requester.ITokensRequester.getLootBoxesStats (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.ITokensRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.tokens_requester.ITokensRequester.getTokensByPrefixAndPostfix (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.ITokensRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.tokens_requester.ITokensRequester.getLootBoxes (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.ITokensRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.tokens_requester.ITokensRequester.markTokenProgressAsViewed (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.ITokensRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.tokens_requester.ITokensRequester.getTokenInfo (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.ITokensRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.tokens_requester.ITokensRequester.getLastViewedProgress (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.ITokensRequester - **DECLARES_METHOD** -> gui.shared.utils.requesters.tokens_requester.ITokensRequester.getLootBoxRerollHistory (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.TokensProgressDelta - **INHERITS** -> gui.shared.utils.requesters.common.BaseDelta (Runtime class __bases__)
- gui.shared.utils.requesters.tokens_requester.TokensProgressDelta - **DECLARES_METHOD** -> gui.shared.utils.requesters.tokens_requester.TokensProgressDelta._getDefaultValue (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester.TokensProgressDelta - **DECLARES_METHOD** -> gui.shared.utils.requesters.tokens_requester.TokensProgressDelta._getDataIterator (Runtime class dictionary)
- gui.shared.utils.requesters.tokens_requester - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.shared.utils.requesters.tokens_requester - **IMPORTS** -> functools (Runtime module namespace reference)
- gui.shared.utils.requesters.tokens_requester - **IMPORTS** -> time (Runtime module namespace reference)
- gui.shared.utils.requesters.tokens_requester - **IMPORTS** -> BigWorld (Runtime module namespace reference)