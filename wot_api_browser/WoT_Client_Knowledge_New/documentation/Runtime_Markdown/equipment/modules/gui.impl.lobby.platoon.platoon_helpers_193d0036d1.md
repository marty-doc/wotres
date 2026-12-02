# gui.impl.lobby.platoon.platoon_helpers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.impl.lobby.platoon.platoon_helpers
- **Objects:** 158
- **Updated:** 2026-12-02 11:13:03

## Objects

### gui.impl.lobby.platoon.platoon_helpers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/platoon/platoon_helpers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 35, 
  "attribute_names": [
    "BitfieldHelper", 
    "BitmaskHelper", 
    "BonusState", 
    "IHangarGuiController", 
    "ILobbyContext", 
    "IPlatoonController", 
    "MAX_VEHICLE_LEVEL", 
    "PLATOON", 
    "Position", 
    "PreloadableWindow", 
    "R", 
    "WindowFlags", 
    "WindowImpl", 
    "WindowLayer", 
    "_CAPS", 
    "_logger", 
    "convertTierFilterToList", 
    "dependency", 
    "formatSearchEstimatedTime", 
    "getNationFromTechName", 
    "getPlatoonBonusState", 
    "getQueueInfoByQueueType", 
    "getVehicleDescriptorByIntCD", 
    "i18n", 
    "isExpandedTierFilter", 
    "logging", 
    "namedtuple", 
    "removeNationFromTechName", 
    "vehicles"
  ]
}

**Additional Topics:** User Interface

### gui.impl.lobby.platoon.platoon_helpers.BitfieldHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "bitToFlag", 
    "compare", 
    "isSetBit", 
    "isSetFlag", 
    "setBit", 
    "setFlag", 
    "toggleBit", 
    "toggleFlag", 
    "unsetBit", 
    "unsetFlag", 
    "value"
  ], 
  "bases": []
}

**Additional Topics:** User Interface

### gui.impl.lobby.platoon.platoon_helpers.BitfieldHelper.bitToFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (bit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_helpers.BitfieldHelper"
}

**Additional Topics:** User Interface

### gui.impl.lobby.platoon.platoon_helpers.BitfieldHelper.compare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_helpers.BitfieldHelper"
}

**Additional Topics:** User Interface

### gui.impl.lobby.platoon.platoon_helpers.BitfieldHelper.isSetBit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_helpers.BitfieldHelper"
}

**Additional Topics:** User Interface

### gui.impl.lobby.platoon.platoon_helpers.BitfieldHelper.isSetFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_helpers.BitfieldHelper"
}

**Additional Topics:** User Interface

### gui.impl.lobby.platoon.platoon_helpers.BitfieldHelper.setBit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_helpers.BitfieldHelper"
}

**Additional Topics:** User Interface

### gui.impl.lobby.platoon.platoon_helpers.BitfieldHelper.setFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_helpers.BitfieldHelper"
}

**Additional Topics:** User Interface

### gui.impl.lobby.platoon.platoon_helpers.BitfieldHelper.toggleBit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_helpers.BitfieldHelper"
}

**Additional Topics:** User Interface

### gui.impl.lobby.platoon.platoon_helpers.BitfieldHelper.toggleFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_helpers.BitfieldHelper"
}

**Additional Topics:** User Interface

### gui.impl.lobby.platoon.platoon_helpers.BitfieldHelper.unsetBit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_helpers.BitfieldHelper"
}

**Additional Topics:** User Interface

### gui.impl.lobby.platoon.platoon_helpers.BitfieldHelper.unsetFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_helpers.BitfieldHelper"
}

**Additional Topics:** User Interface

### gui.impl.lobby.platoon.platoon_helpers.BitfieldHelper.value

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.platoon_helpers.BitfieldHelper"
}

**Additional Topics:** User Interface

### gui.impl.lobby.platoon.platoon_helpers.BitmaskHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "add", 
    "addIfNot", 
    "getSetBitIndexes", 
    "getSetBitsCount", 
    "hasAllBitsSet", 
    "hasAnyBitSet", 
    "isBitSet", 
    "iterateInt64SetBitsIndexes", 
    "iterateSetBitsIndexes", 
    "remove", 
    "removeIfHas"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.impl.lobby.platoon.platoon_helpers.BitmaskHelper.add

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, mask, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_helpers.BitmaskHelper"
}

**Additional Topics:** User Interface

### gui.impl.lobby.platoon.platoon_helpers.BitmaskHelper.addIfNot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, mask, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_helpers.BitmaskHelper"
}

**Additional Topics:** User Interface

### gui.impl.lobby.platoon.platoon_helpers.BitmaskHelper.getSetBitIndexes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, mask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_helpers.BitmaskHelper"
}

**Additional Topics:** User Interface

### gui.impl.lobby.platoon.platoon_helpers.BitmaskHelper.getSetBitsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, mask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_helpers.BitmaskHelper"
}

**Additional Topics:** User Interface

### gui.impl.lobby.platoon.platoon_helpers.BitmaskHelper.hasAllBitsSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, number, mask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_helpers.BitmaskHelper"
}

**Additional Topics:** User Interface

### gui.impl.lobby.platoon.platoon_helpers.BitmaskHelper.hasAnyBitSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, number, mask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_helpers.BitmaskHelper"
}

**Additional Topics:** User Interface

### gui.impl.lobby.platoon.platoon_helpers.BitmaskHelper.isBitSet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, number, bitIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_helpers.BitmaskHelper"
}

**Additional Topics:** User Interface

### gui.impl.lobby.platoon.platoon_helpers.BitmaskHelper.iterateInt64SetBitsIndexes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, number)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_helpers.BitmaskHelper"
}

**Additional Topics:** User Interface

### gui.impl.lobby.platoon.platoon_helpers.BitmaskHelper.iterateSetBitsIndexes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, number)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_helpers.BitmaskHelper"
}

**Additional Topics:** User Interface

### gui.impl.lobby.platoon.platoon_helpers.BitmaskHelper.remove

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, mask, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_helpers.BitmaskHelper"
}

**Additional Topics:** User Interface

### gui.impl.lobby.platoon.platoon_helpers.BitmaskHelper.removeIfHas

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, mask, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_helpers.BitmaskHelper"
}

**Additional Topics:** User Interface

### gui.impl.lobby.platoon.platoon_helpers.BonusState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "NO_BONUS", 
    "PREM_CREDITS_BONUS", 
    "SQUAD_CREDITS_BONUS", 
    "XP_BONUS"
  ], 
  "bases": [
    "shared_utils.BitmaskHelper"
  ]
}

**Additional Topics:** User Interface

