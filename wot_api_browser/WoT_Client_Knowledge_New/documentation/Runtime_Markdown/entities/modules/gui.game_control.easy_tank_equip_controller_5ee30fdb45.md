# gui.game_control.easy_tank_equip_controller

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Entities and Components
- **Identifier:** REPL://module/gui.game_control.easy_tank_equip_controller
- **Objects:** 61
- **Updated:** 2026-12-02 11:05:16

## Objects

### gui.game_control.easy_tank_equip_controller

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/game_control/easy_tank_equip_controller.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "Configs", 
    "EasyTankEquipConfig", 
    "EasyTankEquipController", 
    "Event", 
    "IEasyTankEquipController", 
    "ILobbyContext", 
    "Optional", 
    "TYPE_CHECKING", 
    "_EasyTankEquipProvider", 
    "absolute_import", 
    "dependency"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.game_control.easy_tank_equip_controller.Configs

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 58, 
  "attribute_names": [
    "AB_FEATURE_TEST", 
    "ACHIEVEMENTS20_CONFIG", 
    "ADVANCED_ACHIEVEMENTS_CONFIG", 
    "ARENA_DYN_OBSTACLES_CONFIG", 
    "BATTLE_MATTERS_CONFIG", 
    "BATTLE_ROYALE_CONFIG", 
    "CHALLENGES_CONFIG", 
    "COLLECTIONS_CONFIG", 
    "COMMENDATIONS_CONFIG", 
    "CRYSTAL_REWARDS_CONFIG", 
    "CUSTOMIZATION_QUESTS", 
    "EASY_TANK_EQUIP_CONFIG", 
    "EPIC_CONFIG", 
    "FAIRPLAY_CONFIG", 
    "GAMEFACE_HUD_CONFIG", 
    "GIFTS_CONFIG", 
    "INGAME_TOURNAMENT_CONFIG", 
    "LIMITED_UI_CONFIG", 
    "LIVE_OPS_EVENTS_CONFIG", 
    "LOOTBOXES_TOOLTIP_CONFIG", 
    "MAPBOX_CONFIG", 
    "MAPS_IN_DEVELOPMENT_CONFIG", 
    "NOVICE_MATCHMAKING_SYSTEM", 
    "PERIPHERY_ROUTING_CONFIG", 
    "PERSONAL_RESERVES_CONFIG", 
    "PLAYER_SATISFACTION_CONFIG", 
    "PLAY_LIMITS_CONFIG", 
    "POSTMORTEM_SETTINGS_CONFIG", 
    "PRESTIGE_CONFIG", 
    "PRESTIGE_MILESTONES_CONFIG", 
    "PRE_BATTLE_HIGHLIGHTS_CONFIG", 
    "PRE_MODERATION_CONFIG", 
    "REFERRAL_PROGRAM_CONFIG", 
    "RENEWABLE_SUBSCRIPTION_CONFIG", 
    "SENIORITY_AWARDS_CONFIG", 
    "SPAM_PROTECTION_CONFIG", 
    "STEAM_SHADE_CONFIG", 
    "SYSTEM_CHANNELS", 
    "TRIGGER_SYSTEM_CONFIG", 
    "UI_LOGGING", 
    "UNIT_ASSEMBLER_CONFIG", 
    "VEH_PLAYLISTS_CONFIG", 
    "W2GT_CONFIG", 
    "WEEKLY_QUESTS_CONFIG", 
    "WEEKLY_QUESTS_CONFIGS", 
    "WINBACK_CONFIG", 
    "WTR_CONFIG", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Vehicles

### gui.game_control.easy_tank_equip_controller.Configs._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.easy_tank_equip_controller.Configs"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Vehicles

### gui.game_control.easy_tank_equip_controller.EasyTankEquipConfig

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "asDict", 
    "replace"
  ], 
  "bases": [
    "helpers.server_settings.EasyTankEquipConfig"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Vehicles

### gui.game_control.easy_tank_equip_controller.EasyTankEquipConfig.asDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.easy_tank_equip_controller.EasyTankEquipConfig"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Vehicles

### gui.game_control.easy_tank_equip_controller.EasyTankEquipConfig.replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.easy_tank_equip_controller.EasyTankEquipConfig"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Vehicles

### gui.game_control.easy_tank_equip_controller.EasyTankEquipController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_EasyTankEquipController__lobbyContext", 
    "_EasyTankEquipController__onSettingsChanged", 
    "_EasyTankEquipController__removeListeners", 
    "config", 
    "fini", 
    "getLoadoutByVehicleID", 
    "onAccountBecomeNonPlayer", 
    "onDisconnected", 
    "onLobbyInited", 
    "onLobbyStarted"
  ], 
  "bases": [
    "skeletons.gui.game_control.IEasyTankEquipController"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.game_control.easy_tank_equip_controller.EasyTankEquipController._EasyTankEquipController__onSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.easy_tank_equip_controller.EasyTankEquipController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Vehicles

### gui.game_control.easy_tank_equip_controller.EasyTankEquipController._EasyTankEquipController__removeListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.easy_tank_equip_controller.EasyTankEquipController"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Vehicles

### gui.game_control.easy_tank_equip_controller.EasyTankEquipController.config

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.easy_tank_equip_controller.EasyTankEquipController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Vehicles

### gui.game_control.easy_tank_equip_controller.EasyTankEquipController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.easy_tank_equip_controller.EasyTankEquipController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.game_control.easy_tank_equip_controller.EasyTankEquipController.getLoadoutByVehicleID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.easy_tank_equip_controller.EasyTankEquipController"
}

