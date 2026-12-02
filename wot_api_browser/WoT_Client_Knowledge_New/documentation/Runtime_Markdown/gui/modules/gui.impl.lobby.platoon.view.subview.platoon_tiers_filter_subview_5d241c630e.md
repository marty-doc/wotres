# gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview
- **Objects:** 230
- **Updated:** 2026-12-02 11:13:08

## Objects

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/platoon/view/subview/platoon_tiers_filter_subview.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "BitfieldHelper", 
    "GAME", 
    "IItemsCache", 
    "ILobbyContext", 
    "IPlatoonController", 
    "ISettingsCore", 
    "MAX_VEHICLE_LEVEL", 
    "MIN_VEHICLE_LEVEL", 
    "PopOverViewImpl", 
    "R", 
    "SearchFilterTypes", 
    "SettingsModel", 
    "SettingsPopover", 
    "TierButtonModel", 
    "TiersFilterSubview", 
    "UnitAssemblerSearchFlags", 
    "ViewImpl", 
    "ViewModel", 
    "ViewSettings", 
    "_logger", 
    "dependency", 
    "logging"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.BitfieldHelper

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

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.BitfieldHelper.bitToFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (bit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.BitfieldHelper"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.BitfieldHelper.compare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.BitfieldHelper"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.BitfieldHelper.isSetBit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.BitfieldHelper"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.BitfieldHelper.isSetFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.BitfieldHelper"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.BitfieldHelper.setBit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.BitfieldHelper"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.BitfieldHelper.setFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.BitfieldHelper"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.BitfieldHelper.toggleBit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.BitfieldHelper"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.BitfieldHelper.toggleFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.BitfieldHelper"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.BitfieldHelper.unsetBit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.BitfieldHelper"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.BitfieldHelper.unsetFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, flag)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.BitfieldHelper"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.BitfieldHelper.value

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.BitfieldHelper"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.GAME

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 76, 
  "attribute_names": [
    "ANONYMIZER", 
    "BATTLE_LOADING_INFO", 
    "BATTLE_LOADING_RANKED_INFO", 
    "CAROUSEL_TYPE", 
    "CHAT_CONTACTS_LIST_ONLY", 
    "COMMANDER_CAM", 
    "COMP7_MINIMAP_SIZE", 
    "CUSTOMIZATION_DISPLAY_TYPE", 
    "DATE_TIME_MESSAGE_INDEX", 
    "DISABLE_BATTLE_CHAT", 
    "DISPLAY_PLATOON_MEMBERS", 
    "DOUBLE_CAROUSEL_TYPE", 
    "DYNAMIC_CAMERA", 
    "ENABLE_BATTLE_NOTIFIER", 
    "ENABLE_OL_FILTER", 
    "ENABLE_REPAIR_TIMER", 
    "ENABLE_SERVER_AIM", 
    "ENABLE_SPAM_FILTER", 
    "ENABLE_SPEEDOMETER", 
    "EPIC_RANDOM_PLAYERS_PANELS_STATE", 
    "GAMEPLAY_CTF", 
    "GAMEPLAY_MASK", 
    "HANGAR_CAM_PARALLAX_ENABLED", 
    "HANGAR_CAM_PERIOD", 
    "HULLLOCK_ENABLED", 
    "INCREASED_ZOOM", 
    "INVITES_FROM_FRIENDS", 
    "LENS_EFFECT", 
    "LIMITED_UI_ACTIVE", 
    "LOGIN_SERVER_SELECTION", 
    "MINIMAP_ALPHA", 
    "MINIMAP_ALPHA_ENABLED", 
    "MINIMAP_DRAW_RANGE", 
    "MINIMAP_MAX_VIEW_RANGE", 
    "MINIMAP_MIN_SPOTTING_RANGE", 
    "MINIMAP_SIZE", 
    "MINIMAP_VIEW_RANGE", 
    "NEWBIE_BATTLE_HINTS", 
    "NEWBIE_PREBATTLE_HINTS", 
    "PLAYERS_PANELS_SHOW_LEVELS", 
    "PLAYERS_PANELS_SHOW_TYPES", 
    "PLAYERS_PANELS_STATE", 
    "POSTMORTEM_MODE", 
    "PRE_COMMANDER_CAM", 
    "RECEIVE_CLAN_INVITES_NOTIFICATIONS", 
    "RECEIVE_FRIENDSHIP_REQUEST", 
    "RECEIVE_INVITES_IN_BATTLE", 
    "REPLAY_ENABLED", 
    "SCROLL_SMOOTHING", 
    "SHOW_ARTY_HIT_ON_MAP", 
    "SHOW_DAMAGE_ICON", 
    "SHOW_DATE_MESSAGE", 
    "SHOW_DOGTAG_TO_KILLER", 
    "SHOW_KILLERS_DOGTAG", 
    "SHOW_MARKS_ON_GUN", 
    "SHOW_PERSONAL_ANIMATED_DOGTAG", 
    "SHOW_SECTOR_ON_MAP", 
    "SHOW_TIME_MESSAGE", 
    "SHOW_VECTOR_ON_MAP", 
    "SHOW_VEHICLES_COUNTER", 
    "SHOW_VEHICLE_HP_IN_MINIMAP", 
    "SHOW_VEHICLE_HP_IN_PLAYERS_PANEL", 
    "SHOW_VEH_MODELS_ON_MAP", 
    "SHOW_VICTIMS_DOGTAG", 
    "SNIPER_MODE_BY_SHIFT", 
    "SNIPER_MODE_STABILIZATION", 
    "SNIPER_MODE_SWINGING_ENABLED", 
    "SNIPER_ZOOM", 
    "STORE_RECEIVER_IN_BATTLE", 
    "SWITCH_SETUPS_IN_LOADING", 
    "TRAINING_MINIMAP_SIZE", 
    "UNIT_FILTER", 
    "VEHICLE_CAROUSEL_STATS", 
    "W2GT_ENABLE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IItemsCache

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

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IItemsCache"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IItemsCache"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IItemsCache"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IItemsCache"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IItemsCache"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext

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

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Localization and Text

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Localization and Text

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Localization and Text

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Localization and Text, Resources and Configuration

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Localization and Text, Resources and Configuration

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Localization and Text

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController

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

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.buildExtendedSquadInfoVo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.canSelectSquadSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.canStartSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.cancelSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.createPlatoon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.destroyUI

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController"
}

**Additional Topics:** Damage and Destruction, Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.evaluateVisibility

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController"
}

