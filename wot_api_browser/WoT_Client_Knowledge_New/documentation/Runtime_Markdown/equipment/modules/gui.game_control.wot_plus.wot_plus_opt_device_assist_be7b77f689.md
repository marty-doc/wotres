# gui.game_control.wot_plus.wot_plus_opt_device_assist

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.game_control.wot_plus.wot_plus_opt_device_assist
- **Objects:** 256
- **Updated:** 2026-12-02 11:05:37

## Objects

### gui.game_control.wot_plus.wot_plus_opt_device_assist

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/game_control/wot_plus/wot_plus_opt_device_assist.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 45, 
  "attribute_names": [
    "EVENT_BUS_SCOPE", 
    "EquipmentForSubscribersCache", 
    "GENERIC_OPTIONAL_DEVICE_MAP_TO_EQUIPMENT_NAME", 
    "GUI_ITEM_TYPE", 
    "GenericOptionalDevice", 
    "IItemsCache", 
    "ILobbyContext", 
    "IPlatoonController", 
    "IWotPlusController", 
    "OPTIONAL_DEVICES_USAGE_CONFIG", 
    "OptDeviceAssistType", 
    "OptionalDevicesAssistantCtrl", 
    "OptionalDevicesUsageConst", 
    "PREBATTLE_TYPE", 
    "REQ_CRITERIA", 
    "SharedEvent", 
    "SupportedWTRRange", 
    "SupportedWotldaLoadoutType", 
    "VehicleLevelClassRoleGroup", 
    "VehicleLoadout", 
    "_IOptDeviceAssistDataProvider", 
    "_OptDevicesAssistLocalDataProvider", 
    "_RemoteDataProvider", 
    "_USAGE_CONFIG_FILE", 
    "_USAGE_CONFIG_FILE_LEGENDARY", 
    "_logger", 
    "_sortComparator", 
    "_sortDevices", 
    "absolute_import", 
    "convertServerDiffToRichTypes", 
    "dependency", 
    "g_eventBus", 
    "logging", 
    "partial", 
    "prbEntityProperty", 
    "readOptionalDevicesUsageConfig", 
    "readOptionalDevicesUsageFallbackConfig", 
    "typing", 
    "vehicleOptDeviceLoadoutsSchema"
  ]
}

**Additional Topics:** User Interface

### gui.game_control.wot_plus.wot_plus_opt_device_assist.EVENT_BUS_SCOPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "BATTLE", 
    "DEFAULT", 
    "GLOBAL", 
    "LOBBY", 
    "STATS", 
    "STRONGHOLD"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.wot_plus.wot_plus_opt_device_assist.EquipmentForSubscribersCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_CACHE_TYPE", 
    "getLoadout"
  ], 
  "bases": [
    "gui.game_control.wotlda.cache.WotldaCache"
  ]
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.EquipmentForSubscribersCache.getLoadout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.EquipmentForSubscribersCache"
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.GUI_ITEM_TYPE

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

**Additional Topics:** User Interface

### gui.game_control.wot_plus.wot_plus_opt_device_assist.GenericOptionalDevice

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 32, 
  "attribute_names": [
    "ADDIT_INVISIBILITY_DEVICE", 
    "AIMING_STABILIZER", 
    "ANTIFRAGMENTATION_LINING", 
    "CAMOUFLAGE_NET", 
    "COATED_OPTICS", 
    "COMMANDERS_VIEW", 
    "ENHANCED_AIM_DRIVES", 
    "GROUSERS", 
    "HEALTH_RESERVE", 
    "IMPROVED_CONFIGURATION", 
    "IMPROVED_SIGHTS", 
    "MODERNIZED_AIM_DRIVES_AIMING_STABILIZER", 
    "MODERNIZED_EXTRA_HEALTH_RESERVE_ANTIFRAGMENTATION_LINING", 
    "MODERNIZED_IMPROVED_SIGHTS_ENHANCED_AIM_DRIVES", 
    "MODERNIZED_TURBOCHARGER_ROTATION_MECHANISM", 
    "RADIO_COMMUNICATION", 
    "RAMMER", 
    "ROTATION_MECHANISM", 
    "STEREOSCOPE", 
    "TURBOCHARGER", 
    "VENTILATION", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.GenericOptionalDevice._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.GenericOptionalDevice"
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IItemsCache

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

**Additional Topics:** User Interface

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IItemsCache"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IItemsCache"
}

**Additional Topics:** User Interface

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IItemsCache"
}

**Additional Topics:** User Interface

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IItemsCache"
}

**Additional Topics:** User Interface

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IItemsCache"
}

**Additional Topics:** User Interface

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IItemsCache"
}

**Additional Topics:** User Interface

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IItemsCache"
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext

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

### gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Localization and Text

### gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext"
}

**Additional Topics:** Battle Logic, User Interface, Localization and Text

### gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, User Interface, Localization and Text

### gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, User Interface, Localization and Text

### gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Resources and Configuration

### gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text

### gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, User Interface, Localization and Text, Resources and Configuration

### gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext"
}

**Additional Topics:** Battle Logic, User Interface, Localization and Text

### gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext"
}