### gui.impl.lobby.platoon.platoon_helpers.IHangarGuiController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "IHangarGuiDynamicEconomics", 
    "IHangarGuiProvidersHolder", 
    "IHangarGuiScaleformController", 
    "IHangarGuiSubSystem", 
    "currentGuiProvider", 
    "dynamicEconomics", 
    "sfController"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### gui.impl.lobby.platoon.platoon_helpers.IHangarGuiController.IHangarGuiDynamicEconomics

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_helpers.IHangarGuiController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### gui.impl.lobby.platoon.platoon_helpers.IHangarGuiController.IHangarGuiProvidersHolder

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_helpers.IHangarGuiController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### gui.impl.lobby.platoon.platoon_helpers.IHangarGuiController.IHangarGuiScaleformController

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_helpers.IHangarGuiController"
}

**Additional Topics:** User Interface, Entities and Components, Hangar and Garage

### gui.impl.lobby.platoon.platoon_helpers.IHangarGuiController.IHangarGuiSubSystem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_helpers.IHangarGuiController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage, Platform and System Integration

### gui.impl.lobby.platoon.platoon_helpers.IHangarGuiController.currentGuiProvider

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.platoon_helpers.IHangarGuiController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### gui.impl.lobby.platoon.platoon_helpers.IHangarGuiController.dynamicEconomics

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.platoon_helpers.IHangarGuiController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### gui.impl.lobby.platoon.platoon_helpers.IHangarGuiController.sfController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.platoon_helpers.IHangarGuiController"
}

**Additional Topics:** Entities and Components, User Interface, Hangar and Garage

### gui.impl.lobby.platoon.platoon_helpers.ILobbyContext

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

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.platoon.platoon_helpers.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_helpers.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.platoon.platoon_helpers.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_helpers.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.platoon.platoon_helpers.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_helpers.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.platoon.platoon_helpers.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_helpers.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.platoon.platoon_helpers.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.platoon_helpers.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.platoon.platoon_helpers.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_helpers.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.platoon.platoon_helpers.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_helpers.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.platoon.platoon_helpers.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_helpers.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.platoon.platoon_helpers.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_helpers.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Localization and Text

### gui.impl.lobby.platoon.platoon_helpers.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_helpers.ILobbyContext"
}

**Additional Topics:** Battle Logic, User Interface, Localization and Text

### gui.impl.lobby.platoon.platoon_helpers.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_helpers.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, User Interface, Localization and Text

### gui.impl.lobby.platoon.platoon_helpers.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_helpers.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Localization and Text

### gui.impl.lobby.platoon.platoon_helpers.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_helpers.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.platoon.platoon_helpers.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_helpers.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.platoon.platoon_helpers.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_helpers.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.platoon.platoon_helpers.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_helpers.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.platoon.platoon_helpers.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_helpers.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.platoon.platoon_helpers.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_helpers.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Resources and Configuration

### gui.impl.lobby.platoon.platoon_helpers.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_helpers.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.platoon.platoon_helpers.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_helpers.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.platoon.platoon_helpers.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_helpers.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.platoon.platoon_helpers.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_helpers.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.platoon.platoon_helpers.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_helpers.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.platoon.platoon_helpers.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_helpers.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.platoon.platoon_helpers.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.platoon_helpers.ILobbyContext"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text

### gui.impl.lobby.platoon.platoon_helpers.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_helpers.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.platoon.platoon_helpers.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_helpers.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.platoon.platoon_helpers.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_helpers.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.platoon.platoon_helpers.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_helpers.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.platoon.platoon_helpers.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_helpers.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Resources and Configuration

### gui.impl.lobby.platoon.platoon_helpers.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_helpers.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.platoon.platoon_helpers.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_helpers.ILobbyContext"
}

**Additional Topics:** Battle Logic, User Interface, Localization and Text

### gui.impl.lobby.platoon.platoon_helpers.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_helpers.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.impl.lobby.platoon.platoon_helpers.IPlatoonController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 58, 
  "attribute_names": [
    "buildExtendedSquadInfoVo", 
    "canSelectSquadSize", 
    "canStartSearch", 
    "cancelSearch", 
    "createPlatoon", 
    "destroyUI", 
    "evaluateVisibility", 
    "getAllowedTankLevels", 
    "getChannelController", 
    "getCurrentSearchFlags", 
    "getExpandedSearchFlags", 
    "getFunctionalState", 
    "getMaxSlotCount", 
    "getPermissions", 
    "getPlatoonSlotsData", 
    "getPlayerInfo", 
    "getPopoverParams", 
    "getPrbEntity", 
    "getPrbEntityType", 
    "getQueueType", 
    "getSquadManStates", 
    "getUserSearchFlags", 
    "hasFreeSlot", 
    "hasSearchSupport", 
    "hasSelectorPopover", 
    "hasVehiclesForSearch", 
    "hasWelcomeWindow", 
    "isAnyPlatoonUIShown", 
    "isInCoolDown", 
    "isInPlatoon", 
    "isInQueue", 
    "isInSearch", 
    "isPlayerRoleAutoSearch", 
    "isSearchingForPlayersEnabled", 
    "isTankLevelPreferenceEnabled", 
    "isUnitWithPremium", 
    "isVOIPEnabled", 
    "leavePlatoon", 
    "onAutoSearchCooldownChanged", 
    "onAvailableTiersForSearchChanged", 
    "onChannelControllerChanged", 
    "onFilterUpdate", 
    "onMembersUpdate", 
    "onPlatoonTankRemove", 
    "onPlatoonTankUpdated", 
    "onPlatoonTankVisualizationChanged", 
    "orderSlotsBasedOnDisplaySlotsIndices", 
    "processPlatoonActions", 
    "registerPlatoonTank", 
    "requestPlayerQueueInfo", 
    "resetUnitTierFilter", 
    "saveUserSearchFlags", 
    "setPlatoonPopoverPosition", 
    "setPopoverParams", 
    "startSearch", 
    "togglePlayerReadyAction"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.platoon.platoon_helpers.IPlatoonController.buildExtendedSquadInfoVo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_helpers.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.platoon.platoon_helpers.IPlatoonController.canSelectSquadSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_helpers.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.platoon.platoon_helpers.IPlatoonController.canStartSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_helpers.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.platoon.platoon_helpers.IPlatoonController.cancelSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_helpers.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.platoon.platoon_helpers.IPlatoonController.createPlatoon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_helpers.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.platoon.platoon_helpers.IPlatoonController.destroyUI

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_helpers.IPlatoonController"
}

**Additional Topics:** Damage and Destruction, Entities and Components, User Interface

### gui.impl.lobby.platoon.platoon_helpers.IPlatoonController.evaluateVisibility

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_helpers.IPlatoonController"
}

**Additional Topics:** Detection and Visibility, Entities and Components, User Interface