**Additional Topics:** Detection and Visibility, Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.getAllowedTankLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prebattleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.getChannelController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.getCurrentSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.getExpandedSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.getFunctionalState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.getMaxSlotCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.getPermissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Missions and Objectives, Security and Validation

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.getPlatoonSlotsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.getPlayerInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.getPopoverParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.getPrbEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.getPrbEntityType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.getQueueType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.getSquadManStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.getUserSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.hasFreeSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.hasSearchSupport

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.hasSelectorPopover

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.hasVehiclesForSearch

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.hasWelcomeWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController"
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.isAnyPlatoonUIShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.isInCoolDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.isInPlatoon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.isInQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.isInSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.isPlayerRoleAutoSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.isSearchingForPlayersEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.isTankLevelPreferenceEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.isUnitWithPremium

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.isVOIPEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.leavePlatoon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slots)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.processPlatoonActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mapID, entity, currentVehicle, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.registerPlatoonTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, platoonTank)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.requestPlayerQueueInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.resetUnitTierFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.saveUserSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.setPlatoonPopoverPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xPopoverOffset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.setPopoverParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.startSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.togglePlayerReadyAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "applySetting", 
    "applySettings", 
    "applyStorages", 
    "clear", 
    "clearStorages", 
    "confirmChanges", 
    "fini", 
    "getApplyMethod", 
    "getSetting", 
    "init", 
    "interfaceScale", 
    "isReady", 
    "isSettingChanged", 
    "onOnceOnlyHintsChanged", 
    "onSettingsApplied", 
    "onSettingsChanged", 
    "onSettingsReady", 
    "options", 
    "packSettings", 
    "previewSetting", 
    "revertSettings", 
    "serverSettings", 
    "setOverrideSettings", 
    "storages", 
    "unsetOverrideSettings"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.MAX_VEHICLE_LEVEL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

11

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.MIN_VEHICLE_LEVEL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.PopOverViewImpl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "isCloseBtnVisible"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.PopOverViewImpl.isCloseBtnVisible

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.PopOverViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.SearchFilterTypes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "TIER", 
    "VOICE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.SearchFilterTypes._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.SearchFilterTypes"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.SettingsModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg", 
    "_initialize", 
    "getSearchFilterTypes", 
    "getSearchFilterTypesType", 
    "getTiersSettingsType", 
    "getVoiceSettingsType", 
    "setSearchFilterTypes", 
    "tiersSettings", 
    "voiceSettings"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel", 
    "typing.Generic"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.SettingsModel._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.SettingsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.SettingsModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.SettingsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.SettingsModel.getSearchFilterTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.SettingsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.SettingsModel.getSearchFilterTypesType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.SettingsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.SettingsModel.getTiersSettingsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.SettingsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.SettingsModel.getVoiceSettingsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.SettingsModel"
}

