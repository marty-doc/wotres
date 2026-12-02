# gui.impl.lobby.currency_reserves.helpers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.impl.lobby.currency_reserves.helpers
- **Objects:** 97
- **Updated:** 2026-12-02 11:11:41

## Objects

### gui.impl.lobby.currency_reserves.helpers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/currency_reserves/helpers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "AccountCommands", 
    "BigWorld", 
    "CREDITS_VALUE_KEY", 
    "FREE_XP_VALUE_KEY", 
    "GOLD_VALUE_KEY", 
    "IItemsCache", 
    "ILobbyContext", 
    "PiggyBankConstants", 
    "REQ_CRITERIA", 
    "_getCurrentReserves", 
    "_logger", 
    "_onCmdResponseReceived", 
    "absolute_import", 
    "dependency", 
    "getDeltaTimeHelper", 
    "getFreeXpEarningVehicles", 
    "getOpenTimeHelper", 
    "isFreeXpReserveLimitReached", 
    "logging", 
    "setCreditsReserveDev", 
    "setFreeXPReserveDev", 
    "setGoldReserveDev", 
    "setReservesPiggyBankDev", 
    "smashPiggyBankDev", 
    "time_utils"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.currency_reserves.helpers.CREDITS_VALUE_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

credits

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Progression and Economy, User Interface

### gui.impl.lobby.currency_reserves.helpers.FREE_XP_VALUE_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

freeXP

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.currency_reserves.helpers.GOLD_VALUE_KEY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

gold

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.currency_reserves.helpers.IItemsCache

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

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.currency_reserves.helpers.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.currency_reserves.helpers.IItemsCache"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.currency_reserves.helpers.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.helpers.IItemsCache"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.currency_reserves.helpers.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.helpers.IItemsCache"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.currency_reserves.helpers.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.currency_reserves.helpers.IItemsCache"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.currency_reserves.helpers.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.helpers.IItemsCache"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.currency_reserves.helpers.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.helpers.IItemsCache"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.currency_reserves.helpers.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.currency_reserves.helpers.IItemsCache"
}

**Additional Topics:** Client-Server Communication, User Interface, Progression and Economy

### gui.impl.lobby.currency_reserves.helpers.ILobbyContext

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

**Additional Topics:** User Interface, Localization and Text, Progression and Economy

### gui.impl.lobby.currency_reserves.helpers.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.helpers.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Progression and Economy

### gui.impl.lobby.currency_reserves.helpers.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.helpers.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Progression and Economy

### gui.impl.lobby.currency_reserves.helpers.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.helpers.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Progression and Economy

### gui.impl.lobby.currency_reserves.helpers.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.helpers.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Progression and Economy

### gui.impl.lobby.currency_reserves.helpers.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.currency_reserves.helpers.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Progression and Economy

### gui.impl.lobby.currency_reserves.helpers.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.helpers.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Progression and Economy

### gui.impl.lobby.currency_reserves.helpers.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.helpers.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Progression and Economy

### gui.impl.lobby.currency_reserves.helpers.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.helpers.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Progression and Economy

### gui.impl.lobby.currency_reserves.helpers.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.helpers.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Localization and Text

### gui.impl.lobby.currency_reserves.helpers.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.helpers.ILobbyContext"
}

**Additional Topics:** Battle Logic, User Interface, Localization and Text, Progression and Economy

### gui.impl.lobby.currency_reserves.helpers.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.helpers.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, User Interface, Localization and Text, Progression and Economy

### gui.impl.lobby.currency_reserves.helpers.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.helpers.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Localization and Text

### gui.impl.lobby.currency_reserves.helpers.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.helpers.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Progression and Economy

### gui.impl.lobby.currency_reserves.helpers.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.helpers.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Progression and Economy

### gui.impl.lobby.currency_reserves.helpers.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.helpers.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Progression and Economy

### gui.impl.lobby.currency_reserves.helpers.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.helpers.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Progression and Economy

### gui.impl.lobby.currency_reserves.helpers.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.helpers.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Progression and Economy

### gui.impl.lobby.currency_reserves.helpers.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.helpers.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Progression and Economy

### gui.impl.lobby.currency_reserves.helpers.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.helpers.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Progression and Economy

### gui.impl.lobby.currency_reserves.helpers.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.helpers.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Progression and Economy