**Additional Topics:** Vehicles

### gui.game_control.easy_tank_equip_controller.EasyTankEquipController.onAccountBecomeNonPlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.easy_tank_equip_controller.EasyTankEquipController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.game_control.easy_tank_equip_controller.EasyTankEquipController.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.easy_tank_equip_controller.EasyTankEquipController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.game_control.easy_tank_equip_controller.EasyTankEquipController.onLobbyInited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.easy_tank_equip_controller.EasyTankEquipController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.game_control.easy_tank_equip_controller.EasyTankEquipController.onLobbyStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.easy_tank_equip_controller.EasyTankEquipController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.game_control.easy_tank_equip_controller.IEasyTankEquipController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "config", 
    "getLoadoutByVehicleID", 
    "onUpdated"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.game_control.easy_tank_equip_controller.IEasyTankEquipController.config

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.easy_tank_equip_controller.IEasyTankEquipController"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Vehicles

### gui.game_control.easy_tank_equip_controller.IEasyTankEquipController.getLoadoutByVehicleID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.easy_tank_equip_controller.IEasyTankEquipController"
}

**Additional Topics:** Vehicles

### gui.game_control.easy_tank_equip_controller.ILobbyContext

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

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Vehicles

### gui.game_control.easy_tank_equip_controller.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.easy_tank_equip_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Vehicles

### gui.game_control.easy_tank_equip_controller.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.easy_tank_equip_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Vehicles

### gui.game_control.easy_tank_equip_controller.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.easy_tank_equip_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Vehicles

### gui.game_control.easy_tank_equip_controller.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.easy_tank_equip_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Vehicles

### gui.game_control.easy_tank_equip_controller.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.easy_tank_equip_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Vehicles

### gui.game_control.easy_tank_equip_controller.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.easy_tank_equip_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Vehicles

### gui.game_control.easy_tank_equip_controller.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.easy_tank_equip_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Vehicles

### gui.game_control.easy_tank_equip_controller.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.easy_tank_equip_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Vehicles

### gui.game_control.easy_tank_equip_controller.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.easy_tank_equip_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.game_control.easy_tank_equip_controller.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.easy_tank_equip_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.easy_tank_equip_controller.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.easy_tank_equip_controller.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.easy_tank_equip_controller.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.easy_tank_equip_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, User Interface

### gui.game_control.easy_tank_equip_controller.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.easy_tank_equip_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Vehicles

### gui.game_control.easy_tank_equip_controller.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.easy_tank_equip_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Vehicles

### gui.game_control.easy_tank_equip_controller.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.easy_tank_equip_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Vehicles

### gui.game_control.easy_tank_equip_controller.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.easy_tank_equip_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Vehicles

### gui.game_control.easy_tank_equip_controller.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.easy_tank_equip_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Vehicles

### gui.game_control.easy_tank_equip_controller.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.easy_tank_equip_controller.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.easy_tank_equip_controller.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.easy_tank_equip_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Vehicles

### gui.game_control.easy_tank_equip_controller.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.easy_tank_equip_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Vehicles

### gui.game_control.easy_tank_equip_controller.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.easy_tank_equip_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Vehicles

### gui.game_control.easy_tank_equip_controller.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.easy_tank_equip_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Vehicles

### gui.game_control.easy_tank_equip_controller.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.easy_tank_equip_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Vehicles

### gui.game_control.easy_tank_equip_controller.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.easy_tank_equip_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Vehicles

### gui.game_control.easy_tank_equip_controller.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.easy_tank_equip_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Localization and Text

### gui.game_control.easy_tank_equip_controller.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.easy_tank_equip_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Vehicles

### gui.game_control.easy_tank_equip_controller.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.easy_tank_equip_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Vehicles

### gui.game_control.easy_tank_equip_controller.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.easy_tank_equip_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Vehicles