**Additional Topics:** Sound and Audio, Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.SettingsModel.setSearchFilterTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.SettingsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.SettingsModel.tiersSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.SettingsModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.SettingsModel.voiceSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.SettingsModel"
}

**Additional Topics:** Sound and Audio, Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.SettingsPopover

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.PopOverViewImpl"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.SettingsPopover._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.SettingsPopover"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TierButtonModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_initialize", 
    "getIsEnabled", 
    "getIsSelected", 
    "getTier", 
    "setIsEnabled", 
    "setIsSelected", 
    "setTier"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TierButtonModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TierButtonModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TierButtonModel.getIsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TierButtonModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TierButtonModel.getIsSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TierButtonModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TierButtonModel.getTier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TierButtonModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TierButtonModel.setIsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TierButtonModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TierButtonModel.setIsSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TierButtonModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TierButtonModel.setTier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TierButtonModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TiersFilterSubview

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "_TiersFilterSubview__addListeners", 
    "_TiersFilterSubview__createTierButton", 
    "_TiersFilterSubview__isTierAvailable", 
    "_TiersFilterSubview__itemsCache", 
    "_TiersFilterSubview__lobbyContext", 
    "_TiersFilterSubview__onSettingsChanged", 
    "_TiersFilterSubview__onSwitchTier", 
    "_TiersFilterSubview__onSwitchVoiceChat", 
    "_TiersFilterSubview__platoonCtrl", 
    "_TiersFilterSubview__removeListeners", 
    "_TiersFilterSubview__settingsCore", 
    "_TiersFilterSubview__updateTierSettings", 
    "_TiersFilterSubview__updateVoiceChat", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_onLoading", 
    "update", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TiersFilterSubview._TiersFilterSubview__addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TiersFilterSubview"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TiersFilterSubview._TiersFilterSubview__createTierButton

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (tierArray, tier, isTierAvailable, isSelected)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TiersFilterSubview"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TiersFilterSubview._TiersFilterSubview__isTierAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TiersFilterSubview"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TiersFilterSubview._TiersFilterSubview__onSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TiersFilterSubview"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TiersFilterSubview._TiersFilterSubview__onSwitchTier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TiersFilterSubview"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TiersFilterSubview._TiersFilterSubview__onSwitchVoiceChat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TiersFilterSubview"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TiersFilterSubview._TiersFilterSubview__removeListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TiersFilterSubview"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TiersFilterSubview._TiersFilterSubview__updateTierSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TiersFilterSubview"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TiersFilterSubview._TiersFilterSubview__updateVoiceChat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TiersFilterSubview"
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Social Features and Communication

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TiersFilterSubview._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TiersFilterSubview"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TiersFilterSubview._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TiersFilterSubview"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TiersFilterSubview.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TiersFilterSubview"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TiersFilterSubview.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TiersFilterSubview"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.UnitAssemblerSearchFlags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "ALL_VEH_TIERS", 
    "DESTROY_UNIT_ON_ABORT", 
    "NO_FILTER", 
    "USE_VOICE", 
    "VEH_TIER_1", 
    "VEH_TIER_10", 
    "VEH_TIER_11", 
    "VEH_TIER_2", 
    "VEH_TIER_3", 
    "VEH_TIER_4", 
    "VEH_TIER_5", 
    "VEH_TIER_6", 
    "VEH_TIER_7", 
    "VEH_TIER_8", 
    "VEH_TIER_9"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewImpl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_ViewImpl__createAdvancedTooltipContentWindow", 
    "_ViewImpl__createBackportPopOverContent", 
    "_ViewImpl__createSpecialTooltipContentWindow", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getPopOverLayer", 
    "_onLoading", 
    "createContextMenu", 
    "createContextMenuContent", 
    "createPopOver", 
    "createPopOverContent", 
    "createToolTip", 
    "createToolTipContent", 
    "gui", 
    "prepareBackportPopOverArgs", 
    "prepareBackportTooltipArgs"
  ], 
  "bases": [
    "frameworks.wulf.view.view.View", 
    "helpers.events_handler.EventsHandler", 
    "py2to3.patched_typing.Generic"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewImpl"
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewImpl"
}

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 47, 
  "attribute_names": [
    "_addArrayProperty", 
    "_addBoolProperty", 
    "_addCommand", 
    "_addMapProperty", 
    "_addNumberProperty", 
    "_addProperty", 
    "_addPropertyAsPyObjectEntity", 
    "_addRealProperty", 
    "_addResourceProperty", 
    "_addStringProperty", 
    "_addViewModelProperty", 
    "_addViewProperty", 
    "_getArray", 
    "_getBool", 
    "_getMap", 
    "_getNumber", 
    "_getReal", 
    "_getResource", 
    "_getString", 
    "_getValue", 
    "_getView", 
    "_getViewModel", 
    "_initialize", 
    "_setArray", 
    "_setBool", 
    "_setMap", 
    "_setNumber", 
    "_setReal", 
    "_setResource", 
    "_setString", 
    "_setValue", 
    "_setView", 
    "_setViewModel", 
    "commit", 
    "hold", 
    "proxy", 
    "rollback", 
    "transaction"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel._addArrayProperty

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel._addBoolProperty

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel._addCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel._addMapProperty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel._addNumberProperty

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel._addProperty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, propertyType, defaultValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel._addPropertyAsPyObjectEntity

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel._addRealProperty

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel._addResourceProperty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, defaultValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel._addStringProperty

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel._addViewModelProperty

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, defaultValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel._addViewProperty

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel._getArray

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel._getBool

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel._getMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel._getNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel._getReal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel._getResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel._getString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel._getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, propertyType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel._getView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel._getViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel._setArray

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel._setBool

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel._setMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel._setNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel._setReal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel._setResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel._setString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel._setValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, propertyType, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel._setView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, pyValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel._setViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel.commit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel.hold

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel.rollback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel.transaction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Store and Purchases

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_ViewSettings__proxy", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "args", 
    "clear", 
    "flags", 
    "kwargs", 
    "layoutID", 
    "model", 
    "proxy", 
    "sharedLayoutID"
  ], 
  "bases": [
    "py2to3.patched_typing.Generic"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview._logger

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

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

## Relationships

- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TiersFilterSubview - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TiersFilterSubview - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TiersFilterSubview._finalize (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TiersFilterSubview - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TiersFilterSubview._TiersFilterSubview__onSwitchVoiceChat (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TiersFilterSubview - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TiersFilterSubview.viewModel (Runtime property descriptor)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TiersFilterSubview - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TiersFilterSubview.update (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TiersFilterSubview - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TiersFilterSubview._TiersFilterSubview__isTierAvailable (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TiersFilterSubview - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TiersFilterSubview._TiersFilterSubview__removeListeners (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TiersFilterSubview - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TiersFilterSubview._TiersFilterSubview__onSwitchTier (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TiersFilterSubview - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TiersFilterSubview._onLoading (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TiersFilterSubview - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TiersFilterSubview._TiersFilterSubview__createTierButton (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TiersFilterSubview - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TiersFilterSubview._TiersFilterSubview__updateTierSettings (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TiersFilterSubview - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TiersFilterSubview._TiersFilterSubview__updateVoiceChat (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TiersFilterSubview - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TiersFilterSubview._TiersFilterSubview__addListeners (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TiersFilterSubview - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TiersFilterSubview._TiersFilterSubview__onSettingsChanged (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.GAME - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext.update (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext.clear (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.SettingsModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.SettingsModel - **INHERITS** -> typing.Generic (Runtime class __bases__)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.SettingsModel - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.SettingsModel.tiersSettings (Runtime property descriptor)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.SettingsModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.SettingsModel._gorg (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.SettingsModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.SettingsModel._initialize (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.SettingsModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.SettingsModel.getTiersSettingsType (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.SettingsModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.SettingsModel.getSearchFilterTypesType (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.SettingsModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.SettingsModel.getSearchFilterTypes (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.SettingsModel - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.SettingsModel.voiceSettings (Runtime property descriptor)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.SettingsModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.SettingsModel.setSearchFilterTypes (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.SettingsModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.SettingsModel.getVoiceSettingsType (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.SearchFilterTypes - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.SearchFilterTypes - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.SearchFilterTypes._member_type_ (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore.isReady (Runtime property descriptor)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore.applySetting (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore.fini (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore.packSettings (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore.clear (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore.init (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore.getSetting (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore.storages (Runtime property descriptor)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore.options (Runtime property descriptor)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore.applySettings (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.BitfieldHelper - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.BitfieldHelper.unsetFlag (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.BitfieldHelper - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.BitfieldHelper.toggleBit (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.BitfieldHelper - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.BitfieldHelper.setFlag (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.BitfieldHelper - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.BitfieldHelper.unsetBit (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.BitfieldHelper - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.BitfieldHelper.compare (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.BitfieldHelper - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.BitfieldHelper.value (Runtime property descriptor)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.BitfieldHelper - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.BitfieldHelper.bitToFlag (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.BitfieldHelper - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.BitfieldHelper.isSetFlag (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.BitfieldHelper - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.BitfieldHelper.toggleFlag (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.BitfieldHelper - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.BitfieldHelper.isSetBit (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.BitfieldHelper - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.BitfieldHelper.setBit (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.UnitAssemblerSearchFlags - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel._setReal (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel._getBool (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel._getMap (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel._getValue (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel._addResourceProperty (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel._addCommand (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel._getViewModel (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel._addStringProperty (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel._setArray (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel._setResource (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel._getArray (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel._getNumber (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel._addMapProperty (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel._addProperty (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel._setNumber (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel._setView (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel.rollback (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel._addArrayProperty (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel._getView (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel._addRealProperty (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel._addNumberProperty (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel._setMap (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel._setString (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel._getResource (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel._addPropertyAsPyObjectEntity (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel._getString (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel.hold (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel._setBool (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel._addViewModelProperty (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel.transaction (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel._setViewModel (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel._setValue (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel._getReal (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel._addBoolProperty (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel._addViewProperty (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewModel.commit (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TierButtonModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TierButtonModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TierButtonModel.getTier (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TierButtonModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TierButtonModel._initialize (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TierButtonModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TierButtonModel.getIsEnabled (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TierButtonModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TierButtonModel.getIsSelected (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TierButtonModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TierButtonModel.setIsEnabled (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TierButtonModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TierButtonModel.setIsSelected (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TierButtonModel - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.TierButtonModel.setTier (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.PopOverViewImpl - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.PopOverViewImpl - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.PopOverViewImpl.isCloseBtnVisible (Runtime property descriptor)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.SettingsPopover - **INHERITS** -> gui.impl.pub.view_impl.PopOverViewImpl (Runtime class __bases__)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.SettingsPopover - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.SettingsPopover._onLoading (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewSettings.sharedLayoutID (Runtime property descriptor)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewSettings.layoutID (Runtime property descriptor)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewSettings - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewSettings.clear (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewSettings.flags (Runtime property descriptor)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewSettings.proxy (Runtime property descriptor)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewSettings - **DECLARES_PROPERTY** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewSettings.model (Runtime property descriptor)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewImpl._finalize (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewImpl.createPopOver (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewImpl.createContextMenu (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewImpl.createPopOverContent (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewImpl._onLoading (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewImpl.createContextMenuContent (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewImpl.createToolTip (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewImpl._getPopOverLayer (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewImpl.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewImpl - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.isTankLevelPreferenceEnabled (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.getPlatoonSlotsData (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.getCurrentSearchFlags (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.isInCoolDown (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.saveUserSearchFlags (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.isUnitWithPremium (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.getPrbEntity (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.requestPlayerQueueInfo (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.hasVehiclesForSearch (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.getAllowedTankLevels (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.isPlayerRoleAutoSearch (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.togglePlayerReadyAction (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.isAnyPlatoonUIShown (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.canSelectSquadSize (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.isInSearch (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.setPlatoonPopoverPosition (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.getSquadManStates (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.processPlatoonActions (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.canStartSearch (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.hasWelcomeWindow (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.cancelSearch (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.hasFreeSlot (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.getPlayerInfo (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.createPlatoon (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.getPrbEntityType (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.hasSearchSupport (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.isSearchingForPlayersEnabled (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.destroyUI (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.leavePlatoon (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.getUserSearchFlags (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.getMaxSlotCount (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.hasSelectorPopover (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.isInQueue (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.startSearch (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.isVOIPEnabled (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.getExpandedSearchFlags (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.resetUnitTierFilter (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.registerPlatoonTank (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.getChannelController (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.getPopoverParams (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.setPopoverParams (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.evaluateVisibility (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.isInPlatoon (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.getPermissions (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.buildExtendedSquadInfoVo (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.getFunctionalState (Runtime class dictionary)
- gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController - **DECLARES_METHOD** -> gui.impl.lobby.platoon.view.subview.platoon_tiers_filter_subview.IPlatoonController.getQueueType (Runtime class dictionary)