**Additional Topics:** User Interface, Localization and Text

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController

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

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.buildExtendedSquadInfoVo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.canSelectSquadSize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.canStartSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.cancelSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.createPlatoon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.destroyUI

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController"
}

**Additional Topics:** Damage and Destruction, Entities and Components, User Interface

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.evaluateVisibility

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController"
}

**Additional Topics:** Detection and Visibility, Entities and Components, User Interface

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.getAllowedTankLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prebattleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.getChannelController

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.getCurrentSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.getExpandedSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.getFunctionalState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.getMaxSlotCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.getPermissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives, Security and Validation

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.getPlatoonSlotsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.getPlayerInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.getPopoverParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.getPrbEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, User Interface

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.getPrbEntityType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController"
}

**Additional Topics:** Entities and Components, BigWorld Engine, User Interface

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.getQueueType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.getSquadManStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, player, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.getUserSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.hasFreeSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.hasSearchSupport

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.hasSelectorPopover

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.hasVehiclesForSearch

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.hasWelcomeWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController"
}

**Additional Topics:** User Interface, Entities and Components

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.isAnyPlatoonUIShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.isInCoolDown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, requestType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.isInPlatoon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.isInQueue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface, Matchmaker and Matchmaking

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.isInSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.isPlayerRoleAutoSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.isSearchingForPlayersEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.isTankLevelPreferenceEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.isUnitWithPremium

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface, Store and Purchases

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.isVOIPEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.leavePlatoon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slots)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.processPlatoonActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mapID, entity, currentVehicle, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.registerPlatoonTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, platoonTank)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.requestPlayerQueueInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, User Interface, Matchmaker and Matchmaking

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.resetUnitTierFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.saveUserSearchFlags

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.setPlatoonPopoverPosition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, xPopoverOffset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.setPopoverParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.startSearch

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.togglePlayerReadyAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 47, 
  "attribute_names": [
    "activateProBoostOnVehicle", 
    "activateWotPlusDev", 
    "canBeProBoosted", 
    "getActiveSubscriptionPlatform", 
    "getBillingPeriod", 
    "getCrewAssistOrderSets", 
    "getExclusiveVehicles", 
    "getExpiryTime", 
    "getFormattedDailyAttendanceBonuses", 
    "getGoldReserve", 
    "getMostPopularOptDevicesLoadout", 
    "getNextBillingTime", 
    "getOptDeviceAssistPresets", 
    "getProBoostActivationTime", 
    "getProBoostedVehicleInvID", 
    "getSRCAssetManager", 
    "getServiceRecordBackgroundID", 
    "getServiceRecordRibbonID", 
    "getSettingsStorage", 
    "getStartTime", 
    "getState", 
    "getTier", 
    "getVehicleIDWithIdleXP", 
    "hasCrewAssistOrderSets", 
    "hasOptDeviceAssistLoadout", 
    "hasSteamSubscription", 
    "hasSubscription", 
    "hasVehicleCrewIdleXP", 
    "isCrewAssistEnabled", 
    "isDailyAttendanceQuest", 
    "isFreeToDemount", 
    "isSubscriptionBoughtViaPlatform", 
    "isWotPlusVisible", 
    "onAttendanceUpdated", 
    "onDailyAttendanceUpdate", 
    "onDataChanged", 
    "onEnabledStatusChanged", 
    "onPendingRentChanged", 
    "onProBoostCooldownIsFinished", 
    "processSwitchNotifications", 
    "selectIdleCrewXPVehicle", 
    "simulateNewGameDay", 
    "simulateWGMoneyBalanceUpdate", 
    "toggleWotPlusDev", 
    "validateCrewAssistOrderSets"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.activateProBoostOnVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.activateWotPlusDev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, expirySecondsInFuture)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.canBeProBoosted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.getActiveSubscriptionPlatform

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.getBillingPeriod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.getCrewAssistOrderSets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehIntCD, tankmanRole)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.getExclusiveVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.getExpiryTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.getFormattedDailyAttendanceBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.getGoldReserve

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.getMostPopularOptDevicesLoadout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.getNextBillingTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.getOptDeviceAssistPresets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.getProBoostActivationTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.getProBoostedVehicleInvID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Vehicles

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.getSRCAssetManager

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.getServiceRecordBackgroundID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.getServiceRecordRibbonID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.getSettingsStorage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.getStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.getTier

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.getVehicleIDWithIdleXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController"
}

**Additional Topics:** Vehicles, Entities and Components, User Interface

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.hasCrewAssistOrderSets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehIntCD, tankmanRole)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.hasOptDeviceAssistLoadout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.hasSteamSubscription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.hasSubscription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.hasVehicleCrewIdleXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleInvID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface, Vehicles

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.isCrewAssistEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.isDailyAttendanceQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Missions and Objectives

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.isFreeToDemount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, device)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.isSubscriptionBoughtViaPlatform

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.isWotPlusVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.onDailyAttendanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.processSwitchNotifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface, Platform and System Integration, Social Features and Communication

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.selectIdleCrewXPVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface, Vehicles

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.simulateNewGameDay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.simulateWGMoneyBalanceUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.toggleWotPlusDev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController"
}