### gui.impl.lobby.platoon.platoon_helpers.IPlatoonController.getAllowedTankLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prebattleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_helpers.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.impl.lobby.platoon.platoon_helpers.IPlatoonController.getChannelController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_helpers.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.platoon.platoon_helpers.IPlatoonController.getCurrentSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_helpers.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.platoon.platoon_helpers.IPlatoonController.getExpandedSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_helpers.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.platoon.platoon_helpers.IPlatoonController.getFunctionalState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_helpers.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.platoon.platoon_helpers.IPlatoonController.getMaxSlotCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_helpers.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.platoon.platoon_helpers.IPlatoonController.getPermissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_helpers.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives, Security and Validation

### gui.impl.lobby.platoon.platoon_helpers.IPlatoonController.getPlatoonSlotsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_helpers.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.platoon.platoon_helpers.IPlatoonController.getPlayerInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_helpers.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.platoon.platoon_helpers.IPlatoonController.getPopoverParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_helpers.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.platoon.platoon_helpers.IPlatoonController.getPrbEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_helpers.IPlatoonController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, User Interface

### gui.impl.lobby.platoon.platoon_helpers.IPlatoonController.getPrbEntityType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_helpers.IPlatoonController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, User Interface

### gui.impl.lobby.platoon.platoon_helpers.IPlatoonController.getQueueType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_helpers.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking

### gui.impl.lobby.platoon.platoon_helpers.IPlatoonController.getSquadManStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_helpers.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.platoon.platoon_helpers.IPlatoonController.getUserSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_helpers.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.platoon.platoon_helpers.IPlatoonController.hasFreeSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_helpers.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.platoon.platoon_helpers.IPlatoonController.hasSearchSupport

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_helpers.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.platoon.platoon_helpers.IPlatoonController.hasSelectorPopover

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_helpers.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.platoon.platoon_helpers.IPlatoonController.hasVehiclesForSearch

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_helpers.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.impl.lobby.platoon.platoon_helpers.IPlatoonController.hasWelcomeWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_helpers.IPlatoonController"
}

**Additional Topics:** User Interface, Entities and Components

### gui.impl.lobby.platoon.platoon_helpers.IPlatoonController.isAnyPlatoonUIShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_helpers.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.platoon.platoon_helpers.IPlatoonController.isInCoolDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_helpers.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.platoon.platoon_helpers.IPlatoonController.isInPlatoon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_helpers.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.platoon.platoon_helpers.IPlatoonController.isInQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_helpers.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking

### gui.impl.lobby.platoon.platoon_helpers.IPlatoonController.isInSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_helpers.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.platoon.platoon_helpers.IPlatoonController.isPlayerRoleAutoSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_helpers.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.platoon.platoon_helpers.IPlatoonController.isSearchingForPlayersEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_helpers.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.platoon.platoon_helpers.IPlatoonController.isTankLevelPreferenceEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_helpers.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.impl.lobby.platoon.platoon_helpers.IPlatoonController.isUnitWithPremium

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_helpers.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface, Store and Purchases

### gui.impl.lobby.platoon.platoon_helpers.IPlatoonController.isVOIPEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_helpers.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.platoon.platoon_helpers.IPlatoonController.leavePlatoon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_helpers.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.platoon.platoon_helpers.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slots)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_helpers.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.platoon.platoon_helpers.IPlatoonController.processPlatoonActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mapID, entity, currentVehicle, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_helpers.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.impl.lobby.platoon.platoon_helpers.IPlatoonController.registerPlatoonTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, platoonTank)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_helpers.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.impl.lobby.platoon.platoon_helpers.IPlatoonController.requestPlayerQueueInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_helpers.IPlatoonController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Matchmaker and Matchmaking

### gui.impl.lobby.platoon.platoon_helpers.IPlatoonController.resetUnitTierFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_helpers.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.platoon.platoon_helpers.IPlatoonController.saveUserSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_helpers.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.platoon.platoon_helpers.IPlatoonController.setPlatoonPopoverPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xPopoverOffset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_helpers.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.platoon.platoon_helpers.IPlatoonController.setPopoverParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_helpers.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.platoon.platoon_helpers.IPlatoonController.startSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_helpers.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.platoon.platoon_helpers.IPlatoonController.togglePlayerReadyAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_helpers.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.impl.lobby.platoon.platoon_helpers.MAX_VEHICLE_LEVEL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

11

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface, Vehicles