### gui.impl.lobby.currency_reserves.helpers.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.helpers.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Progression and Economy

### gui.impl.lobby.currency_reserves.helpers.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.helpers.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Progression and Economy

### gui.impl.lobby.currency_reserves.helpers.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.helpers.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Progression and Economy

### gui.impl.lobby.currency_reserves.helpers.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.helpers.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Progression and Economy

### gui.impl.lobby.currency_reserves.helpers.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.currency_reserves.helpers.ILobbyContext"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text, Progression and Economy

### gui.impl.lobby.currency_reserves.helpers.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.helpers.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Progression and Economy

### gui.impl.lobby.currency_reserves.helpers.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.helpers.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Progression and Economy

### gui.impl.lobby.currency_reserves.helpers.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.helpers.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Progression and Economy

### gui.impl.lobby.currency_reserves.helpers.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.helpers.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Progression and Economy

### gui.impl.lobby.currency_reserves.helpers.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.helpers.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Progression and Economy

### gui.impl.lobby.currency_reserves.helpers.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.helpers.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Progression and Economy

### gui.impl.lobby.currency_reserves.helpers.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.helpers.ILobbyContext"
}

**Additional Topics:** Battle Logic, User Interface, Localization and Text, Progression and Economy

### gui.impl.lobby.currency_reserves.helpers.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.helpers.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text, Progression and Economy

### gui.impl.lobby.currency_reserves.helpers.PiggyBankConstants

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "FREE_XP_MAX_AMOUNT", 
    "MAX_AMOUNT", 
    "OPEN_SOON_THRESHOLD_DEFAULT", 
    "PIGGY_BANK", 
    "SMASH_MAX_DELAY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "ALL", 
    "ARTEFACT", 
    "BADGE", 
    "BATTLE_BOOSTER", 
    "BOOSTER", 
    "COLLECTIBLE", 
    "CREW_ITEM", 
    "CREW_SKINS", 
    "CUSTOM", 
    "CUSTOMIZATION", 
    "DEMOUNT_KIT", 
    "DISCLOSABLE", 
    "DISCOUNT_BUY", 
    "DISCOUNT_SELL", 
    "EMPTY", 
    "EQUIPMENT", 
    "HIDDEN", 
    "INNATION_IDS", 
    "INVENTORY", 
    "INVENTORY_OR_UNLOCKED", 
    "IN_CD_LIST", 
    "IN_OWNERSHIP", 
    "ITEM_TYPES", 
    "ITEM_TYPES_NAMES", 
    "MENTORING_LICENSE", 
    "NATIONS", 
    "NONE", 
    "OPTIONAL_DEVICE", 
    "RECERTIFICATION_FORM", 
    "RECRUIT", 
    "REMOVABLE", 
    "SECRET", 
    "SHELL", 
    "TANKMAN", 
    "TYPE_CRITERIA", 
    "UNLOCKED", 
    "VEHICLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA.ALL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA.ARTEFACT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA.BADGE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA.BATTLE_BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA"
}

**Additional Topics:** Battle Logic, User Interface, Progression and Economy

### gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA.BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA.COLLECTIBLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA.CREW_ITEM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, User Interface, Progression and Economy

### gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA.CREW_SKINS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, User Interface, Progression and Economy

### gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA.CUSTOM

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (predicate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA.CUSTOMIZATION

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage, Progression and Economy

### gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA.DEMOUNT_KIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA.DISCLOSABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA.DISCOUNT_BUY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA.DISCOUNT_SELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA.EMPTY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA.EQUIPMENT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA.HIDDEN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA.INNATION_IDS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (innationIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA.INVENTORY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA.INVENTORY_OR_UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA.IN_CD_LIST

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA.IN_OWNERSHIP

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA.ITEM_TYPES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA.ITEM_TYPES_NAMES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA.MENTORING_LICENSE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA.NATIONS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA.NONE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA.OPTIONAL_DEVICE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA.RECERTIFICATION_FORM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA.RECRUIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA.REMOVABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA.SECRET

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA.SHELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA"
}

**Additional Topics:** Ballistics and Shells, User Interface, Progression and Economy

### gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA.TANKMAN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA.TYPE_CRITERIA

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsTypeID, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA.UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA.VEHICLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.currency_reserves.helpers._getCurrentReserves

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.currency_reserves.helpers._logger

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