**Additional Topics:** Entities and Components, User Interface

### gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.validateCrewAssistOrderSets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, orderSets)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController"
}

**Additional Topics:** Crew and Skills, Entities and Components, User Interface, Security and Validation

### gui.game_control.wot_plus.wot_plus_opt_device_assist.OPTIONAL_DEVICES_USAGE_CONFIG

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

optional_devices_usage_config

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Resources and Configuration

### gui.game_control.wot_plus.wot_plus_opt_device_assist.OptDeviceAssistType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "COMBINED", 
    "LINKED", 
    "NODATA", 
    "NORMAL", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** User Interface

### gui.game_control.wot_plus.wot_plus_opt_device_assist.OptDeviceAssistType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.OptDeviceAssistType"
}

**Additional Topics:** User Interface

### gui.game_control.wot_plus.wot_plus_opt_device_assist.OptionalDevicesAssistantCtrl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "OPT_DEVICE_ASSIST_DATA_CHANGED", 
    "_OptionalDevicesAssistantCtrl__isDataRetrievingAllowed", 
    "_OptionalDevicesAssistantCtrl__onOptDevAssistLocalDataChanged", 
    "_PREBATTLE_TYPES_TO_LOADOUT_TYPE", 
    "_SUPPORTED_PREBATTLE_TYPES", 
    "_platoonCtrl", 
    "_sortOptDevicesPresets", 
    "_wotPlusCtrl", 
    "addSupportedBattleType", 
    "deleteClientCacheFile", 
    "destroy", 
    "fillRemotePresets", 
    "getMostPopularLoadout", 
    "getPopularOptDevicesPresets", 
    "heatCache", 
    "prbEntity", 
    "remoteClientCacheUpdatedAt", 
    "start", 
    "stop", 
    "vehicleHasLoadout"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.OptionalDevicesAssistantCtrl._OptionalDevicesAssistantCtrl__isDataRetrievingAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.OptionalDevicesAssistantCtrl"
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.OptionalDevicesAssistantCtrl._OptionalDevicesAssistantCtrl__onOptDevAssistLocalDataChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.OptionalDevicesAssistantCtrl"
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.OptionalDevicesAssistantCtrl._sortOptDevicesPresets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, common, legendary)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.OptionalDevicesAssistantCtrl"
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.OptionalDevicesAssistantCtrl.addSupportedBattleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, battleType, loadoutType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.OptionalDevicesAssistantCtrl"
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.OptionalDevicesAssistantCtrl.deleteClientCacheFile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.OptionalDevicesAssistantCtrl"
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.OptionalDevicesAssistantCtrl.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.OptionalDevicesAssistantCtrl"
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.OptionalDevicesAssistantCtrl.fillRemotePresets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, presets)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.OptionalDevicesAssistantCtrl"
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.OptionalDevicesAssistantCtrl.getMostPopularLoadout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.OptionalDevicesAssistantCtrl"
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.OptionalDevicesAssistantCtrl.getPopularOptDevicesPresets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.OptionalDevicesAssistantCtrl"
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.OptionalDevicesAssistantCtrl.heatCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.OptionalDevicesAssistantCtrl"
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.OptionalDevicesAssistantCtrl.prbEntity

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.OptionalDevicesAssistantCtrl"
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.OptionalDevicesAssistantCtrl.remoteClientCacheUpdatedAt

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.OptionalDevicesAssistantCtrl"
}

**Additional Topics:** Client-Server Communication

### gui.game_control.wot_plus.wot_plus_opt_device_assist.OptionalDevicesAssistantCtrl.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.OptionalDevicesAssistantCtrl"
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.OptionalDevicesAssistantCtrl.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.OptionalDevicesAssistantCtrl"
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.OptionalDevicesAssistantCtrl.vehicleHasLoadout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.OptionalDevicesAssistantCtrl"
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.OptionalDevicesUsageConst

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "COPY", 
    "REMOVE", 
    "UPDATE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.PREBATTLE_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 44, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BATTLE_ROYALE_TOURNAMENT", 
    "CLAN", 
    "CLUBS", 
    "COMP7", 
    "COMP7_LIGHT", 
    "COMPANY", 
    "CREATE_EX_FROM_SERVER", 
    "CREATE_EX_FROM_WEB", 
    "CREATE_FROM_CLIENT", 
    "CREATE_FROM_WEB", 
    "EPIC", 
    "EPIC_PREBATTLES", 
    "EPIC_TRAINING", 
    "EVENT", 
    "EXTERNAL_PREBATTLES", 
    "E_SPORT_COMMON", 
    "FALLOUT", 
    "FUN_RANDOM", 
    "GRINCH", 
    "JOIN_EX", 
    "LAST_STAND", 
    "LEGACY_PREBATTLES", 
    "MAPBOX", 
    "MAPS_TRAINING", 
    "NONE", 
    "RANGE", 
    "REMOVED", 
    "RTS", 
    "RTS_PREBATTLES", 
    "RTS_TRAINING", 
    "SQUAD", 
    "SQUAD_PREBATTLES", 
    "STORY_MODE", 
    "STRONGHOLD", 
    "TOURNAMENT", 
    "TRAINING", 
    "TRAININGS", 
    "TRAINING_COMP7", 
    "TRANSFER_PREBATTLES", 
    "UNIT", 
    "UNIT_MGR_PREBATTLES"
  ], 
  "bases": []
}