### gui.impl.lobby.platoon.platoon_helpers.PLATOON

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 132, 
  "attribute_names": [
    "BUTTONS_CANCELSEARCH_CAPTION", 
    "BUTTONS_CANCELSEARCH_DESCRIPTION", 
    "BUTTONS_CREATEPLATOON_CAPTION", 
    "BUTTONS_CREATEPLATOON_DESCRIPTION", 
    "BUTTONS_CREATESUPERPLATOON_CAPTION", 
    "BUTTONS_FINDPLAYERS_CAPTION", 
    "BUTTONS_FINDPLAYERS_DESCRIPTIONDROPDOWN", 
    "BUTTONS_FINDPLAYERS_DESCRIPTIONMEMBERS", 
    "BUTTONS_FINDPLAYERS_TOOLTIP_HEADER", 
    "BUTTONS_FINDPLAYERS_TOOLTIP_NOASSEMBLING_BODY", 
    "BUTTONS_FINDPLAYERS_TOOLTIP_NOSUITABLETANK_BODY", 
    "BUTTONS_INVITE_PLAYERS_CAPTION", 
    "BUTTONS_INVITE_PLAYERS_DESCRIPTION", 
    "BUTTONS_INVITE_PLAYER_CAPTION", 
    "BUTTONS_INVITE_PLAYER_DESCRIPTION", 
    "BUTTONS_LEAVEPLATOON_CAPTION", 
    "BUTTONS_LEAVEPLATOON_DESCRIPTION", 
    "BUTTONS_MUTE_CAPTION", 
    "BUTTONS_MUTE_DESCRIPTION", 
    "BUTTONS_NOTREADY_CAPTION", 
    "BUTTONS_NOTREADY_DESCRIPTION", 
    "BUTTONS_READY_CAPTION", 
    "BUTTONS_READY_DESCRIPTION", 
    "BUTTONS_RESET_CAPTION", 
    "BUTTONS_RESET_DESCRIPTION", 
    "BUTTONS_SETTINGS_CAPTION", 
    "BUTTONS_SETTINGS_DESCRIPTION", 
    "BUTTONS_UNMUTE_CAPTION", 
    "BUTTONS_UNMUTE_DESCRIPTION", 
    "HEADERBUTTON_INSQUAD", 
    "HEADERBUTTON_ONBOARDING", 
    "HEADERBUTTON_SEARCHING", 
    "HEADERBUTTON_SQUAD", 
    "HEADERBUTTON_TOOLTIPS_BATTLEROYALESQUAD", 
    "HEADERBUTTON_TOOLTIPS_BATTLEROYALESQUAD_BODY", 
    "HEADERBUTTON_TOOLTIPS_BATTLEROYALESQUAD_HEADER", 
    "HEADERBUTTON_TOOLTIPS_COMP7BANISSET_BODY", 
    "HEADERBUTTON_TOOLTIPS_COMP7LIGHTNOSUITABLEVEHICLES_BODY", 
    "HEADERBUTTON_TOOLTIPS_COMP7LIGHTRESTRICTION_BODY", 
    "HEADERBUTTON_TOOLTIPS_COMP7LIGHTRESTRICTION_HEADER", 
    "HEADERBUTTON_TOOLTIPS_COMP7LIGHTSQUAD_BODY", 
    "HEADERBUTTON_TOOLTIPS_COMP7LIGHTSQUAD_HEADER", 
    "HEADERBUTTON_TOOLTIPS_COMP7NOSUITABLEVEHICLES_BODY", 
    "HEADERBUTTON_TOOLTIPS_COMP7QUALIFICATIONSQUAD", 
    "HEADERBUTTON_TOOLTIPS_COMP7QUALIFICATIONSQUAD_BODY", 
    "HEADERBUTTON_TOOLTIPS_COMP7QUALIFICATIONSQUAD_SUPERSQUADDISABLED_BODY", 
    "HEADERBUTTON_TOOLTIPS_COMP7RESTRICTION_BODY", 
    "HEADERBUTTON_TOOLTIPS_COMP7RESTRICTION_HEADER", 
    "HEADERBUTTON_TOOLTIPS_COMP7SQUAD", 
    "HEADERBUTTON_TOOLTIPS_COMP7SQUAD_BODY", 
    "HEADERBUTTON_TOOLTIPS_COMP7SQUAD_HEADER", 
    "HEADERBUTTON_TOOLTIPS_COMP7SQUAD_SUPERSQUADDISABLED_BODY", 
    "HEADERBUTTON_TOOLTIPS_DOMINATIONSQUAD", 
    "HEADERBUTTON_TOOLTIPS_DOMINATIONSQUAD_BODY", 
    "HEADERBUTTON_TOOLTIPS_DOMINATIONSQUAD_HEADER", 
    "HEADERBUTTON_TOOLTIPS_EVENTSQUAD", 
    "HEADERBUTTON_TOOLTIPS_EVENTSQUAD_BODY", 
    "HEADERBUTTON_TOOLTIPS_EVENTSQUAD_HEADER", 
    "HEADERBUTTON_TOOLTIPS_INMAPBOXSQUAD", 
    "HEADERBUTTON_TOOLTIPS_INMAPBOXSQUAD_BODY", 
    "HEADERBUTTON_TOOLTIPS_INMAPBOXSQUAD_HEADER", 
    "HEADERBUTTON_TOOLTIPS_INSQUAD", 
    "HEADERBUTTON_TOOLTIPS_INSQUAD_BODY", 
    "HEADERBUTTON_TOOLTIPS_INSQUAD_HEADER", 
    "HEADERBUTTON_TOOLTIPS_MAPBOXSQUAD", 
    "HEADERBUTTON_TOOLTIPS_MAPBOXSQUAD_BODY", 
    "HEADERBUTTON_TOOLTIPS_MAPBOXSQUAD_HEADER", 
    "HEADERBUTTON_TOOLTIPS_RANKEDSQUAD", 
    "HEADERBUTTON_TOOLTIPS_RANKEDSQUAD_BODY", 
    "HEADERBUTTON_TOOLTIPS_RANKEDSQUAD_HEADER", 
    "HEADERBUTTON_TOOLTIPS_SEARCHING", 
    "HEADERBUTTON_TOOLTIPS_SEARCHING_BODY", 
    "HEADERBUTTON_TOOLTIPS_SEARCHING_HEADER", 
    "HEADERBUTTON_TOOLTIPS_SQUAD", 
    "HEADERBUTTON_TOOLTIPS_SQUAD_BODY", 
    "HEADERBUTTON_TOOLTIPS_SQUAD_HEADER", 
    "MEMBERSWINDOW_MEMBERCOUNTDROPDOWN_DESCRIPTION", 
    "MEMBERS_CARD_CONNECTIONLOST", 
    "MEMBERS_CARD_DISABLED", 
    "MEMBERS_CARD_DISABLEDVERTICAL", 
    "MEMBERS_CARD_EMPTY", 
    "MEMBERS_CARD_INBATTLE", 
    "MEMBERS_CARD_MUTED_CAPTION", 
    "MEMBERS_CARD_MUTED_DESCRIPTION", 
    "MEMBERS_CARD_NOTREADY", 
    "MEMBERS_CARD_SEARCHING", 
    "MEMBERS_CARD_SELECTVEHICLE", 
    "MEMBERS_CHAT_CHATNAME", 
    "MEMBERS_CHAT_SENDMESSAGE_BODY", 
    "MEMBERS_CHAT_SENDMESSAGE_HEADER", 
    "MEMBERS_FOOTER_COMP7INVITE", 
    "MEMBERS_FOOTER_COMP7LIMITATIONS", 
    "MEMBERS_FOOTER_COMP7TOPPLAYER", 
    "MEMBERS_FOOTER_GETNOTREADY", 
    "MEMBERS_FOOTER_GETREADY", 
    "MEMBERS_FOOTER_INVALIDVEHICLELEVEL", 
    "MEMBERS_FOOTER_VEHICLESGROUPISFULL", 
    "MEMBERS_FOOTER_VEHICLESGROUPISFULL_AT_SPG", 
    "MEMBERS_FOOTER_VEHICLESGROUPISFULL_AUTOCANNON", 
    "MEMBERS_FOOTER_VEHICLESGROUPISFULL_HEAVYTANK", 
    "MEMBERS_FOOTER_VEHICLESGROUPISFULL_MEDIUMTANK", 
    "MEMBERS_FOOTER_VEHICLESGROUPISFULL_SCOUT", 
    "MEMBERS_FOOTER_VEHICLESGROUPISFULL_SPG", 
    "MEMBERS_FOOTER_VEHICLES_DIFFERENTLEVELS", 
    "MEMBERS_HEADER_BATTLE_ROYAL", 
    "MEMBERS_HEADER_EPIC", 
    "MEMBERS_HEADER_EVENT", 
    "MEMBERS_HEADER_MAPBOX", 
    "MEMBERS_HEADER_NOBONUSPLACEHOLDER_TOOLTIP_BODY", 
    "MEMBERS_HEADER_NOBONUSPLACEHOLDER_TOOLTIP_HEADER", 
    "MEMBERS_HEADER_SQUAD", 
    "MEMBERS_HEADER_TOOLTIP_EPIC_BODY", 
    "MEMBERS_HEADER_TOOLTIP_EPIC_HEADER", 
    "MEMBERS_HEADER_TOOLTIP_EVENT_BODY", 
    "MEMBERS_HEADER_TOOLTIP_EVENT_HEADER", 
    "MEMBERS_HEADER_TOOLTIP_STANDARD_BODY", 
    "MEMBERS_HEADER_TOOLTIP_STANDARD_HEADER", 
    "SEARCHING_ESTIMATED_CAPTION", 
    "SEARCHING_ESTIMATED_LESSTHAN", 
    "SEARCHING_ESTIMATED_MORETHAN", 
    "SEARCHING_EXPANDED_BODY", 
    "SEARCHING_EXPANDED_HEADER", 
    "SEARCHING_LOOKINGFOR", 
    "SEARCHING_PLAYERSINQUEUE", 
    "SEARCHING_STATE", 
    "SETTINGS_TIERS", 
    "SETTINGS_VOICE", 
    "SQUAD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.impl.lobby.platoon.platoon_helpers.Position

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Position(x, y)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "x", 
    "y"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** User Interface

### gui.impl.lobby.platoon.platoon_helpers.Position._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_helpers.Position"
}