### gui.game_control.easy_tank_equip_controller.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.easy_tank_equip_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Vehicles

### gui.game_control.easy_tank_equip_controller.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.easy_tank_equip_controller.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.easy_tank_equip_controller.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.easy_tank_equip_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Vehicles

### gui.game_control.easy_tank_equip_controller.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.easy_tank_equip_controller.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface, Localization and Text

### gui.game_control.easy_tank_equip_controller.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.easy_tank_equip_controller.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text, Vehicles

### gui.game_control.easy_tank_equip_controller.Optional

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.game_control.easy_tank_equip_controller.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.game_control.easy_tank_equip_controller._EasyTankEquipProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "clear", 
    "getLoadoutByVehicleID", 
    "start", 
    "stop", 
    "updateCacheData"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.game_control.easy_tank_equip_controller._EasyTankEquipProvider.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.easy_tank_equip_controller._EasyTankEquipProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.game_control.easy_tank_equip_controller._EasyTankEquipProvider.getLoadoutByVehicleID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.easy_tank_equip_controller._EasyTankEquipProvider"
}

**Additional Topics:** Vehicles

### gui.game_control.easy_tank_equip_controller._EasyTankEquipProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.easy_tank_equip_controller._EasyTankEquipProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.game_control.easy_tank_equip_controller._EasyTankEquipProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.easy_tank_equip_controller._EasyTankEquipProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### gui.game_control.easy_tank_equip_controller._EasyTankEquipProvider.updateCacheData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.easy_tank_equip_controller._EasyTankEquipProvider"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

## Relationships