**Additional Topics:** User Interface, Logging and Diagnostics, Progression and Economy

### gui.impl.lobby.currency_reserves.helpers._onCmdResponseReceived

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, User Interface, Progression and Economy

### gui.impl.lobby.currency_reserves.helpers.getDeltaTimeHelper

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (config, data)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.currency_reserves.helpers.getFreeXpEarningVehicles

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.currency_reserves.helpers.getOpenTimeHelper

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (config, data)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.currency_reserves.helpers.isFreeXpReserveLimitReached

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.currency_reserves.helpers.setCreditsReserveDev

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (creditsVal)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Progression and Economy, User Interface

### gui.impl.lobby.currency_reserves.helpers.setFreeXPReserveDev

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (freeXPVal)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.currency_reserves.helpers.setGoldReserveDev

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (goldVal)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.currency_reserves.helpers.setReservesPiggyBankDev

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (creditsVal, goldVal, freeXPVal)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### gui.impl.lobby.currency_reserves.helpers.smashPiggyBankDev

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

## Relationships

- gui.impl.lobby.currency_reserves.helpers - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- gui.impl.lobby.currency_reserves.helpers - **IMPORTS** -> AccountCommands (Runtime module namespace reference)
- gui.impl.lobby.currency_reserves.helpers.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.currency_reserves.helpers.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.currency_reserves.helpers.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.currency_reserves.helpers.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.currency_reserves.helpers.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.currency_reserves.helpers.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.currency_reserves.helpers.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.currency_reserves.helpers.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.helpers.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.helpers.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.helpers.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.helpers.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.helpers.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.helpers.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.helpers.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.helpers.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.currency_reserves.helpers.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.helpers.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.helpers.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.helpers.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.helpers.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.helpers.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.helpers.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.helpers.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.helpers.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.helpers.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.helpers.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.helpers.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.helpers.ILobbyContext - **DECLARES_PROPERTY** -> gui.impl.lobby.currency_reserves.helpers.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.impl.lobby.currency_reserves.helpers.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.helpers.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.helpers.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.helpers.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.helpers.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.helpers.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.helpers.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.helpers.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.helpers.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.helpers.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.helpers.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.helpers.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.helpers.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.helpers.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.helpers.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.helpers.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.helpers.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.helpers.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.helpers.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.helpers.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.helpers.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.helpers.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.helpers.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.helpers.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.helpers.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.helpers.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.helpers.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.helpers.ILobbyContext.update (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.helpers.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.helpers.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.helpers.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.helpers.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.helpers.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.helpers.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.helpers.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.helpers.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.helpers.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.helpers.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.helpers.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.helpers.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.helpers.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.helpers.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.helpers.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.helpers.ILobbyContext.clear (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.helpers.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.helpers.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.helpers.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.helpers.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.helpers.ILobbyContext - **DECLARES_PROPERTY** -> gui.impl.lobby.currency_reserves.helpers.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.impl.lobby.currency_reserves.helpers.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.helpers.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.helpers - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.impl.lobby.currency_reserves.helpers - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.currency_reserves.helpers - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.currency_reserves.helpers.PiggyBankConstants - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA.CREW_ITEM (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA.EQUIPMENT (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA.MENTORING_LICENSE (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA.EMPTY (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA.ARTEFACT (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA.INVENTORY_OR_UNLOCKED (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA.NONE (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA.SHELL (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA.UNLOCKED (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA.BATTLE_BOOSTER (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA.SECRET (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA.DISCLOSABLE (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA.CUSTOMIZATION (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA.RECERTIFICATION_FORM (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA.DISCOUNT_SELL (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA.COLLECTIBLE (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA.RECRUIT (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA.IN_OWNERSHIP (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA.INVENTORY (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA.REMOVABLE (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA.VEHICLE (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA.DISCOUNT_BUY (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA.TANKMAN (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA.BADGE (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA.HIDDEN (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA.ALL (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA.OPTIONAL_DEVICE (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA.CREW_SKINS (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA.DEMOUNT_KIT (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA - **DECLARES_METHOD** -> gui.impl.lobby.currency_reserves.helpers.REQ_CRITERIA.BOOSTER (Runtime class dictionary)
- gui.impl.lobby.currency_reserves.helpers - **IMPORTS** -> BigWorld (Runtime module namespace reference)