**Additional Topics:** User Interface

### gui.impl.lobby.platoon.platoon_helpers.Position._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new Position object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_helpers.Position"
}

**Additional Topics:** User Interface

### gui.impl.lobby.platoon.platoon_helpers.Position._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new Position object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_helpers.Position"
}

**Additional Topics:** User Interface

### gui.impl.lobby.platoon.platoon_helpers.Position.x

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.platoon_helpers.Position"
}

**Additional Topics:** User Interface

### gui.impl.lobby.platoon.platoon_helpers.Position.y

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.platoon_helpers.Position"
}

**Additional Topics:** User Interface

### gui.impl.lobby.platoon.platoon_helpers.PreloadableWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_isPreloading", 
    "_onContentReady", 
    "preload"
  ], 
  "bases": [
    "gui.impl.pub.window_impl.WindowImpl"
  ]
}

**Additional Topics:** User Interface

### gui.impl.lobby.platoon.platoon_helpers.PreloadableWindow._isPreloading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_helpers.PreloadableWindow"
}

**Additional Topics:** User Interface

### gui.impl.lobby.platoon.platoon_helpers.PreloadableWindow._onContentReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_helpers.PreloadableWindow"
}

**Additional Topics:** User Interface

### gui.impl.lobby.platoon.platoon_helpers.PreloadableWindow.preload

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_helpers.PreloadableWindow"
}

**Additional Topics:** User Interface

### gui.impl.lobby.platoon.platoon_helpers.R

- Type: function
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** XML and Game Configuration, User Interface, Resources and Configuration

### gui.impl.lobby.platoon.platoon_helpers.WindowFlags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "APP_MODAL", 
    "CONTEXT_MENU", 
    "DIALOG", 
    "DROP_DOWN", 
    "GLOBAL_WINDOW", 
    "MAIN_WINDOW", 
    "POP_OVER", 
    "SERVICE_WINDOW", 
    "SURFACE", 
    "TOOLTIP", 
    "UNDEFINED", 
    "WAITING", 
    "WINDOW", 
    "WINDOW_FULLSCREEN", 
    "WINDOW_MAXIMIZED", 
    "WINDOW_MINIMIZED", 
    "WINDOW_MODAL", 
    "WINDOW_MODALITY_MASK", 
    "WINDOW_STATE_MASK", 
    "WINDOW_TYPE_MASK"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** User Interface

### gui.impl.lobby.platoon.platoon_helpers.WindowImpl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_onClosed", 
    "_onDecoratorReady", 
    "_onDecoratorReleased", 
    "_onMinimize", 
    "area", 
    "cascade", 
    "center", 
    "gui", 
    "move", 
    "windowModel"
  ], 
  "bases": [
    "frameworks.wulf.windows_system.window.Window"
  ]
}

**Additional Topics:** User Interface

### gui.impl.lobby.platoon.platoon_helpers.WindowImpl._onClosed

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_helpers.WindowImpl"
}

**Additional Topics:** User Interface

### gui.impl.lobby.platoon.platoon_helpers.WindowImpl._onDecoratorReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_helpers.WindowImpl"
}

**Additional Topics:** User Interface, Python API and Object Model

### gui.impl.lobby.platoon.platoon_helpers.WindowImpl._onDecoratorReleased

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_helpers.WindowImpl"
}

**Additional Topics:** User Interface, Python API and Object Model

### gui.impl.lobby.platoon.platoon_helpers.WindowImpl._onMinimize

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_helpers.WindowImpl"
}

**Additional Topics:** User Interface

### gui.impl.lobby.platoon.platoon_helpers.WindowImpl.area

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.platoon_helpers.WindowImpl"
}

**Additional Topics:** User Interface

### gui.impl.lobby.platoon.platoon_helpers.WindowImpl.cascade

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_helpers.WindowImpl"
}

**Additional Topics:** User Interface

### gui.impl.lobby.platoon.platoon_helpers.WindowImpl.center

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_helpers.WindowImpl"
}

**Additional Topics:** User Interface

### gui.impl.lobby.platoon.platoon_helpers.WindowImpl.move

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_helpers.WindowImpl"
}

**Additional Topics:** User Interface

### gui.impl.lobby.platoon.platoon_helpers.WindowImpl.windowModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.platoon_helpers.WindowImpl"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios

### gui.impl.lobby.platoon.platoon_helpers.WindowLayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "CURSOR", 
    "FULLSCREEN_WINDOW", 
    "HIDDEN_SERVICE_LAYOUT", 
    "IME", 
    "MARKER", 
    "OVERLAY", 
    "ROOT", 
    "SERVICE_LAYOUT", 
    "SUB_VIEW", 
    "SYSTEM_MESSAGE", 
    "TOOLTIP", 
    "TOP_SUB_VIEW", 
    "TOP_WINDOW", 
    "UNDEFINED", 
    "VIEW", 
    "WAITING", 
    "WINDOW"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** User Interface