**Additional Topics:** Battle Logic, User Interface

### gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA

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

**Additional Topics:** User Interface

### gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA.ALL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA.ARTEFACT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA.BADGE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA.BATTLE_BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA"
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA.BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA"
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA.COLLECTIBLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA.CREW_ITEM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, User Interface

### gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA.CREW_SKINS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, User Interface

### gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA.CUSTOM

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (predicate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA.CUSTOMIZATION

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA"
}

**Additional Topics:** Vehicle Customization, User Interface, Hangar and Garage

### gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA.DEMOUNT_KIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA.DISCLOSABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA.DISCOUNT_BUY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA.DISCOUNT_SELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA.EMPTY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA.EQUIPMENT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA"
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA.HIDDEN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA.INNATION_IDS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (innationIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA.INVENTORY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA.INVENTORY_OR_UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA.IN_CD_LIST

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA.IN_OWNERSHIP

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA.ITEM_TYPES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA.ITEM_TYPES_NAMES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA.MENTORING_LICENSE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA.NATIONS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA.NONE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA.OPTIONAL_DEVICE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA.RECERTIFICATION_FORM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA.RECRUIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA.REMOVABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA.SECRET

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA.SHELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA"
}

**Additional Topics:** Ballistics and Shells, User Interface

### gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA.TANKMAN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA.TYPE_CRITERIA

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsTypeID, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA.UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA"
}

**Additional Topics:** User Interface

### gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA.VEHICLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.wot_plus.wot_plus_opt_device_assist.SharedEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.game_control.wot_plus.wot_plus_opt_device_assist.SupportedWTRRange

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "GOLD", 
    "LEGEND", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "allRanges"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** User Interface

### gui.game_control.wot_plus.wot_plus_opt_device_assist.SupportedWTRRange._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.SupportedWTRRange"
}

**Additional Topics:** User Interface

### gui.game_control.wot_plus.wot_plus_opt_device_assist.SupportedWTRRange.allRanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.SupportedWTRRange"
}

**Additional Topics:** User Interface

### gui.game_control.wot_plus.wot_plus_opt_device_assist.SupportedWotldaLoadoutType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "CREW", 
    "EASY_TANK_EQUIP", 
    "ONSLAUGHT", 
    "RANDOM", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** User Interface

### gui.game_control.wot_plus.wot_plus_opt_device_assist.SupportedWotldaLoadoutType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.SupportedWotldaLoadoutType"
}

**Additional Topics:** User Interface

### gui.game_control.wot_plus.wot_plus_opt_device_assist.VehicleLevelClassRoleGroup

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

VehicleLevelClassRoleGroup(level, vehClass, role)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "level", 
    "role", 
    "vehClass"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.wot_plus.wot_plus_opt_device_assist.VehicleLevelClassRoleGroup._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.VehicleLevelClassRoleGroup"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.wot_plus.wot_plus_opt_device_assist.VehicleLevelClassRoleGroup._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new VehicleLevelClassRoleGroup object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.VehicleLevelClassRoleGroup"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.wot_plus.wot_plus_opt_device_assist.VehicleLevelClassRoleGroup._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new VehicleLevelClassRoleGroup object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.VehicleLevelClassRoleGroup"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.wot_plus.wot_plus_opt_device_assist.VehicleLevelClassRoleGroup.level

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.VehicleLevelClassRoleGroup"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.wot_plus.wot_plus_opt_device_assist.VehicleLevelClassRoleGroup.role

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.VehicleLevelClassRoleGroup"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.wot_plus.wot_plus_opt_device_assist.VehicleLevelClassRoleGroup.vehClass

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.VehicleLevelClassRoleGroup"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.wot_plus.wot_plus_opt_device_assist.VehicleLoadout

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

VehicleLoadout(devices, percentage)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "devices", 
    "percentage"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.wot_plus.wot_plus_opt_device_assist.VehicleLoadout._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.VehicleLoadout"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.wot_plus.wot_plus_opt_device_assist.VehicleLoadout._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new VehicleLoadout object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.VehicleLoadout"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.wot_plus.wot_plus_opt_device_assist.VehicleLoadout._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new VehicleLoadout object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.VehicleLoadout"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.wot_plus.wot_plus_opt_device_assist.VehicleLoadout.devices

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.VehicleLoadout"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.wot_plus.wot_plus_opt_device_assist.VehicleLoadout.percentage

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist.VehicleLoadout"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.wot_plus.wot_plus_opt_device_assist._IOptDeviceAssistDataProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getPresets", 
    "hasLoadout"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.game_control.wot_plus.wot_plus_opt_device_assist._IOptDeviceAssistDataProvider.getPresets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist._IOptDeviceAssistDataProvider"
}

**Additional Topics:** User Interface

### gui.game_control.wot_plus.wot_plus_opt_device_assist._IOptDeviceAssistDataProvider.hasLoadout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist._IOptDeviceAssistDataProvider"
}