- gui.game_control.easy_tank_equip_controller.IEasyTankEquipController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.easy_tank_equip_controller.IEasyTankEquipController - **DECLARES_PROPERTY** -> gui.game_control.easy_tank_equip_controller.IEasyTankEquipController.config (Runtime property descriptor)
- gui.game_control.easy_tank_equip_controller.IEasyTankEquipController - **DECLARES_METHOD** -> gui.game_control.easy_tank_equip_controller.IEasyTankEquipController.getLoadoutByVehicleID (Runtime class dictionary)
- gui.game_control.easy_tank_equip_controller.EasyTankEquipController - **INHERITS** -> skeletons.gui.game_control.IEasyTankEquipController (Runtime class __bases__)
- gui.game_control.easy_tank_equip_controller.EasyTankEquipController - **DECLARES_METHOD** -> gui.game_control.easy_tank_equip_controller.EasyTankEquipController._EasyTankEquipController__onSettingsChanged (Runtime class dictionary)
- gui.game_control.easy_tank_equip_controller.EasyTankEquipController - **DECLARES_METHOD** -> gui.game_control.easy_tank_equip_controller.EasyTankEquipController._EasyTankEquipController__removeListeners (Runtime class dictionary)
- gui.game_control.easy_tank_equip_controller.EasyTankEquipController - **DECLARES_METHOD** -> gui.game_control.easy_tank_equip_controller.EasyTankEquipController.onLobbyStarted (Runtime class dictionary)
- gui.game_control.easy_tank_equip_controller.EasyTankEquipController - **DECLARES_METHOD** -> gui.game_control.easy_tank_equip_controller.EasyTankEquipController.getLoadoutByVehicleID (Runtime class dictionary)
- gui.game_control.easy_tank_equip_controller.EasyTankEquipController - **DECLARES_METHOD** -> gui.game_control.easy_tank_equip_controller.EasyTankEquipController.fini (Runtime class dictionary)
- gui.game_control.easy_tank_equip_controller.EasyTankEquipController - **DECLARES_METHOD** -> gui.game_control.easy_tank_equip_controller.EasyTankEquipController.onAccountBecomeNonPlayer (Runtime class dictionary)
- gui.game_control.easy_tank_equip_controller.EasyTankEquipController - **DECLARES_METHOD** -> gui.game_control.easy_tank_equip_controller.EasyTankEquipController.onDisconnected (Runtime class dictionary)
- gui.game_control.easy_tank_equip_controller.EasyTankEquipController - **DECLARES_PROPERTY** -> gui.game_control.easy_tank_equip_controller.EasyTankEquipController.config (Runtime property descriptor)
- gui.game_control.easy_tank_equip_controller.EasyTankEquipController - **DECLARES_METHOD** -> gui.game_control.easy_tank_equip_controller.EasyTankEquipController.onLobbyInited (Runtime class dictionary)
- gui.game_control.easy_tank_equip_controller - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.game_control.easy_tank_equip_controller.EasyTankEquipConfig - **INHERITS** -> helpers.server_settings.EasyTankEquipConfig (Runtime class __bases__)
- gui.game_control.easy_tank_equip_controller.EasyTankEquipConfig - **DECLARES_METHOD** -> gui.game_control.easy_tank_equip_controller.EasyTankEquipConfig.asDict (Runtime class dictionary)
- gui.game_control.easy_tank_equip_controller.EasyTankEquipConfig - **DECLARES_METHOD** -> gui.game_control.easy_tank_equip_controller.EasyTankEquipConfig.replace (Runtime class dictionary)
- gui.game_control.easy_tank_equip_controller.Configs - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.game_control.easy_tank_equip_controller.Configs - **DECLARES_METHOD** -> gui.game_control.easy_tank_equip_controller.Configs._member_type_ (Runtime class dictionary)
- gui.game_control.easy_tank_equip_controller - **IMPORTS** -> Event (Runtime module namespace reference)
- gui.game_control.easy_tank_equip_controller._EasyTankEquipProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.easy_tank_equip_controller._EasyTankEquipProvider - **DECLARES_METHOD** -> gui.game_control.easy_tank_equip_controller._EasyTankEquipProvider.start (Runtime class dictionary)
- gui.game_control.easy_tank_equip_controller._EasyTankEquipProvider - **DECLARES_METHOD** -> gui.game_control.easy_tank_equip_controller._EasyTankEquipProvider.updateCacheData (Runtime class dictionary)
- gui.game_control.easy_tank_equip_controller._EasyTankEquipProvider - **DECLARES_METHOD** -> gui.game_control.easy_tank_equip_controller._EasyTankEquipProvider.clear (Runtime class dictionary)
- gui.game_control.easy_tank_equip_controller._EasyTankEquipProvider - **DECLARES_METHOD** -> gui.game_control.easy_tank_equip_controller._EasyTankEquipProvider.stop (Runtime class dictionary)
- gui.game_control.easy_tank_equip_controller._EasyTankEquipProvider - **DECLARES_METHOD** -> gui.game_control.easy_tank_equip_controller._EasyTankEquipProvider.getLoadoutByVehicleID (Runtime class dictionary)
- gui.game_control.easy_tank_equip_controller.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.easy_tank_equip_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.easy_tank_equip_controller.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.game_control.easy_tank_equip_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.easy_tank_equip_controller.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.game_control.easy_tank_equip_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.easy_tank_equip_controller.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.game_control.easy_tank_equip_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.easy_tank_equip_controller.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.game_control.easy_tank_equip_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.easy_tank_equip_controller.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.game_control.easy_tank_equip_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.easy_tank_equip_controller.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.game_control.easy_tank_equip_controller.ILobbyContext - **DECLARES_PROPERTY** -> gui.game_control.easy_tank_equip_controller.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.game_control.easy_tank_equip_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.easy_tank_equip_controller.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.game_control.easy_tank_equip_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.easy_tank_equip_controller.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.game_control.easy_tank_equip_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.easy_tank_equip_controller.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.game_control.easy_tank_equip_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.easy_tank_equip_controller.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.game_control.easy_tank_equip_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.easy_tank_equip_controller.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.game_control.easy_tank_equip_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.easy_tank_equip_controller.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.game_control.easy_tank_equip_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.easy_tank_equip_controller.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.game_control.easy_tank_equip_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.easy_tank_equip_controller.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.game_control.easy_tank_equip_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.easy_tank_equip_controller.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.game_control.easy_tank_equip_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.easy_tank_equip_controller.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.game_control.easy_tank_equip_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.easy_tank_equip_controller.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.game_control.easy_tank_equip_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.easy_tank_equip_controller.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.game_control.easy_tank_equip_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.easy_tank_equip_controller.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.game_control.easy_tank_equip_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.easy_tank_equip_controller.ILobbyContext.update (Runtime class dictionary)
- gui.game_control.easy_tank_equip_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.easy_tank_equip_controller.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.game_control.easy_tank_equip_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.easy_tank_equip_controller.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.game_control.easy_tank_equip_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.easy_tank_equip_controller.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.game_control.easy_tank_equip_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.easy_tank_equip_controller.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.game_control.easy_tank_equip_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.easy_tank_equip_controller.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.game_control.easy_tank_equip_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.easy_tank_equip_controller.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.game_control.easy_tank_equip_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.easy_tank_equip_controller.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.game_control.easy_tank_equip_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.easy_tank_equip_controller.ILobbyContext.clear (Runtime class dictionary)
- gui.game_control.easy_tank_equip_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.easy_tank_equip_controller.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.game_control.easy_tank_equip_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.easy_tank_equip_controller.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.game_control.easy_tank_equip_controller.ILobbyContext - **DECLARES_PROPERTY** -> gui.game_control.easy_tank_equip_controller.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.game_control.easy_tank_equip_controller.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.easy_tank_equip_controller.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)