### gui.impl.lobby.platoon.platoon_helpers._CAPS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 195, 
  "attribute_names": [
    "ACHIEVEMENT_CONDITIONS_EXT", 
    "ADDITIONAL_XP_POSTBATTLE", 
    "AFL_ENABLED", 
    "AI_ONLY_VICTORY", 
    "ALLY_STUN_PENALTY", 
    "ALLY_STUN_TEAM_KILL", 
    "ALLY_TEAM_KILL", 
    "ALL_TRACERS_VISIBLE", 
    "ANONYMIZER", 
    "ANONYMIZER_ENEMY_TEAM", 
    "ARENA_COMMANDS", 
    "ARENA_INFO", 
    "AUTOSHOOT_RELAXATION", 
    "AVATAR_QUESTS", 
    "BALANCE_BATTLE_MODIFIERS", 
    "BATTLEROYALE", 
    "BATTLE_NOTIFIER", 
    "BECOME_AN_OBSERVER_AFTER_DEATH", 
    "BOOSTERS", 
    "CLAN_BOOSTERS", 
    "COMMENDATIONS_LIVE_TAGS", 
    "COMMENDATIONS_MESSAGES", 
    "COMMON_CHAT", 
    "COMP7", 
    "COMP7_LIGHT", 
    "CONE_VISIBILITY", 
    "CREDITS", 
    "CREW_IMMUNE_TO_DAMAGE", 
    "CREW_XP", 
    "CUSTOMIZATION_PROGRESSION", 
    "CUSTOM_ALLY_DAMAGE_EFFECT", 
    "CYBERSPORT_RATING", 
    "DAILY_MULTIPLIED_XP", 
    "DAILY_QUESTS", 
    "DAMAGE_VEHICLE", 
    "DEATHZONES", 
    "DEATH_ZONES", 
    "DESTRUCTIBLE_ENTITIES", 
    "DETAILED_XP", 
    "DISABLE_ARENA_REUSE", 
    "DISABLE_ARTY_AIMING_MODE", 
    "DISABLE_AUTO_AIM", 
    "DISABLE_DEFAULT_SIXTH_SENSE", 
    "DISABLE_SNIPER_AIMING_MODE", 
    "DISABLE_TURRET_DETACH", 
    "DISABLE_VISUAL_SCRIPT", 
    "DOG_TAG", 
    "DONT_SHOW_BATTLE_RESULTS_IMMEDIATELY", 
    "DOSSIER_15X15", 
    "DOSSIER_30X30", 
    "DOSSIER_7X7", 
    "DOSSIER_ACHIEVEMENTS", 
    "DOSSIER_ACHIEVEMENTS_15X15", 
    "DOSSIER_ACHIEVEMENTS_7X7", 
    "DOSSIER_ACHIEVEMENTS_EPIC_BATTLE", 
    "DOSSIER_ACHIEVEMENTS_FALLOUT", 
    "DOSSIER_ACHIEVEMENTS_RANKED15X15", 
    "DOSSIER_ACHIEVEMENTS_RATED7X7", 
    "DOSSIER_ACHIEVEMENTS_SORTIE", 
    "DOSSIER_CLAN", 
    "DOSSIER_EPIC_BATTLE", 
    "DOSSIER_FALLOUT", 
    "DOSSIER_FORT_BATTLE", 
    "DOSSIER_GLOBAL_MAP", 
    "DOSSIER_KILL_LIST", 
    "DOSSIER_MARKS_ON_GUN", 
    "DOSSIER_MARK_OF_MASTERY", 
    "DOSSIER_MAX15X15", 
    "DOSSIER_MAX30X30", 
    "DOSSIER_MAX7X7", 
    "DOSSIER_MAXFALLOUT", 
    "DOSSIER_MAXFORTBATTLE", 
    "DOSSIER_MAXRANKED", 
    "DOSSIER_MAXRATED7X7", 
    "DOSSIER_MAXSORTIE", 
    "DOSSIER_MAX_EPIC_BATTLE", 
    "DOSSIER_RANKED", 
    "DOSSIER_RATED7X7", 
    "DOSSIER_SORTIE", 
    "DOSSIER_TOTAL", 
    "DYN_SQUADS", 
    "EPIC", 
    "EVENT_BOOSTERS", 
    "EXTENDED_SPG_MECHANICS", 
    "EXTERNAL_WINNER_PROCESSOR", 
    "FAIRPLAY", 
    "FLAG_MECHANICS", 
    "FOLLOW_WINNER", 
    "FORCE_AI", 
    "FORCE_DROWN", 
    "FORT_BATTLE", 
    "FREE_AMMO", 
    "FREE_BATTLE_RESOURCES", 
    "FREE_XP", 
    "GRINCH", 
    "HEALTH_BROADCAST", 
    "HIGHLIGHT_BOTS_AS_PLAYERS_IN_BC", 
    "HOLIDAY_OPS_BONUSES", 
    "INFINITE_AMMO", 
    "INTERACTIVE_STATS", 
    "IN_BATTLE_UPGRADES", 
    "IN_BATTLE_XP", 
    "LASER_SIGHT", 
    "LAST_STAND", 
    "LIFT_OVER", 
    "LOG_ALL_VEHICLES", 
    "LOOT", 
    "LOOT_DROP", 
    "MAPBOX", 
    "MATCHMAKER_STATS", 
    "META", 
    "MULTITEAMS", 
    "NOVICE_STATS", 
    "NO_ALLY_DAMAGE", 
    "NO_ART_PREPARATION", 
    "NO_EMPTY_VITAL_HISTORY", 
    "NO_PREBATTLE_MARKERS", 
    "NO_PREFAB_EFFECTS", 
    "NO_RECONNECT", 
    "NO_REMOVE_RENTED_STYLE", 
    "OBSERVER_INFO", 
    "OBSERVER_SEES_ALL", 
    "OVERRIDE_BONUS_CAPS", 
    "OVERTIME_MECHANIC", 
    "PET_SYSTEM_BONUSES", 
    "PIGGY_BANK_CREDITS", 
    "PIGGY_BANK_FREE_XP", 
    "PLAYER_RANK_MECHANICS", 
    "PLAYER_SATISFACTION_RATING", 
    "POINTS_OF_INTEREST", 
    "PREM_CREDITS", 
    "PREM_DYN_CURRENCIES", 
    "PREM_QUESTS", 
    "PREM_SQUAD_CREDITS", 
    "PREM_TMEN_XP", 
    "PREM_VEHICLE", 
    "PREM_XP", 
    "PRESTIGE_SYSTEM", 
    "PRESTIGE_SYSTEM_HUD", 
    "PRE_BATTLE_HIGHLIGHTS", 
    "PROTECTION_ZONE", 
    "QUESTS", 
    "RADAR", 
    "RAGE_MECHANICS", 
    "RANKED", 
    "RANSOM_IN", 
    "RANSOM_OUT", 
    "RECOVERY_MECHANIC", 
    "REFSYSTEM_20_BONUS", 
    "REF_SYSTEM_BONUS", 
    "RENT_BATTLES_COUNTED", 
    "REPAIR_MECHANICS", 
    "RESOURCE_POINTS", 
    "RESPAWN", 
    "RESULTS", 
    "REWARD_FOR_ACHIEVEMENT", 
    "RIGGED_BATTLE_PENALTY", 
    "ROLE_SYSTEM", 
    "RTS_COMPONENT", 
    "SAFE_TO_LEAVE", 
    "SECTOR_MECHANICS", 
    "SERVER_REPLAY", 
    "SPAM_PROTECTION", 
    "SPAWN_KEY_POINTS", 
    "SQUADS", 
    "SQUAD_MULTITEAMS", 
    "SQUAD_XP", 
    "STAT_TRACKERS_STATS", 
    "STEP_REPAIR_MECHANIC", 
    "SUPPORT_AI", 
    "SWITCH_SETUPS", 
    "TEAM_HEALTH_BAR", 
    "TKILL_RATING", 
    "TRIGGERS", 
    "VEHICLES_AREA_MARKER", 
    "VEHICLES_SPAWN_LIST_STORAGE", 
    "VEHICLE_IN_BATTLE_SELECTION", 
    "VEHICLE_NO_DAMAGE_FROM_STATICS", 
    "VEHICLE_REMOVAL", 
    "VICTORY_DEFEAT_MESSAGE", 
    "VISION_OVERRIDE", 
    "VPP_MODIFICATIONS", 
    "W2GT", 
    "WIN_POINTS_MECHANICS", 
    "WOT_PLUS_PRO_BOOST", 
    "XP", 
    "_ARENA_BONUS_TYPE_CAPS__RULES", 
    "_typeToCaps", 
    "check", 
    "checkAll", 
    "checkAny", 
    "get", 
    "init"
  ], 
  "bases": []
}