**Additional Topics:** User Interface

### gui.game_control.wot_plus.wot_plus_opt_device_assist._OptDevicesAssistLocalDataProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_checkOptionalDevicesCompatibilityWithVehicle", 
    "_getOptionalDevicesFromCache", 
    "_getOptionalDevicesFromCacheLegendary", 
    "_itemsCache", 
    "_lobbyContext", 
    "_onServerSettingsChange", 
    "_searchVehicleLoadoutsInCache", 
    "_searchVehicleLoadoutsInCacheLegendary", 
    "_syncServerSettings", 
    "_wotPlusController", 
    "destroy", 
    "getMostPopularLoadout", 
    "getPresets", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.game_control.wot_plus.wot_plus_opt_device_assist._IOptDeviceAssistDataProvider"
  ]
}

**Additional Topics:** User Interface

### gui.game_control.wot_plus.wot_plus_opt_device_assist._OptDevicesAssistLocalDataProvider._checkOptionalDevicesCompatibilityWithVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleLoadouts, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist._OptDevicesAssistLocalDataProvider"
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist._OptDevicesAssistLocalDataProvider._getOptionalDevicesFromCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehCompDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist._OptDevicesAssistLocalDataProvider"
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist._OptDevicesAssistLocalDataProvider._getOptionalDevicesFromCacheLegendary

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehCompDescr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist._OptDevicesAssistLocalDataProvider"
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist._OptDevicesAssistLocalDataProvider._onServerSettingsChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist._OptDevicesAssistLocalDataProvider"
}

**Additional Topics:** Client-Server Communication, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.wot_plus.wot_plus_opt_device_assist._OptDevicesAssistLocalDataProvider._searchVehicleLoadoutsInCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist._OptDevicesAssistLocalDataProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.wot_plus.wot_plus_opt_device_assist._OptDevicesAssistLocalDataProvider._searchVehicleLoadoutsInCacheLegendary

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist._OptDevicesAssistLocalDataProvider"
}

**Additional Topics:** User Interface, Vehicles

### gui.game_control.wot_plus.wot_plus_opt_device_assist._OptDevicesAssistLocalDataProvider._syncServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverDiff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist._OptDevicesAssistLocalDataProvider"
}

**Additional Topics:** Client-Server Communication, User Interface, Resources and Configuration, XML and Game Configuration

### gui.game_control.wot_plus.wot_plus_opt_device_assist._OptDevicesAssistLocalDataProvider.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist._OptDevicesAssistLocalDataProvider"
}

**Additional Topics:** Damage and Destruction, User Interface

### gui.game_control.wot_plus.wot_plus_opt_device_assist._OptDevicesAssistLocalDataProvider.getMostPopularLoadout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist._OptDevicesAssistLocalDataProvider"
}

**Additional Topics:** User Interface

### gui.game_control.wot_plus.wot_plus_opt_device_assist._OptDevicesAssistLocalDataProvider.getPresets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist._OptDevicesAssistLocalDataProvider"
}

**Additional Topics:** User Interface

### gui.game_control.wot_plus.wot_plus_opt_device_assist._OptDevicesAssistLocalDataProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist._OptDevicesAssistLocalDataProvider"
}

**Additional Topics:** User Interface

### gui.game_control.wot_plus.wot_plus_opt_device_assist._OptDevicesAssistLocalDataProvider.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist._OptDevicesAssistLocalDataProvider"
}

**Additional Topics:** User Interface

### gui.game_control.wot_plus.wot_plus_opt_device_assist._RemoteDataProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_generateEmptyPreset", 
    "_getRawPreset", 
    "_onCacheRead", 
    "clientCacheUpdatedAt", 
    "deleteCacheFile", 
    "destroy", 
    "fillPresets", 
    "getPresetByLoadoutType", 
    "initiated", 
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.game_control.wot_plus.wot_plus_opt_device_assist._IOptDeviceAssistDataProvider"
  ]
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.game_control.wot_plus.wot_plus_opt_device_assist._RemoteDataProvider._generateEmptyPreset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist._RemoteDataProvider"
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.game_control.wot_plus.wot_plus_opt_device_assist._RemoteDataProvider._getRawPreset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, loadoutType, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist._RemoteDataProvider"
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.game_control.wot_plus.wot_plus_opt_device_assist._RemoteDataProvider._onCacheRead

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist._RemoteDataProvider"
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.game_control.wot_plus.wot_plus_opt_device_assist._RemoteDataProvider.clientCacheUpdatedAt

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist._RemoteDataProvider"
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.game_control.wot_plus.wot_plus_opt_device_assist._RemoteDataProvider.deleteCacheFile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist._RemoteDataProvider"
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.game_control.wot_plus.wot_plus_opt_device_assist._RemoteDataProvider.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist._RemoteDataProvider"
}

**Additional Topics:** Client-Server Communication, Damage and Destruction, User Interface