**Additional Topics:** User Interface

### gui.impl.lobby.platoon.platoon_helpers._CAPS.check

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_helpers._CAPS"
}

**Additional Topics:** User Interface

### gui.impl.lobby.platoon.platoon_helpers._CAPS.checkAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaBonusType, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_helpers._CAPS"
}

**Additional Topics:** User Interface

### gui.impl.lobby.platoon.platoon_helpers._CAPS.checkAny

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaBonusType, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_helpers._CAPS"
}

**Additional Topics:** User Interface

### gui.impl.lobby.platoon.platoon_helpers._CAPS.get

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaBonusType, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_helpers._CAPS"
}

**Additional Topics:** User Interface

### gui.impl.lobby.platoon.platoon_helpers._CAPS.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.platoon_helpers._CAPS"
}

**Additional Topics:** User Interface

### gui.impl.lobby.platoon.platoon_helpers._logger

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

**Additional Topics:** User Interface, Logging and Diagnostics

### gui.impl.lobby.platoon.platoon_helpers.convertTierFilterToList

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tierFilter)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.impl.lobby.platoon.platoon_helpers.formatSearchEstimatedTime

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (seconds)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.impl.lobby.platoon.platoon_helpers.getNationFromTechName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (string)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.impl.lobby.platoon.platoon_helpers.getPlatoonBonusState

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.impl.lobby.platoon.platoon_helpers.getQueueInfoByQueueType

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (queueInfo, queueType)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Matchmaker and Matchmaking

### gui.impl.lobby.platoon.platoon_helpers.getVehicleDescriptorByIntCD

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleIntCD)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicles, User Interface, Python API and Object Model, XML and Game Configuration