### gui.game_control.wot_plus.wot_plus_opt_device_assist._RemoteDataProvider.fillPresets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, loadouts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist._RemoteDataProvider"
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.game_control.wot_plus.wot_plus_opt_device_assist._RemoteDataProvider.getPresetByLoadoutType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, loadoutType, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist._RemoteDataProvider"
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.game_control.wot_plus.wot_plus_opt_device_assist._RemoteDataProvider.initiated

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist._RemoteDataProvider"
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.game_control.wot_plus.wot_plus_opt_device_assist._RemoteDataProvider.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist._RemoteDataProvider"
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.game_control.wot_plus.wot_plus_opt_device_assist._RemoteDataProvider.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.game_control.wot_plus.wot_plus_opt_device_assist._RemoteDataProvider"
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.game_control.wot_plus.wot_plus_opt_device_assist._USAGE_CONFIG_FILE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

scripts/item_defs/optional_devices_assistance/optional_devices_usage.csv

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Resources and Configuration

### gui.game_control.wot_plus.wot_plus_opt_device_assist._USAGE_CONFIG_FILE_LEGENDARY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

scripts/item_defs/optional_devices_assistance/optional_devices_usage_legendary.csv

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Resources and Configuration

### gui.game_control.wot_plus.wot_plus_opt_device_assist._logger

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

### gui.game_control.wot_plus.wot_plus_opt_device_assist._sortComparator

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.game_control.wot_plus.wot_plus_opt_device_assist._sortDevices

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle, loadout)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.game_control.wot_plus.wot_plus_opt_device_assist.convertServerDiffToRichTypes

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (configDict)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, User Interface

### gui.game_control.wot_plus.wot_plus_opt_device_assist.partial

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

**Additional Topics:** User Interface

### gui.game_control.wot_plus.wot_plus_opt_device_assist.prbEntityProperty

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.property"
  ]
}

**Additional Topics:** BigWorld Engine, Entities and Components, User Interface

### gui.game_control.wot_plus.wot_plus_opt_device_assist.readOptionalDevicesUsageConfig

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (fileName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.readOptionalDevicesUsageFallbackConfig

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.game_control.wot_plus.wot_plus_opt_device_assist.vehicleOptDeviceLoadoutsSchema

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 0, 
  "attribute_names": [], 
  "class": "gui.game_control.wotlda.loadout_model.VehicleOptDeviceLoadoutsSchema"
}

**Additional Topics:** User Interface, Vehicles

## Relationships

- gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext - **DECLARES_PROPERTY** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext.update (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext.clear (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext - **DECLARES_PROPERTY** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.EquipmentForSubscribersCache - **INHERITS** -> gui.game_control.wotlda.cache.WotldaCache (Runtime class __bases__)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.EquipmentForSubscribersCache - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.EquipmentForSubscribersCache.getLoadout (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.prbEntityProperty - **INHERITS** -> __builtin__.property (Runtime class __bases__)
- gui.game_control.wot_plus.wot_plus_opt_device_assist - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.VehicleLevelClassRoleGroup - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.VehicleLevelClassRoleGroup - **DECLARES_PROPERTY** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.VehicleLevelClassRoleGroup.vehClass (Runtime property descriptor)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.VehicleLevelClassRoleGroup - **DECLARES_PROPERTY** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.VehicleLevelClassRoleGroup.level (Runtime property descriptor)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.VehicleLevelClassRoleGroup - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.VehicleLevelClassRoleGroup._make (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.VehicleLevelClassRoleGroup - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.VehicleLevelClassRoleGroup._replace (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.VehicleLevelClassRoleGroup - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.VehicleLevelClassRoleGroup._asdict (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.VehicleLevelClassRoleGroup - **DECLARES_PROPERTY** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.VehicleLevelClassRoleGroup.role (Runtime property descriptor)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IItemsCache - **DECLARES_PROPERTY** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.IItemsCache.waitForSync (Runtime property descriptor)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IItemsCache - **DECLARES_PROPERTY** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.IItemsCache.items (Runtime property descriptor)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IItemsCache - **DECLARES_PROPERTY** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IItemsCache - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.IItemsCache.update (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IItemsCache - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.IItemsCache.fini (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IItemsCache - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.IItemsCache.init (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IItemsCache - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist - **EXPOSES_RUNTIME_INSTANCE** -> gui.game_control.wotlda.loadout_model.VehicleOptDeviceLoadoutsSchema (Instance found in module global namespace)
- gui.game_control.wot_plus.wot_plus_opt_device_assist._OptDevicesAssistLocalDataProvider - **INHERITS** -> gui.game_control.wot_plus.wot_plus_opt_device_assist._IOptDeviceAssistDataProvider (Runtime class __bases__)
- gui.game_control.wot_plus.wot_plus_opt_device_assist._OptDevicesAssistLocalDataProvider - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist._OptDevicesAssistLocalDataProvider.stop (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist._OptDevicesAssistLocalDataProvider - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist._OptDevicesAssistLocalDataProvider._getOptionalDevicesFromCacheLegendary (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist._OptDevicesAssistLocalDataProvider - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist._OptDevicesAssistLocalDataProvider._checkOptionalDevicesCompatibilityWithVehicle (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist._OptDevicesAssistLocalDataProvider - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist._OptDevicesAssistLocalDataProvider.destroy (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist._OptDevicesAssistLocalDataProvider - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist._OptDevicesAssistLocalDataProvider.getPresets (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist._OptDevicesAssistLocalDataProvider - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist._OptDevicesAssistLocalDataProvider.getMostPopularLoadout (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist._OptDevicesAssistLocalDataProvider - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist._OptDevicesAssistLocalDataProvider._searchVehicleLoadoutsInCache (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist._OptDevicesAssistLocalDataProvider - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist._OptDevicesAssistLocalDataProvider._getOptionalDevicesFromCache (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist._OptDevicesAssistLocalDataProvider - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist._OptDevicesAssistLocalDataProvider._searchVehicleLoadoutsInCacheLegendary (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist._OptDevicesAssistLocalDataProvider - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist._OptDevicesAssistLocalDataProvider.start (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist._OptDevicesAssistLocalDataProvider - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist._OptDevicesAssistLocalDataProvider._onServerSettingsChange (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist._OptDevicesAssistLocalDataProvider - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist._OptDevicesAssistLocalDataProvider._syncServerSettings (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.OptDeviceAssistType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.OptDeviceAssistType - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.OptDeviceAssistType._member_type_ (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.OptionalDevicesAssistantCtrl - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.OptionalDevicesAssistantCtrl - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.OptionalDevicesAssistantCtrl.stop (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.OptionalDevicesAssistantCtrl - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.OptionalDevicesAssistantCtrl.addSupportedBattleType (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.OptionalDevicesAssistantCtrl - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.OptionalDevicesAssistantCtrl.fillRemotePresets (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.OptionalDevicesAssistantCtrl - **DECLARES_PROPERTY** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.OptionalDevicesAssistantCtrl.prbEntity (Runtime property descriptor)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.OptionalDevicesAssistantCtrl - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.OptionalDevicesAssistantCtrl._OptionalDevicesAssistantCtrl__onOptDevAssistLocalDataChanged (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.OptionalDevicesAssistantCtrl - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.OptionalDevicesAssistantCtrl._sortOptDevicesPresets (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.OptionalDevicesAssistantCtrl - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.OptionalDevicesAssistantCtrl.heatCache (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.OptionalDevicesAssistantCtrl - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.OptionalDevicesAssistantCtrl.getMostPopularLoadout (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.OptionalDevicesAssistantCtrl - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.OptionalDevicesAssistantCtrl.getPopularOptDevicesPresets (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.OptionalDevicesAssistantCtrl - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.OptionalDevicesAssistantCtrl._OptionalDevicesAssistantCtrl__isDataRetrievingAllowed (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.OptionalDevicesAssistantCtrl - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.OptionalDevicesAssistantCtrl.start (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.OptionalDevicesAssistantCtrl - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.OptionalDevicesAssistantCtrl.deleteClientCacheFile (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.OptionalDevicesAssistantCtrl - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.OptionalDevicesAssistantCtrl.destroy (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.OptionalDevicesAssistantCtrl - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.OptionalDevicesAssistantCtrl.vehicleHasLoadout (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.OptionalDevicesAssistantCtrl - **DECLARES_PROPERTY** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.OptionalDevicesAssistantCtrl.remoteClientCacheUpdatedAt (Runtime property descriptor)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.EVENT_BUS_SCOPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.OptionalDevicesUsageConst - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.VehicleLoadout - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.VehicleLoadout - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.VehicleLoadout._make (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.VehicleLoadout - **DECLARES_PROPERTY** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.VehicleLoadout.devices (Runtime property descriptor)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.VehicleLoadout - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.VehicleLoadout._replace (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.VehicleLoadout - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.VehicleLoadout._asdict (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.VehicleLoadout - **DECLARES_PROPERTY** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.VehicleLoadout.percentage (Runtime property descriptor)
- gui.game_control.wot_plus.wot_plus_opt_device_assist - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.SharedEvent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.SupportedWTRRange - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.SupportedWTRRange - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.SupportedWTRRange._member_type_ (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.SupportedWTRRange - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.SupportedWTRRange.allRanges (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.GenericOptionalDevice - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.GenericOptionalDevice - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.GenericOptionalDevice._member_type_ (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist._IOptDeviceAssistDataProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.wot_plus.wot_plus_opt_device_assist._IOptDeviceAssistDataProvider - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist._IOptDeviceAssistDataProvider.getPresets (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist._IOptDeviceAssistDataProvider - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist._IOptDeviceAssistDataProvider.hasLoadout (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist._RemoteDataProvider - **INHERITS** -> gui.game_control.wot_plus.wot_plus_opt_device_assist._IOptDeviceAssistDataProvider (Runtime class __bases__)
- gui.game_control.wot_plus.wot_plus_opt_device_assist._RemoteDataProvider - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist._RemoteDataProvider.getPresetByLoadoutType (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist._RemoteDataProvider - **DECLARES_PROPERTY** -> gui.game_control.wot_plus.wot_plus_opt_device_assist._RemoteDataProvider.initiated (Runtime property descriptor)
- gui.game_control.wot_plus.wot_plus_opt_device_assist._RemoteDataProvider - **DECLARES_PROPERTY** -> gui.game_control.wot_plus.wot_plus_opt_device_assist._RemoteDataProvider.clientCacheUpdatedAt (Runtime property descriptor)
- gui.game_control.wot_plus.wot_plus_opt_device_assist._RemoteDataProvider - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist._RemoteDataProvider.stop (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist._RemoteDataProvider - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist._RemoteDataProvider._onCacheRead (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist._RemoteDataProvider - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist._RemoteDataProvider.start (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist._RemoteDataProvider - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist._RemoteDataProvider.deleteCacheFile (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist._RemoteDataProvider - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist._RemoteDataProvider._getRawPreset (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist._RemoteDataProvider - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist._RemoteDataProvider.destroy (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist._RemoteDataProvider - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist._RemoteDataProvider.fillPresets (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist._RemoteDataProvider - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist._RemoteDataProvider._generateEmptyPreset (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.SupportedWotldaLoadoutType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.SupportedWotldaLoadoutType - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.SupportedWotldaLoadoutType._member_type_ (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA.CREW_ITEM (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA.EQUIPMENT (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA.MENTORING_LICENSE (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA.EMPTY (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA.ARTEFACT (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA.INVENTORY_OR_UNLOCKED (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA.NONE (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA.SHELL (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA.UNLOCKED (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA.BATTLE_BOOSTER (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA.SECRET (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA.DISCLOSABLE (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA.CUSTOMIZATION (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA.RECERTIFICATION_FORM (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA.DISCOUNT_SELL (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA.COLLECTIBLE (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA.RECRUIT (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA.IN_OWNERSHIP (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA.INVENTORY (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA.REMOVABLE (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA.VEHICLE (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA.DISCOUNT_BUY (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA.TANKMAN (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA.BADGE (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA.HIDDEN (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA.ALL (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA.OPTIONAL_DEVICE (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA.CREW_SKINS (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA.DEMOUNT_KIT (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.REQ_CRITERIA.BOOSTER (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.isTankLevelPreferenceEnabled (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.getPlatoonSlotsData (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.getCurrentSearchFlags (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.isInCoolDown (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.saveUserSearchFlags (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.isUnitWithPremium (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.getPrbEntity (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.requestPlayerQueueInfo (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.hasVehiclesForSearch (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.getAllowedTankLevels (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.isPlayerRoleAutoSearch (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.togglePlayerReadyAction (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.isAnyPlatoonUIShown (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.canSelectSquadSize (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.isInSearch (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.setPlatoonPopoverPosition (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.getSquadManStates (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.processPlatoonActions (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.canStartSearch (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.hasWelcomeWindow (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.cancelSearch (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.hasFreeSlot (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.getPlayerInfo (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.createPlatoon (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.getPrbEntityType (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.hasSearchSupport (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.isSearchingForPlayersEnabled (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.destroyUI (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.leavePlatoon (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.getUserSearchFlags (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.getMaxSlotCount (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.hasSelectorPopover (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.orderSlotsBasedOnDisplaySlotsIndices (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.isInQueue (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.startSearch (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.isVOIPEnabled (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.getExpandedSearchFlags (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.resetUnitTierFilter (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.registerPlatoonTank (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.getChannelController (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.getPopoverParams (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.setPopoverParams (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.evaluateVisibility (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.isInPlatoon (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.getPermissions (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.buildExtendedSquadInfoVo (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.getFunctionalState (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.IPlatoonController.getQueueType (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.isWotPlusVisible (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.simulateNewGameDay (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.getProBoostedVehicleInvID (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.getBillingPeriod (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.getCrewAssistOrderSets (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.validateCrewAssistOrderSets (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.activateProBoostOnVehicle (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.getSRCAssetManager (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.getStartTime (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.getFormattedDailyAttendanceBonuses (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.getMostPopularOptDevicesLoadout (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.getGoldReserve (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.hasOptDeviceAssistLoadout (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.hasCrewAssistOrderSets (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.canBeProBoosted (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.getNextBillingTime (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.isDailyAttendanceQuest (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.hasSteamSubscription (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.getSettingsStorage (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.getServiceRecordBackgroundID (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.simulateWGMoneyBalanceUpdate (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.activateWotPlusDev (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.getState (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.getServiceRecordRibbonID (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.selectIdleCrewXPVehicle (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.getExclusiveVehicles (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.hasSubscription (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.getProBoostActivationTime (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.getOptDeviceAssistPresets (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.getExpiryTime (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.isFreeToDemount (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.getTier (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.getVehicleIDWithIdleXP (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.hasVehicleCrewIdleXP (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.getActiveSubscriptionPlatform (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.processSwitchNotifications (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.isSubscriptionBoughtViaPlatform (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.toggleWotPlusDev (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.isCrewAssistEnabled (Runtime class dictionary)
- gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController - **DECLARES_METHOD** -> gui.game_control.wot_plus.wot_plus_opt_device_assist.IWotPlusController.onDailyAttendanceUpdate (Runtime class dictionary)