### gui.impl.lobby.platoon.platoon_helpers.isExpandedTierFilter

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (unitFilter, tierFilterList)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.impl.lobby.platoon.platoon_helpers.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.impl.lobby.platoon.platoon_helpers.removeNationFromTechName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (string)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- gui.impl.lobby.platoon.platoon_helpers.PLATOON - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.platoon.platoon_helpers.IHangarGuiController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.platoon.platoon_helpers.IHangarGuiController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_helpers.IHangarGuiController.IHangarGuiDynamicEconomics (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_helpers.IHangarGuiController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_helpers.IHangarGuiController.IHangarGuiSubSystem (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_helpers.IHangarGuiController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_helpers.IHangarGuiController.IHangarGuiProvidersHolder (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_helpers.IHangarGuiController - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.platoon_helpers.IHangarGuiController.sfController (Runtime property descriptor)
- gui.impl.lobby.platoon.platoon_helpers.IHangarGuiController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_helpers.IHangarGuiController.IHangarGuiScaleformController (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_helpers.IHangarGuiController - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.platoon_helpers.IHangarGuiController.dynamicEconomics (Runtime property descriptor)
- gui.impl.lobby.platoon.platoon_helpers.IHangarGuiController - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.platoon_helpers.IHangarGuiController.currentGuiProvider (Runtime property descriptor)
- gui.impl.lobby.platoon.platoon_helpers.WindowFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.platoon.platoon_helpers.WindowImpl - **INHERITS** -> frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- gui.impl.lobby.platoon.platoon_helpers.WindowImpl - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_helpers.WindowImpl._onClosed (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_helpers.WindowImpl - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_helpers.WindowImpl._onMinimize (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_helpers.WindowImpl - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_helpers.WindowImpl.center (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_helpers.WindowImpl - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.platoon_helpers.WindowImpl.area (Runtime property descriptor)
- gui.impl.lobby.platoon.platoon_helpers.WindowImpl - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_helpers.WindowImpl.move (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_helpers.WindowImpl - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_helpers.WindowImpl.cascade (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_helpers.WindowImpl - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_helpers.WindowImpl._onDecoratorReleased (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_helpers.WindowImpl - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.platoon_helpers.WindowImpl.windowModel (Runtime property descriptor)
- gui.impl.lobby.platoon.platoon_helpers.WindowImpl - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_helpers.WindowImpl._onDecoratorReady (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_helpers._CAPS - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_helpers._CAPS.init (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_helpers._CAPS - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_helpers._CAPS.checkAny (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_helpers._CAPS - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_helpers._CAPS.get (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_helpers._CAPS - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_helpers._CAPS.check (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_helpers._CAPS - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_helpers._CAPS.checkAll (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_helpers - **IMPORTS** -> helpers.i18n (Runtime module namespace reference)
- gui.impl.lobby.platoon.platoon_helpers.Position - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.impl.lobby.platoon.platoon_helpers.Position - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_helpers.Position._make (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_helpers.Position - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_helpers.Position._replace (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_helpers.Position - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_helpers.Position._asdict (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_helpers.Position - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.platoon_helpers.Position.y (Runtime property descriptor)
- gui.impl.lobby.platoon.platoon_helpers.Position - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.platoon_helpers.Position.x (Runtime property descriptor)
- gui.impl.lobby.platoon.platoon_helpers.BitfieldHelper - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_helpers.BitfieldHelper.unsetFlag (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_helpers.BitfieldHelper - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_helpers.BitfieldHelper.toggleBit (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_helpers.BitfieldHelper - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_helpers.BitfieldHelper.setFlag (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_helpers.BitfieldHelper - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_helpers.BitfieldHelper.unsetBit (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_helpers.BitfieldHelper - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_helpers.BitfieldHelper.compare (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_helpers.BitfieldHelper - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.platoon_helpers.BitfieldHelper.value (Runtime property descriptor)
- gui.impl.lobby.platoon.platoon_helpers.BitfieldHelper - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_helpers.BitfieldHelper.bitToFlag (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_helpers.BitfieldHelper - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_helpers.BitfieldHelper.isSetFlag (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_helpers.BitfieldHelper - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_helpers.BitfieldHelper.toggleFlag (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_helpers.BitfieldHelper - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_helpers.BitfieldHelper.isSetBit (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_helpers.BitfieldHelper - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_helpers.BitfieldHelper.setBit (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_helpers - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.impl.lobby.platoon.platoon_helpers - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.platoon.platoon_helpers.WindowLayer - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.platoon.platoon_helpers.IPlatoonController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.platoon.platoon_helpers.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_helpers.IPlatoonController.isTankLevelPreferenceEnabled (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_helpers.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_helpers.IPlatoonController.getPlatoonSlotsData (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_helpers.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_helpers.IPlatoonController.getCurrentSearchFlags (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_helpers.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_helpers.IPlatoonController.isInCoolDown (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_helpers.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_helpers.IPlatoonController.saveUserSearchFlags (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_helpers.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_helpers.IPlatoonController.isUnitWithPremium (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_helpers.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_helpers.IPlatoonController.getPrbEntity (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_helpers.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_helpers.IPlatoonController.requestPlayerQueueInfo (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_helpers.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_helpers.IPlatoonController.hasVehiclesForSearch (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_helpers.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_helpers.IPlatoonController.getAllowedTankLevels (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_helpers.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_helpers.IPlatoonController.isPlayerRoleAutoSearch (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_helpers.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_helpers.IPlatoonController.togglePlayerReadyAction (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_helpers.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_helpers.IPlatoonController.isAnyPlatoonUIShown (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_helpers.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_helpers.IPlatoonController.canSelectSquadSize (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_helpers.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_helpers.IPlatoonController.isInSearch (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_helpers.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_helpers.IPlatoonController.setPlatoonPopoverPosition (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_helpers.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_helpers.IPlatoonController.getSquadManStates (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_helpers.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_helpers.IPlatoonController.processPlatoonActions (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_helpers.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_helpers.IPlatoonController.canStartSearch (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_helpers.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_helpers.IPlatoonController.hasWelcomeWindow (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_helpers.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_helpers.IPlatoonController.cancelSearch (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_helpers.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_helpers.IPlatoonController.hasFreeSlot (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_helpers.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_helpers.IPlatoonController.getPlayerInfo (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_helpers.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_helpers.IPlatoonController.createPlatoon (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_helpers.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_helpers.IPlatoonController.getPrbEntityType (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_helpers.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_helpers.IPlatoonController.hasSearchSupport (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_helpers.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_helpers.IPlatoonController.isSearchingForPlayersEnabled (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_helpers.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_helpers.IPlatoonController.destroyUI (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_helpers.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_helpers.IPlatoonController.leavePlatoon (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_helpers.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_helpers.IPlatoonController.getUserSearchFlags (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_helpers.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_helpers.IPlatoonController.getMaxSlotCount (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_helpers.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_helpers.IPlatoonController.hasSelectorPopover (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_helpers.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_helpers.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_helpers.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_helpers.IPlatoonController.isInQueue (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_helpers.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_helpers.IPlatoonController.startSearch (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_helpers.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_helpers.IPlatoonController.isVOIPEnabled (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_helpers.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_helpers.IPlatoonController.getExpandedSearchFlags (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_helpers.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_helpers.IPlatoonController.resetUnitTierFilter (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_helpers.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_helpers.IPlatoonController.registerPlatoonTank (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_helpers.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_helpers.IPlatoonController.getChannelController (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_helpers.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_helpers.IPlatoonController.getPopoverParams (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_helpers.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_helpers.IPlatoonController.setPopoverParams (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_helpers.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_helpers.IPlatoonController.evaluateVisibility (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_helpers.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_helpers.IPlatoonController.isInPlatoon (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_helpers.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_helpers.IPlatoonController.getPermissions (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_helpers.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_helpers.IPlatoonController.buildExtendedSquadInfoVo (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_helpers.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_helpers.IPlatoonController.getFunctionalState (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_helpers.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_helpers.IPlatoonController.getQueueType (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_helpers - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- gui.impl.lobby.platoon.platoon_helpers - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.platoon.platoon_helpers.BonusState - **INHERITS** -> shared_utils.BitmaskHelper (Runtime class __bases__)
- gui.impl.lobby.platoon.platoon_helpers.BitmaskHelper - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.platoon.platoon_helpers.BitmaskHelper - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_helpers.BitmaskHelper.getSetBitIndexes (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_helpers.BitmaskHelper - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_helpers.BitmaskHelper.getSetBitsCount (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_helpers.BitmaskHelper - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_helpers.BitmaskHelper.hasAllBitsSet (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_helpers.BitmaskHelper - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_helpers.BitmaskHelper.iterateInt64SetBitsIndexes (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_helpers.BitmaskHelper - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_helpers.BitmaskHelper.remove (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_helpers.BitmaskHelper - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_helpers.BitmaskHelper.add (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_helpers.BitmaskHelper - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_helpers.BitmaskHelper.isBitSet (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_helpers.BitmaskHelper - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_helpers.BitmaskHelper.removeIfHas (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_helpers.BitmaskHelper - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_helpers.BitmaskHelper.hasAnyBitSet (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_helpers.BitmaskHelper - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_helpers.BitmaskHelper.addIfNot (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_helpers.BitmaskHelper - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_helpers.BitmaskHelper.iterateSetBitsIndexes (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_helpers.PreloadableWindow - **INHERITS** -> gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- gui.impl.lobby.platoon.platoon_helpers.PreloadableWindow - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_helpers.PreloadableWindow.preload (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_helpers.PreloadableWindow - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_helpers.PreloadableWindow._isPreloading (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_helpers.PreloadableWindow - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_helpers.PreloadableWindow._onContentReady (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_helpers.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.platoon.platoon_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_helpers.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_helpers.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_helpers.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_helpers.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_helpers.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_helpers.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_helpers.ILobbyContext - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.platoon_helpers.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.impl.lobby.platoon.platoon_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_helpers.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_helpers.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_helpers.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_helpers.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_helpers.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_helpers.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_helpers.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_helpers.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_helpers.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_helpers.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_helpers.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_helpers.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_helpers.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_helpers.ILobbyContext.update (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_helpers.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_helpers.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_helpers.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_helpers.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_helpers.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_helpers.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_helpers.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_helpers.ILobbyContext.clear (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_helpers.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_helpers.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.impl.lobby.platoon.platoon_helpers.ILobbyContext - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.platoon_helpers.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.impl.lobby.platoon.platoon_helpers.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.platoon_helpers.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)