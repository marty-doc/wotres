# gui.Scaleform.daapi.view.common.filter_popover

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.common.filter_popover
- **Objects:** 350
- **Updated:** 2026-12-02 11:00:55

## Objects

### gui.Scaleform.daapi.view.common.filter_popover

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/common/filter_popover.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 61, 
  "attribute_names": [
    "AccountSettings", 
    "BattlePassCarouselFilterPopover", 
    "BattlePassFilterConsts", 
    "CustomizationButtons", 
    "CustomizationHangarVehicleFilterLogger", 
    "CustomizationViewKeys", 
    "FILTER_KEYS", 
    "FILTER_POPOVER_SECTION", 
    "FilterSetupContext", 
    "GUI_ITEM_TYPE", 
    "GUI_NATIONS", 
    "HangarTankCarouselFilterPopover", 
    "IBattlePassController", 
    "IHangarGuiController", 
    "IItemsCache", 
    "ISettingsCore", 
    "R", 
    "REQ_CRITERIA", 
    "RES_ICONS", 
    "SETTINGS_SECTIONS", 
    "StorageBlueprintsFilterPopover", 
    "TANK_CAROUSEL_FILTER", 
    "TankCarouselFilterPopover", 
    "TankCarouselFilterPopoverMeta", 
    "VEHICLE_CAROUSEL_COUNTERS_SEEN", 
    "VEHICLE_CLASS_NAME", 
    "VEHICLE_LEVELS", 
    "VEHICLE_ROLES_LABELS", 
    "VEHICLE_ROLES_LABELS_BY_CLASS", 
    "VEHICLE_TYPES_ORDER", 
    "VehiclesFilterPopover", 
    "_CAPS", 
    "_VEHICLE_LEVEL_FILTERS", 
    "_logger", 
    "_ms", 
    "absolute_import", 
    "backport", 
    "constants", 
    "dependency", 
    "getButtonsAssetPath", 
    "getCustomizationTypeAssetPath", 
    "getFilterPopoverSetupContexts", 
    "getLevelsAssetPath", 
    "getNationsFilterAssetPath", 
    "getVehicleTypeAssetPath", 
    "isVehicleFilterNew", 
    "itertools", 
    "level", 
    "logging", 
    "makeTooltip", 
    "settings_constants", 
    "text_styles", 
    "toRomanRangeString", 
    "typing", 
    "viewvalues"
  ]
}

### gui.Scaleform.daapi.view.common.filter_popover.AccountSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 66, 
  "attribute_names": [
    "_AccountSettings__cache", 
    "_AccountSettings__checkUserKeyBinding", 
    "_AccountSettings__getPlayerName", 
    "_AccountSettings__getSessionSettings", 
    "_AccountSettings__getUserSessionSettings", 
    "_AccountSettings__isCleanPC", 
    "_AccountSettings__isFirstRun", 
    "_AccountSettings__sessionSettings", 
    "_AccountSettings__setSessionSettings", 
    "_getValue", 
    "_readSection", 
    "_readUserSection", 
    "_setValue", 
    "checkAndResetFireKeyIfInUse", 
    "clearCache", 
    "clearKeyAndSetNewCommand", 
    "clearVehicleViewedModules", 
    "clearVersionedRules", 
    "completeVersionedRules", 
    "convert", 
    "getBattleHints", 
    "getBattleMattersSetting", 
    "getCompletedVersionedRules", 
    "getCounters", 
    "getFavorites", 
    "getFilter", 
    "getFilterDefault", 
    "getFilterDefaults", 
    "getManualData", 
    "getManualUnreadPages", 
    "getNewbieHints", 
    "getNotificationDefault", 
    "getNotifications", 
    "getSessionSettings", 
    "getSessionSettingsDefault", 
    "getSettings", 
    "getSettingsDefault", 
    "getUIFlag", 
    "getVehicleViewedModules", 
    "invalidateNewSettingsCounter", 
    "isCleanPC", 
    "isVersionedRuleCompleted", 
    "onSettingsChanging", 
    "overrideDefaultSettings", 
    "rebindKey", 
    "removeOldCommandAndReuseFireKey", 
    "setBattleHints", 
    "setBattleMattersSetting", 
    "setCounters", 
    "setFavorites", 
    "setFilter", 
    "setManualData", 
    "setManualUnreadPages", 
    "setNewbieHints", 
    "setNotifications", 
    "setSessionSettings", 
    "setSettings", 
    "setUIFlag", 
    "setVehicleViewedModules", 
    "settingsCore", 
    "updateNewSettingsCounter", 
    "version"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.common.filter_popover.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.common.filter_popover.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.common.filter_popover.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.common.filter_popover.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.common.filter_popover.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.common.filter_popover.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.common.filter_popover.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### gui.Scaleform.daapi.view.common.filter_popover.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### gui.Scaleform.daapi.view.common.filter_popover.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.AccountSettings"
}

### gui.Scaleform.daapi.view.common.filter_popover.BattlePassFilterConsts

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "FILTERS_KEYS", 
    "FILTER_KEY_COMMON", 
    "FILTER_KEY_SEASON"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.common.filter_popover.CustomizationButtons

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "EXTERIOR", 
    "TO_EXTERIOR", 
    "TO_GARAGE", 
    "TO_THE_VIDEO", 
    "VEHICLES_LIST", 
    "VEHICLE_FILTER", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.Scaleform.daapi.view.common.filter_popover.CustomizationButtons._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.CustomizationButtons"
}

### gui.Scaleform.daapi.view.common.filter_popover.CustomizationViewKeys

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "ATTACHMENTS_VIDEO", 
    "CUSTOMIZATION_BOTTOM_PANEL", 
    "CUSTOMIZATION_FILTER_POPOVER", 
    "CUSTOMIZATION_HANGAR_3D_SCENE", 
    "CUSTOMIZATION_RARITY_REWARD_VIEW", 
    "EXTERIOR", 
    "HANGAR", 
    "VEHICLES_LIST", 
    "VEHICLE_CAROUSEL", 
    "VEHICLE_FILTER", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.Scaleform.daapi.view.common.filter_popover.CustomizationViewKeys._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.CustomizationViewKeys"
}

### gui.Scaleform.daapi.view.common.filter_popover.FILTER_KEYS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "BONUS", 
    "CAN_INSTALL_ATTACHMENTS", 
    "CLAN_RENTED", 
    "CRYSTALS", 
    "ELITE", 
    "EVENT", 
    "FAVORITE", 
    "FREE_XP_RESERVE", 
    "IGR", 
    "OWN_3D_STYLE", 
    "PREMIUM", 
    "RANKED", 
    "RENTED", 
    "SEARCH_NAME_VEHICLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.common.filter_popover.FILTER_POPOVER_SECTION

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "CUSTOMIZATION", 
    "HIDDEN", 
    "LEVELS", 
    "NATIONS", 
    "PROGRESSIONS", 
    "ROLES", 
    "ROLES_WITH_EXTRA", 
    "SPECIALS", 
    "TEXT_SEARCH", 
    "VEHICLE_TYPES"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.common.filter_popover.FilterSetupContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 114, 
  "attribute_names": [
    "activateChapter", 
    "canChooseAnyReward", 
    "getAwardsInterval", 
    "getBattlePassCost", 
    "getChapterConfig", 
    "getChapterExpiration", 
    "getChapterIDs", 
    "getChapterIndex", 
    "getChapterLevelInterval", 
    "getChapterRemainingTime", 
    "getChapterStarterPack", 
    "getChapterState", 
    "getChapterStyleProgress", 
    "getChapterToTankmenScreen", 
    "getCompletedCyclesCount", 
    "getCurrentChapterID", 
    "getCurrentCollectionId", 
    "getCurrentLevel", 
    "getCurrentLevelWithPostProgress", 
    "getExtraChapterIDs", 
    "getFinalOfferTime", 
    "getFinalOfferTimeLeft", 
    "getFreeFinalRewardTypes", 
    "getFreePoints", 
    "getFullChapterPoints", 
    "getHolidayChapterID", 
    "getLevelByPoints", 
    "getLevelInChapter", 
    "getLevelPoints", 
    "getLevelProgression", 
    "getLevelsConfig", 
    "getMainChapterIDs", 
    "getMaxLevelInChapter", 
    "getNotChosenRewardCount", 
    "getNotChosenRewardsIter", 
    "getPackedAwardsInterval", 
    "getPaidFinalRewardTypes", 
    "getPerBattlePoints", 
    "getPerBattleRoyalePoints", 
    "getPointsDiffForVehicle", 
    "getPointsInChapter", 
    "getPostProgressionChapterID", 
    "getProgressionByPoints", 
    "getRegularChapterIDs", 
    "getRewardLogic", 
    "getRewardTypes", 
    "getSeasonFinishTime", 
    "getSeasonID", 
    "getSeasonNum", 
    "getSeasonStartTime", 
    "getSeasonTimeLeft", 
    "getSingleAward", 
    "getSpecialTankmen", 
    "getSpecialVehicleCapBonus", 
    "getSpecialVehicles", 
    "getState", 
    "getStylesConfig", 
    "getSupportedArenaBonusTypes", 
    "getTankmenEntitlements", 
    "getTankmenScreenID", 
    "getTankmenScreens", 
    "getVehicleCapBonus", 
    "getVehicleProgression", 
    "getVisibleGameModes", 
    "hasActiveChapter", 
    "hasAnyOfferGiftToken", 
    "hasExtra", 
    "hasMaxPointsOnVehicle", 
    "isActive", 
    "isAllMainChaptersBought", 
    "isBought", 
    "isChapterActive", 
    "isChapterCompleted", 
    "isChapterExists", 
    "isChooseRewardEnabled", 
    "isCompleted", 
    "isDisabled", 
    "isEnabled", 
    "isExtraChapter", 
    "isFinalLevel", 
    "isGameModeEnabled", 
    "isHoliday", 
    "isNeedToTakeReward", 
    "isOfferEnabled", 
    "isPaused", 
    "isPostProgressionActive", 
    "isProgressionOnVehiclePossible", 
    "isRareLevel", 
    "isRegularProgressionCompleted", 
    "isSeasonFinished", 
    "isSeasonStarted", 
    "isSpecialVehicle", 
    "isValidBattleType", 
    "isVisible", 
    "isVoicedTankman", 
    "onBattlePassIsBought", 
    "onBattlePassSettingsChange", 
    "onChapterChanged", 
    "onEntitlementCacheUpdated", 
    "onExtraChapterExpired", 
    "onFinalRewardStateChange", 
    "onLevelUp", 
    "onOffersUpdated", 
    "onPointsUpdated", 
    "onRewardSelectChange", 
    "onSeasonStateChanged", 
    "onSelectTokenUpdated", 
    "onVehiclesPointsUpdated", 
    "replaceOfferByReward", 
    "takeAllRewards", 
    "takeRewardForLevel", 
    "tankmenCacheUpdate"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.activateChapter

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.canChooseAnyReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getAwardsInterval

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getBattlePassCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getChapterConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getChapterExpiration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getChapterIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getChapterLevelInterval

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getChapterRemainingTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getChapterStarterPack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getChapterState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getChapterStyleProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getChapterToTankmenScreen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getCompletedCyclesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getCurrentChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getCurrentCollectionId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getCurrentLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getCurrentLevelWithPostProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getExtraChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getFinalOfferTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getFinalOfferTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getFreeFinalRewardTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getFreePoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getFullChapterPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getHolidayChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getLevelByPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getLevelInChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getLevelPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getLevelProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getLevelsConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getMainChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getMaxLevelInChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getNotChosenRewardCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getNotChosenRewardsIter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getPackedAwardsInterval

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getPaidFinalRewardTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getPerBattlePoints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getPerBattleRoyalePoints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getPointsDiffForVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getPointsInChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getPostProgressionChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getProgressionByPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, points, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getRegularChapterIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getRewardLogic

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getRewardTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getSeasonFinishTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getSeasonID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getSeasonNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getSeasonStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getSeasonTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getSingleAward

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getSpecialTankmen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getSpecialVehicleCapBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getSpecialVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getStylesConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getSupportedArenaBonusTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getTankmenEntitlements

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getTankmenScreenID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getTankmenScreens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getVehicleCapBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getVehicleProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getVisibleGameModes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

**Additional Topics:** Battle Modes and Scenarios

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.hasActiveChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.hasAnyOfferGiftToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.hasExtra

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.hasMaxPointsOnVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.isAllMainChaptersBought

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.isBought

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.isChapterActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.isChapterCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.isChapterExists

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.isChooseRewardEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, awardType, chapterId, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.isCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.isDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.isExtraChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.isFinalLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.isGameModeEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaBonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

**Additional Topics:** Battle Modes and Scenarios

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.isHoliday

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.isNeedToTakeReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterId, awardType, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.isOfferEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.isPaused

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.isPostProgressionActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.isProgressionOnVehiclePossible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.isRareLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.isRegularProgressionCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.isSeasonFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.isSeasonStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.isSpecialVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.isValidBattleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prbEntity)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.isVoicedTankman

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankmanGroupName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.replaceOfferByReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.takeAllRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.takeRewardForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, chapterID, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.tankmenCacheUpdate

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IHangarGuiController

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

### gui.Scaleform.daapi.view.common.filter_popover.IHangarGuiController.IHangarGuiDynamicEconomics

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IHangarGuiController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IHangarGuiController.IHangarGuiProvidersHolder

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IHangarGuiController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IHangarGuiController.IHangarGuiScaleformController

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IHangarGuiController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IHangarGuiController.IHangarGuiSubSystem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IHangarGuiController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IHangarGuiController.currentGuiProvider

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IHangarGuiController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IHangarGuiController.dynamicEconomics

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IHangarGuiController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IHangarGuiController.sfController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IHangarGuiController"
}

### gui.Scaleform.daapi.view.common.filter_popover.IItemsCache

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

### gui.Scaleform.daapi.view.common.filter_popover.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IItemsCache"
}

### gui.Scaleform.daapi.view.common.filter_popover.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IItemsCache"
}

### gui.Scaleform.daapi.view.common.filter_popover.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IItemsCache"
}

### gui.Scaleform.daapi.view.common.filter_popover.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IItemsCache"
}

### gui.Scaleform.daapi.view.common.filter_popover.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IItemsCache"
}

### gui.Scaleform.daapi.view.common.filter_popover.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IItemsCache"
}

### gui.Scaleform.daapi.view.common.filter_popover.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.IItemsCache"
}

### gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore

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

### gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore"
}

### gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore"
}

### gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore"
}

### gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore"
}

### gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore"
}

### gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore"
}

### gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore"
}

### gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore"
}

### gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore"
}

### gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore"
}

### gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore"
}

### gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore"
}

### gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore"
}

### gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore"
}

### gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore"
}

### gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore"
}

### gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore"
}

### gui.Scaleform.daapi.view.common.filter_popover.R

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

**Additional Topics:** XML and Game Configuration

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29672, 
  "attribute_names": [
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_BG", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_TOP_BG", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_TOP_BG_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_RECTANGLE", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_RECTANGLE_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACK", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACKGROUND", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACK_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_LINES", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_LARGE", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_MEDIUM", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_TOOLTIPS_RIBBON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_OVERLAY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_OVERLAY_HIGHLIGHTED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_PLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X1_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X1_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X2_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X2_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X3_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X3_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X4_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X4_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X5_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X5_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X1", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X3_WOTPLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X4", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X5", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X1", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X4", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X5", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_DISABLED_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_CARDS_DISABLED_PATTERN", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_BACKGROUND", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_DIVIDERDOTTY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_ITEM_RECIEVED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_NOPREMIUM", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_PLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_WOTPLUS_ACTIVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DASHBOARD", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_BG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_BG_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_ICON_COOLDOWN_SLOT", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_LOCK_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_ACTIVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_CHANGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_COOLDOWN", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_DISABLED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_PREMIUM_LOCKED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_PREMIUM_LOCKED_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_WOTPLUS_LOCKED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_WOTPLUS_LOCKED_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_ICON_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PARENTAL_CONTROL_FLASH", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PARENTAL_CONTROL_PARENTAL_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_BACKGROUND_365", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_BACKGROUND_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_CHECK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_GLOW_ORANGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PLAYER_SUBSCRIPTIONS_BACKGROUND_250X65", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PLAYER_SUBSCRIPTIONS_BACKGROUND_360X80", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_CREDITS_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_CREDITS_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_EXP_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_EXP_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_SQUAD_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_SQUAD_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_366", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_GLOW_366", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_GLOW_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_218X206", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_256X242", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_325X292", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_360X330", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_GLOW_325X292", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_GLOW_360X330", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_SEPARATOR", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_CREDIT_RESERVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_EXCLUDE_MAP_SLOT", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_EXPERIENCE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_PLATOON_BONUS_CREDITS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_PREMIUM_MISSIONS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_BACKGROUND_250", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_BACKGROUND_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_COMPLETED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_DISABLED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_INPROGRESS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_BG_DEFAULT_LARGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_BG_DEFAULT_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_CARD_CORNER", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DISABLED_GLOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DIVIDER_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DIVIDER_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ERROR_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_FREEXP_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_250X340_OFF02", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_250X340_OFF03", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_360X398_0FF2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_360X398_0FF3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_HOVER_OVERLAY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_CHECK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_LOCKED_GLOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_WOTPLUS_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_WOTPREMIUM_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SPINNER", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SUFFIX_SHADOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SUFFIX_SHADOW_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_ACHIEVEMENTS_POINT", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_ACHIEVEMENTS_POINT_BIG", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_CUP_S580X800", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_CUP_S930X1280", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_MAINBACKGROUND", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_PARTICLES_CUP_LIGHT", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_PARTICLES_TEXT_GLOW", 
    "MAPS_ICONS_ACHIEVEMENTS_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_BG_SUMMARY", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_ARROW", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_CATALOGBACKGROUND", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_CHECK", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_CLOSE", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_CUP", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_PLUS", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_PLUS_EXTRA_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_PLUS_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_POINTS_REWARD_ICON_48", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_POINTS_REWARD_ICON_64", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_POINTS_REWARD_ICON_80", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_ARROW", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_ARROW_BIG", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_ARROW_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_SERIES", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_SIMPLE", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_STAGES", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_CONFIRM_ALERT_GLOW", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_CONFIRM_GLOW", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_CONFIRM_INFO_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_DASHED_BORDER_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_DASHED_BORDER_MEDIUM", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_DASHED_BORDER_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBON", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_BLACK_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_BLACK_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_BLACK_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GOLD_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GOLD_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GOLD_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GREEN_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GREEN_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GREEN_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_PURPLE_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_PURPLE_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_PURPLE_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_RED_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_RED_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_RED_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_SILVER_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_SILVER_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_SILVER_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBON_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBON_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_TIP", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_TIP_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_INFO_ICON", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_BACKGROUND", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_EDITING", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_GODRAYS", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_POPUP_NOTIFICATION_ACHIEVEMENT_FIRST_ENTRY_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_POPUP_NOTIFICATION_ACHIEVEMENT_FIRST_ENTRY_WITHOUT_WTR_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_SYS_NOTIFICATION_ACHIEVEMENT_FIRST_ENTRY_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_SYS_NOTIFICATION_ACHIEVEMENT_FIRST_ENTRY_WITHOUT_WTR_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_NOTIFICATION_BACKGROUND_TROPHY", 
    "MAPS_ICONS_ACHIEVEMENTS_NOTIFICATION_CLOSE", 
    "MAPS_ICONS_ACHIEVEMENTS_NOTIFICATION_CLOSE_HOVER", 
    "MAPS_ICONS_ACHIEVEMENTS_NOTIFICATION_PATTERN", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_0_0", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_WOTPR", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_0_0", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_WOTPR", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_0_0", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_WOTPR", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_0_0", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_COLLECTOR20_WING_LEFT_MEDIUM", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_COLLECTOR20_WING_LEFT_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_COLLECTOR20_WING_RIGHT_MEDIUM", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_COLLECTOR20_WING_RIGHT_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_ARROW_RIGHT", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_ARROW_RIGHT_ACTIVE", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_ARROW_RIGHT_HOVER", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_BACKGROUND_ICON", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_CHECKMARK_ICON", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_CUSTOMIZATION_ICON", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_CUSTOMIZATION_ICON_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_DOG_TAG_FRAME_SEQUENCE_0", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_DOG_TAG_FRAME_SEQUENCE_1", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_DOG_TAG_FRAME_SEQUENCE_2"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.boosterBigIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.boosterIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.boosterQualitySourcePath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.boosterTTBigIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.get128ConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.get128DecorConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.get90ConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getAlliance17x19Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getAlliance32x32Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getAlliance32x32InactiveIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getAlliance54x54Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getAllianceGoldIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getAllianceIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getAwardBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getAwardsCarouselIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getBadgeHighlightIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getBadgeStripIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getBlueprintFragment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getBlueprintTooltipLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, totalParts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getBonusHighlight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getBonusOverlay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getBusterSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getColorSettingsFilterImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, filterName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getContactStatusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getCrewBookIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getCustomActionImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, itemTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getCustomizationIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getDefaultLeagueIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getEpicAchievementIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getEpicRandomBattleLoadingTipImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tipNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getEventBoardBadgesGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, groupNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getEventBoardBattleNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, cardinality)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getEventBoardBg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getEventBoardGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, groupNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getEventBoardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, icon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getEventBoardNationFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getEventBoardNationTankFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getEventBoardPlace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, number)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getEventBoardRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getEventBoardSignificative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, param, method)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getEventBoardTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getEventBoardVehicleClass

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getEventBoardVehicleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getExchangeRateBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getFilterLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getFilterNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getFilterVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getFreesSheetImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchID, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getItemBonus16x16

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getItemBonus42x42

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getLevelIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getLootBoxBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, lootBoxType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getMapPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, geometryName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getMasteryLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, masteryLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getNationEmblemIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getParamsTooltipIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, iconType, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getPawnedSheetImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getPersonalMissionOperation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getPersonalMissionOperationImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getPersonalMissionOperationState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getPersonalMissionOperationTile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getPersonalMissionVehicleAwardImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getPersonalMissionVehicleImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getPersonalMissionVehiclePathsImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getPersonalMissionVehiclePathsSmallImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getPersonalMissionVehicleSmallImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getPrebattleConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, conditionName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getPremiumBonusesSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getPremiumDaysAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, type, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getQuestDecoration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, decorationId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getRentVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getSeasonBGImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getSeasonImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getSeasonShineImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getSpecialIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getTokenImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getTokenUndefinedImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getTooltipFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getTradeInNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getUniqueVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, vehName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getVehicleTypeBigIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type, isElite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getVehicleTypeVPanelIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.hasPremiumDaysAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, type, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.maps_icons_battleloading_tips

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.maps_icons_quests_tiles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.maps_icons_vehicletypes_all_png

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.maps_icons_vehicletypes_elite_all_png

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.maps_icons_vehicletypes_gold

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.pingStatusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status, color_blind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.questsStateIconOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.vehicleTypeInactiveOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.vehicleTypeOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.vehicleTypeSilverOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS"
}

### gui.Scaleform.daapi.view.common.filter_popover.SETTINGS_SECTIONS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 77, 
  "attribute_names": [
    "ADVANCED_ACHIEVEMENTS_STORAGE", 
    "AIM_1", 
    "AIM_2", 
    "AIM_3", 
    "AIM_4", 
    "BATTLEPASS_CAROUSEL_FILTER_1", 
    "BATTLE_BORDER_MAP", 
    "BATTLE_COMM", 
    "BATTLE_EVENTS", 
    "BATTLE_HUD", 
    "BATTLE_MATTERS_QUESTS", 
    "BATTLE_PASS_STORAGE", 
    "CAROUSEL_FILTER_1", 
    "CAROUSEL_FILTER_2", 
    "CAROUSEL_FILTER_3", 
    "CAROUSEL_FILTER_3_GROUP", 
    "COMP7_CAROUSEL_FILTER_1", 
    "COMP7_CAROUSEL_FILTER_2", 
    "COMP7_CAROUSEL_FILTER_3", 
    "COMP7_LIGHT_CAROUSEL_FILTER_1", 
    "COMP7_LIGHT_CAROUSEL_FILTER_2", 
    "COMP7_LIGHT_CAROUSEL_FILTER_3", 
    "CONTACTS", 
    "CONTOUR", 
    "CONTROLS", 
    "DAMAGE_INDICATOR", 
    "DAMAGE_LOG", 
    "DOG_TAGS", 
    "EPICBATTLE_CAROUSEL_FILTER_1", 
    "EPICBATTLE_CAROUSEL_FILTER_2", 
    "EPICBATTLE_CAROUSEL_FILTER_3", 
    "EULA_VERSION", 
    "FALLOUT", 
    "FEEDBACK", 
    "FUN_RANDOM_CAROUSEL_FILTER_1", 
    "FUN_RANDOM_CAROUSEL_FILTER_2", 
    "FUN_RANDOM_CAROUSEL_FILTER_3", 
    "GAME", 
    "GAMEPLAY", 
    "GAME_EXTENDED", 
    "GAME_EXTENDED_2", 
    "GRAPHICS", 
    "GUI_START_BEHAVIOR", 
    "HOLIDAY_OPS", 
    "LIMITED_UI_1", 
    "LIMITED_UI_2", 
    "LIMITED_UI_PERMANENT_1", 
    "LIMITED_UI_PERMANENT_2", 
    "MAPBOX_CAROUSEL_FILTER_1", 
    "MAPBOX_CAROUSEL_FILTER_2", 
    "MAPBOX_CAROUSEL_FILTER_3", 
    "MARKERS", 
    "MARKS_ON_GUN", 
    "ONCE_ONLY_HINTS", 
    "ONCE_ONLY_HINTS_2", 
    "ONCE_ONLY_HINTS_3", 
    "ONCE_ONLY_HINTS_GROUP", 
    "PERSONAL_MISSION_3", 
    "PERSONAL_MISSION_4", 
    "QUESTS_PROGRESS", 
    "RANKED_CAROUSEL_FILTER_1", 
    "RANKED_CAROUSEL_FILTER_2", 
    "RANKED_CAROUSEL_FILTER_3", 
    "REFERRAL_PROGRAM", 
    "ROYALE_CAROUSEL_FILTER_1", 
    "ROYALE_CAROUSEL_FILTER_2", 
    "SENIORITY_AWARDS_STORAGE", 
    "SESSION_STATS", 
    "SITUATIONAL_PERKS", 
    "SOUND", 
    "SPG_AIM", 
    "UI_STORAGE", 
    "UI_STORAGE_2", 
    "UI_STORAGE_GROUP", 
    "UNIT_FILTER"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### gui.Scaleform.daapi.view.common.filter_popover.StorageBlueprintsFilterPopover

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_generateMapping", 
    "_getInitialVO"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.common.filter_popover.VehiclesFilterPopover"
  ]
}

### gui.Scaleform.daapi.view.common.filter_popover.StorageBlueprintsFilterPopover._generateMapping

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hasRented, hasEvent, hasRoles, hasCustomization, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.StorageBlueprintsFilterPopover"
}

### gui.Scaleform.daapi.view.common.filter_popover.StorageBlueprintsFilterPopover._getInitialVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filters, xpRateMultiplier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.StorageBlueprintsFilterPopover"
}

### gui.Scaleform.daapi.view.common.filter_popover.TANK_CAROUSEL_FILTER

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 91, 
  "attribute_names": [
    "CHECKBOX_INVENTORY", 
    "INFOTIP_COUNTER", 
    "INFOTIP_EVENT", 
    "INFOTIP_HEADER_DESCRIPTION", 
    "INFOTIP_HEADER_TITLE", 
    "INFOTIP_LEVELS", 
    "INFOTIP_NATIONS", 
    "INFOTIP_ONLY", 
    "INFOTIP_ONLY_ELITE", 
    "INFOTIP_ONLY_FAVORITE", 
    "INFOTIP_ONLY_PREMIUM", 
    "INFOTIP_RENT", 
    "INFOTIP_SEARCHNAMEVEHICLE", 
    "INFOTIP_VEHICLETYPES", 
    "POPOVER_CHECKBOX_BATTLEROYALE", 
    "POPOVER_CHECKBOX_ELITE", 
    "POPOVER_CHECKBOX_EVENT", 
    "POPOVER_CHECKBOX_FAVORITE", 
    "POPOVER_CHECKBOX_PREMIUM", 
    "POPOVER_CHECKBOX_RENTED", 
    "POPOVER_CHECKBOX_UNLOCK_AVAILABLE", 
    "POPOVER_COUNTER", 
    "POPOVER_LABEL_CUSTOMIZATION", 
    "POPOVER_LABEL_HIDDEN", 
    "POPOVER_LABEL_LEVELS", 
    "POPOVER_LABEL_NATIONS", 
    "POPOVER_LABEL_PROGRESSIONS", 
    "POPOVER_LABEL_ROLES_AT_SPG", 
    "POPOVER_LABEL_ROLES_ENUM", 
    "POPOVER_LABEL_ROLES_HEAVYTANK", 
    "POPOVER_LABEL_ROLES_LIGHTTANK", 
    "POPOVER_LABEL_ROLES_MEDIUMTANK", 
    "POPOVER_LABEL_SEARCHNAMEVEHICLE", 
    "POPOVER_LABEL_SPECIALS", 
    "POPOVER_LABEL_VEHICLEROLE", 
    "POPOVER_LABEL_VEHICLETYPES", 
    "POPOVER_TITLE", 
    "TOOLTIP_BATTLEROYALE_BODY", 
    "TOOLTIP_BATTLEROYALE_HEADER", 
    "TOOLTIP_BONUS_BODY", 
    "TOOLTIP_BONUS_HEADER", 
    "TOOLTIP_BROKEN_BODY", 
    "TOOLTIP_BROKEN_HEADER", 
    "TOOLTIP_CLANRENTED_BODY", 
    "TOOLTIP_CLANRENTED_HEADER", 
    "TOOLTIP_CRYSTALS_BODY", 
    "TOOLTIP_CRYSTALS_HEADER", 
    "TOOLTIP_CUSTOMIZATION_CANINSTALLATTACHMENTS_BODY", 
    "TOOLTIP_CUSTOMIZATION_OWN3DSTYLE_BODY", 
    "TOOLTIP_ELITE_BODY", 
    "TOOLTIP_ELITE_HEADER", 
    "TOOLTIP_EVENT_BODY", 
    "TOOLTIP_EVENT_HEADER", 
    "TOOLTIP_FAVORITE_BODY", 
    "TOOLTIP_FAVORITE_HEADER", 
    "TOOLTIP_FREEXPRESERVE_BODY", 
    "TOOLTIP_FREEXPRESERVE_HEADER", 
    "TOOLTIP_GAMEMODE_BODY", 
    "TOOLTIP_GAMEMODE_HEADER", 
    "TOOLTIP_IGR_BODY", 
    "TOOLTIP_IGR_HEADER", 
    "TOOLTIP_INVENTORY", 
    "TOOLTIP_INVENTORY_BODY", 
    "TOOLTIP_INVENTORY_HEADER", 
    "TOOLTIP_ISCOMMONPROGRESSION_BODY", 
    "TOOLTIP_ISCOMMONPROGRESSION_HEADER", 
    "TOOLTIP_ISCOMPETITIVEPROGRESSION_BODY", 
    "TOOLTIP_ISCOMPETITIVEPROGRESSION_HEADER", 
    "TOOLTIP_NATIONS_BODY", 
    "TOOLTIP_PARAMS", 
    "TOOLTIP_PARAMS_BODY", 
    "TOOLTIP_PARAMS_HEADER", 
    "TOOLTIP_PREMIUM_BODY", 
    "TOOLTIP_PREMIUM_HEADER", 
    "TOOLTIP_RANKED_BODY", 
    "TOOLTIP_RANKED_HEADER", 
    "TOOLTIP_RENTED_BODY", 
    "TOOLTIP_RENTED_HEADER", 
    "TOOLTIP_ROLE_BODY", 
    "TOOLTIP_RTSBATTLES_BODY", 
    "TOOLTIP_RTSBATTLES_HEADER", 
    "TOOLTIP_SEARCHINPUT_BODY", 
    "TOOLTIP_SEARCHINPUT_HEADER", 
    "TOOLTIP_TOGGLESWITCHCAROUSEL_BODY", 
    "TOOLTIP_TOGGLESWITCHCAROUSEL_HEADER", 
    "TOOLTIP_VEHICLETYPES_BODY", 
    "getRolesLabel"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.common.filter_popover.TANK_CAROUSEL_FILTER.getRolesLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.TANK_CAROUSEL_FILTER"
}

### gui.Scaleform.daapi.view.common.filter_popover.TankCarouselFilterPopover

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_BASE_SPECIALS_LIST", 
    "_TankCarouselFilterPopover__settingsCore", 
    "_dispose", 
    "_generateMapping", 
    "_getBaseSpecialsList", 
    "_getInitialVO", 
    "_hasClanWarsVehicles", 
    "_readRowCount", 
    "_saveRowCount", 
    "_update", 
    "switchCarouselType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.common.filter_popover.VehiclesFilterPopover"
  ]
}

### gui.Scaleform.daapi.view.common.filter_popover.TankCarouselFilterPopover._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.TankCarouselFilterPopover"
}

### gui.Scaleform.daapi.view.common.filter_popover.TankCarouselFilterPopover._generateMapping

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, hasRented, hasEvent, hasRoles, hasCustomization, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.TankCarouselFilterPopover"
}

### gui.Scaleform.daapi.view.common.filter_popover.TankCarouselFilterPopover._getBaseSpecialsList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.TankCarouselFilterPopover"
}

### gui.Scaleform.daapi.view.common.filter_popover.TankCarouselFilterPopover._getInitialVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filters, xpRateMultiplier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.TankCarouselFilterPopover"
}

### gui.Scaleform.daapi.view.common.filter_popover.TankCarouselFilterPopover._hasClanWarsVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.TankCarouselFilterPopover"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.common.filter_popover.TankCarouselFilterPopover._readRowCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.TankCarouselFilterPopover"
}

### gui.Scaleform.daapi.view.common.filter_popover.TankCarouselFilterPopover._saveRowCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.TankCarouselFilterPopover"
}

### gui.Scaleform.daapi.view.common.filter_popover.TankCarouselFilterPopover._update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.TankCarouselFilterPopover"
}

### gui.Scaleform.daapi.view.common.filter_popover.TankCarouselFilterPopover.switchCarouselType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, selected)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.TankCarouselFilterPopover"
}

### gui.Scaleform.daapi.view.common.filter_popover.TankCarouselFilterPopoverMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "as_setInitDataS", 
    "as_setStateS", 
    "as_showCounterS", 
    "changeFilter", 
    "changeSearchNameVehicle", 
    "switchCarouselType"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView.SmartPopOverView"
  ]
}

### gui.Scaleform.daapi.view.common.filter_popover.TankCarouselFilterPopoverMeta.as_setInitDataS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.TankCarouselFilterPopoverMeta"
}

### gui.Scaleform.daapi.view.common.filter_popover.TankCarouselFilterPopoverMeta.as_setStateS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.TankCarouselFilterPopoverMeta"
}

### gui.Scaleform.daapi.view.common.filter_popover.TankCarouselFilterPopoverMeta.as_showCounterS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, countText)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.TankCarouselFilterPopoverMeta"
}

### gui.Scaleform.daapi.view.common.filter_popover.TankCarouselFilterPopoverMeta.changeFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, groupId, itemId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.TankCarouselFilterPopoverMeta"
}

### gui.Scaleform.daapi.view.common.filter_popover.TankCarouselFilterPopoverMeta.changeSearchNameVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, inputText)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.TankCarouselFilterPopoverMeta"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.common.filter_popover.TankCarouselFilterPopoverMeta.switchCarouselType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, selected)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.TankCarouselFilterPopoverMeta"
}

### gui.Scaleform.daapi.view.common.filter_popover.VEHICLE_CAROUSEL_COUNTERS_SEEN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

vehicleCarouselCountersSeen

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.common.filter_popover.VEHICLE_CLASS_NAME

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "AT_SPG", 
    "HEAVY_TANK", 
    "LIGHT_TANK", 
    "MEDIUM_TANK", 
    "SPG"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.common.filter_popover.VehiclesFilterPopover

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_VehiclesFilterPopover__getRoleVO", 
    "_VehiclesFilterPopover__getRolesLabel", 
    "_VehiclesFilterPopover__getSeenEnties", 
    "_VehiclesFilterPopover__getSelectedVehType", 
    "_VehiclesFilterPopover__markAsSeen", 
    "_VehiclesFilterPopover__onCarouselSwitched", 
    "_dispose", 
    "_generateMapping", 
    "_getInitialVO", 
    "_getUpdateVO", 
    "_packSpecial", 
    "_update", 
    "changeFilter", 
    "changeSearchNameVehicle", 
    "itemsCache", 
    "setTankCarousel"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.TankCarouselFilterPopoverMeta.TankCarouselFilterPopoverMeta"
  ]
}

### gui.Scaleform.daapi.view.common.filter_popover.VehiclesFilterPopover._VehiclesFilterPopover__getRoleVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (role, filters)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.VehiclesFilterPopover"
}

### gui.Scaleform.daapi.view.common.filter_popover.VehiclesFilterPopover._VehiclesFilterPopover__getRolesLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.VehiclesFilterPopover"
}

### gui.Scaleform.daapi.view.common.filter_popover.VehiclesFilterPopover._VehiclesFilterPopover__getSeenEnties

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.VehiclesFilterPopover"
}

### gui.Scaleform.daapi.view.common.filter_popover.VehiclesFilterPopover._VehiclesFilterPopover__getSelectedVehType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filters)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.VehiclesFilterPopover"
}

### gui.Scaleform.daapi.view.common.filter_popover.VehiclesFilterPopover._VehiclesFilterPopover__markAsSeen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entry)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.VehiclesFilterPopover"
}

### gui.Scaleform.daapi.view.common.filter_popover.VehiclesFilterPopover._VehiclesFilterPopover__onCarouselSwitched

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.VehiclesFilterPopover"
}

### gui.Scaleform.daapi.view.common.filter_popover.VehiclesFilterPopover._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.VehiclesFilterPopover"
}

### gui.Scaleform.daapi.view.common.filter_popover.VehiclesFilterPopover._generateMapping

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, hasRented, hasEvent, hasRoles, hasCustomization, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.VehiclesFilterPopover"
}

### gui.Scaleform.daapi.view.common.filter_popover.VehiclesFilterPopover._getInitialVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filters, xpRateMultiplier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.VehiclesFilterPopover"
}

### gui.Scaleform.daapi.view.common.filter_popover.VehiclesFilterPopover._getUpdateVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filters)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.VehiclesFilterPopover"
}

### gui.Scaleform.daapi.view.common.filter_popover.VehiclesFilterPopover._packSpecial

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, entry, filterCtx, isSelected, tooltipRes, enabled)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.VehiclesFilterPopover"
}

### gui.Scaleform.daapi.view.common.filter_popover.VehiclesFilterPopover._update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.VehiclesFilterPopover"
}

### gui.Scaleform.daapi.view.common.filter_popover.VehiclesFilterPopover.changeFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sectionId, itemId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.VehiclesFilterPopover"
}

### gui.Scaleform.daapi.view.common.filter_popover.VehiclesFilterPopover.changeSearchNameVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, inputText)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.VehiclesFilterPopover"
}

### gui.Scaleform.daapi.view.common.filter_popover.VehiclesFilterPopover.setTankCarousel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, carousel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.common.filter_popover.VehiclesFilterPopover"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.common.filter_popover._logger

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

### gui.Scaleform.daapi.view.common.filter_popover._ms

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (key, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.common.filter_popover.getButtonsAssetPath

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.common.filter_popover.getCustomizationTypeAssetPath

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.common.filter_popover.getLevelsAssetPath

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.common.filter_popover.getNationsFilterAssetPath

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.common.filter_popover.isVehicleFilterNew

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (entry)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.common.filter_popover.level

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

11

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.common.filter_popover.makeTooltip

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (header=, body=, note=, attention=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.common.filter_popover.FILTER_KEYS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getVisibleGameModes (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.isChooseRewardEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.isDisabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.isAllMainChaptersBought (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getExtraChapterIDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getMainChapterIDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.hasExtra (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getCurrentLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getSeasonID (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getBattlePassCost (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.isVoicedTankman (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.isGameModeEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getFinalOfferTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getChapterIDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getChapterRemainingTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.isEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.takeRewardForLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getSeasonStartTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.activateChapter (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getStylesConfig (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.isSeasonFinished (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getTankmenScreens (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getHolidayChapterID (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getMaxLevelInChapter (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getLevelByPoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.isProgressionOnVehiclePossible (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getSpecialVehicleCapBonus (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getPointsInChapter (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getTankmenEntitlements (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getRegularChapterIDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getRewardLogic (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getChapterState (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getPackedAwardsInterval (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.takeAllRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.isChapterCompleted (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getFreeFinalRewardTypes (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getSeasonFinishTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getChapterExpiration (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getCompletedCyclesCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getNotChosenRewardsIter (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getLevelsConfig (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.isOfferEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getSeasonNum (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getChapterIndex (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getVehicleProgression (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getPointsDiffForVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getSupportedArenaBonusTypes (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.isPaused (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.replaceOfferByReward (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.canChooseAnyReward (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getPerBattleRoyalePoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getSeasonTimeLeft (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.hasMaxPointsOnVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getFreePoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.isRareLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getState (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.isChapterExists (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getFullChapterPoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getLevelProgression (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getProgressionByPoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getLevelPoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.isFinalLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.isPostProgressionActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getSpecialVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.isSeasonStarted (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getChapterStarterPack (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getChapterConfig (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.tankmenCacheUpdate (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getSingleAward (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getCurrentCollectionId (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.isCompleted (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.isNeedToTakeReward (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getCurrentChapterID (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getChapterLevelInterval (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getCurrentLevelWithPostProgress (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.isValidBattleType (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getPostProgressionChapterID (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getVehicleCapBonus (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getFinalOfferTimeLeft (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.isHoliday (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.isSpecialVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.hasActiveChapter (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.isRegularProgressionCompleted (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getNotChosenRewardCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.hasAnyOfferGiftToken (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.isExtraChapter (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getPaidFinalRewardTypes (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.isActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getChapterStyleProgress (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.isBought (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getPerBattlePoints (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.isChapterActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getTankmenScreenID (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getLevelInChapter (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getSpecialTankmen (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getChapterToTankmenScreen (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.isVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getAwardsInterval (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.IBattlePassController.getRewardTypes (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getBonusHighlight (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getTooltipFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getEpicRandomBattleLoadingTipImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getEventBoardNationTankFlagIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getEventBoardRating (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getEventBoardVehicleLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getSeasonBGImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getEpicAchievementIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.boosterIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getResource (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.maps_icons_battleloading_tips (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.maps_icons_vehicletypes_gold (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getItemBonus42x42 (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getPersonalMissionVehiclePathsSmallImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getAlliance54x54Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getEventBoardBg (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getColorSettingsFilterImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getUniqueVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getFilterNation (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getBusterSmallIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getParamsTooltipIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getEventBoardSignificative (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getAllianceGoldIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getEventBoardPlace (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getAlliance32x32InactiveIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getVehicleTypeVPanelIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getBlueprintFragment (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getEventBoardVehicleClass (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getPawnedSheetImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getRentVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getTokenImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getPersonalMissionOperationTile (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getMasteryLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getPersonalMissionVehicleAwardImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.vehicleTypeInactiveOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getMapPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getVehicleTypeBigIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getPersonalMissionVehicleSmallImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.vehicleTypeOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.vehicleTypeSilverOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getEventBoardBattleNum (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.boosterQualitySourcePath (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getPrebattleConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getNationEmblemIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getBlueprintTooltipLayout (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getFreesSheetImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getExchangeRateBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getAwardsCarouselIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getQuestDecoration (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getAwardBadgeIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getLootBoxBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.maps_icons_vehicletypes_elite_all_png (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getSeasonImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getDefaultLeagueIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getCustomActionImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getBadgeHighlightIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getLevelIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getTradeInNationFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getFilterVehicleType (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getFilterLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.hasPremiumDaysAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getNationFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getContactStatusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.maps_icons_quests_tiles (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.boosterBigIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.get128ConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getBadgeStripIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.get128DecorConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getCustomizationIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getPremiumBonusesSmallIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.get90ConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.maps_icons_vehicletypes_all_png (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getPersonalMissionVehicleImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getPersonalMissionOperationState (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getSpecialIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getAllianceIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getItemBonus16x16 (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getPersonalMissionOperation (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getAlliance32x32Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getAlliance17x19Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getEventBoardNationFlagIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getTokenUndefinedImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.questsStateIconOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getSeasonShineImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getEventBoardTank (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getPersonalMissionOperationImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getPremiumDaysAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getEventBoardGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.boosterTTBigIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getEventBoardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getPersonalMissionVehiclePathsImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getCrewBookIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getEventBoardBadgesGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getBonusOverlay (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.getBadgeIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.RES_ICONS.pingStatusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.TankCarouselFilterPopoverMeta - **INHERITS** -> gui.Scaleform.daapi.view.lobby.popover.SmartPopOverView.SmartPopOverView (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.filter_popover.TankCarouselFilterPopoverMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.TankCarouselFilterPopoverMeta.changeSearchNameVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.TankCarouselFilterPopoverMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.TankCarouselFilterPopoverMeta.switchCarouselType (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.TankCarouselFilterPopoverMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.TankCarouselFilterPopoverMeta.changeFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.TankCarouselFilterPopoverMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.TankCarouselFilterPopoverMeta.as_setStateS (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.TankCarouselFilterPopoverMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.TankCarouselFilterPopoverMeta.as_showCounterS (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.TankCarouselFilterPopoverMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.TankCarouselFilterPopoverMeta.as_setInitDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.CustomizationButtons - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.filter_popover.CustomizationButtons - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.CustomizationButtons._member_type_ (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.common.filter_popover - **IMPORTS** -> constants (Runtime module namespace reference)
- gui.Scaleform.daapi.view.common.filter_popover.VehiclesFilterPopover - **INHERITS** -> gui.Scaleform.daapi.view.meta.TankCarouselFilterPopoverMeta.TankCarouselFilterPopoverMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.filter_popover.VehiclesFilterPopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.VehiclesFilterPopover._VehiclesFilterPopover__getSeenEnties (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.VehiclesFilterPopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.VehiclesFilterPopover._getUpdateVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.VehiclesFilterPopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.VehiclesFilterPopover._VehiclesFilterPopover__getSelectedVehType (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.VehiclesFilterPopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.VehiclesFilterPopover._VehiclesFilterPopover__getRoleVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.VehiclesFilterPopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.VehiclesFilterPopover._VehiclesFilterPopover__onCarouselSwitched (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.VehiclesFilterPopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.VehiclesFilterPopover._packSpecial (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.VehiclesFilterPopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.VehiclesFilterPopover.changeSearchNameVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.VehiclesFilterPopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.VehiclesFilterPopover.setTankCarousel (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.VehiclesFilterPopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.VehiclesFilterPopover._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.VehiclesFilterPopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.VehiclesFilterPopover._update (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.VehiclesFilterPopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.VehiclesFilterPopover._generateMapping (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.VehiclesFilterPopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.VehiclesFilterPopover._VehiclesFilterPopover__markAsSeen (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.VehiclesFilterPopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.VehiclesFilterPopover.changeFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.VehiclesFilterPopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.VehiclesFilterPopover._getInitialVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.VehiclesFilterPopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.VehiclesFilterPopover._VehiclesFilterPopover__getRolesLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.TANK_CAROUSEL_FILTER - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.filter_popover.TANK_CAROUSEL_FILTER - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.TANK_CAROUSEL_FILTER.getRolesLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover - **IMPORTS** -> account_helpers.settings_core.settings_constants (Runtime module namespace reference)
- gui.Scaleform.daapi.view.common.filter_popover.IHangarGuiController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.filter_popover.IHangarGuiController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.IHangarGuiController.IHangarGuiDynamicEconomics (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IHangarGuiController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.IHangarGuiController.IHangarGuiSubSystem (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IHangarGuiController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.IHangarGuiController.IHangarGuiProvidersHolder (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IHangarGuiController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.filter_popover.IHangarGuiController.sfController (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.filter_popover.IHangarGuiController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.IHangarGuiController.IHangarGuiScaleformController (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IHangarGuiController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.filter_popover.IHangarGuiController.dynamicEconomics (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.filter_popover.IHangarGuiController - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.filter_popover.IHangarGuiController.currentGuiProvider (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.filter_popover.BattlePassFilterConsts - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.filter_popover.VEHICLE_CLASS_NAME - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.filter_popover.StorageBlueprintsFilterPopover - **INHERITS** -> gui.Scaleform.daapi.view.common.filter_popover.VehiclesFilterPopover (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.filter_popover.StorageBlueprintsFilterPopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.StorageBlueprintsFilterPopover._getInitialVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.StorageBlueprintsFilterPopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.StorageBlueprintsFilterPopover._generateMapping (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.Scaleform.daapi.view.common.filter_popover - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.Scaleform.daapi.view.common.filter_popover.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.filter_popover.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.getNotifications (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.setManualData (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.AccountSettings._getValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.setCounters (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.getFavorites (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.clearCache (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.getCounters (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.setNotifications (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.AccountSettings._readSection (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.AccountSettings._readUserSection (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.getFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.setSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.rebindKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.convert (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.getSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.setFavorites (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.setFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.getManualData (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.AccountSettings._setValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.onSettingsChanging (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.TankCarouselFilterPopover - **INHERITS** -> gui.Scaleform.daapi.view.common.filter_popover.VehiclesFilterPopover (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.filter_popover.TankCarouselFilterPopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.TankCarouselFilterPopover.switchCarouselType (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.TankCarouselFilterPopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.TankCarouselFilterPopover._getInitialVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.TankCarouselFilterPopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.TankCarouselFilterPopover._getBaseSpecialsList (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.TankCarouselFilterPopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.TankCarouselFilterPopover._readRowCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.TankCarouselFilterPopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.TankCarouselFilterPopover._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.TankCarouselFilterPopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.TankCarouselFilterPopover._hasClanWarsVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.TankCarouselFilterPopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.TankCarouselFilterPopover._generateMapping (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.TankCarouselFilterPopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.TankCarouselFilterPopover._saveRowCount (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.TankCarouselFilterPopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.TankCarouselFilterPopover._update (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.CustomizationViewKeys - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.filter_popover.CustomizationViewKeys - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.CustomizationViewKeys._member_type_ (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.FilterSetupContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.filter_popover.FILTER_POPOVER_SECTION - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.filter_popover.SETTINGS_SECTIONS - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.filter_popover - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.Scaleform.daapi.view.common.filter_popover.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.filter_popover.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.filter_popover.IItemsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.filter_popover.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.filter_popover.IItemsCache.items (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.filter_popover.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.filter_popover.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.filter_popover.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.IItemsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.IItemsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.IItemsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore.isReady (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore.applySetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore.packSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore.getSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore.storages (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore.options (Runtime property descriptor)
- gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore.applySettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.HangarTankCarouselFilterPopover - **INHERITS** -> gui.Scaleform.daapi.view.common.filter_popover.TankCarouselFilterPopover (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.filter_popover.HangarTankCarouselFilterPopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.HangarTankCarouselFilterPopover.changeFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.HangarTankCarouselFilterPopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.HangarTankCarouselFilterPopover._getInitialVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.HangarTankCarouselFilterPopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.HangarTankCarouselFilterPopover._getBaseSpecialsList (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.filter_popover - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.common.filter_popover - **IMPORTS** -> itertools (Runtime module namespace reference)
- gui.Scaleform.daapi.view.common.filter_popover.REQ_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.filter_popover.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.REQ_CRITERIA.CREW_ITEM (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.REQ_CRITERIA.EQUIPMENT (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.REQ_CRITERIA.MENTORING_LICENSE (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.REQ_CRITERIA.EMPTY (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.REQ_CRITERIA.ARTEFACT (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.REQ_CRITERIA.INVENTORY_OR_UNLOCKED (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.REQ_CRITERIA.NONE (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.REQ_CRITERIA.SHELL (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.REQ_CRITERIA.UNLOCKED (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.REQ_CRITERIA.BATTLE_BOOSTER (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.REQ_CRITERIA.SECRET (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.REQ_CRITERIA.DISCLOSABLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.REQ_CRITERIA.CUSTOMIZATION (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.REQ_CRITERIA.RECERTIFICATION_FORM (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.REQ_CRITERIA.DISCOUNT_SELL (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.REQ_CRITERIA.COLLECTIBLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.REQ_CRITERIA.RECRUIT (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.REQ_CRITERIA.IN_OWNERSHIP (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.REQ_CRITERIA.INVENTORY (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.REQ_CRITERIA.REMOVABLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.REQ_CRITERIA.VEHICLE (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.REQ_CRITERIA.DISCOUNT_BUY (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.REQ_CRITERIA.TANKMAN (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.REQ_CRITERIA.BADGE (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.REQ_CRITERIA.HIDDEN (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.REQ_CRITERIA.ALL (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.REQ_CRITERIA.OPTIONAL_DEVICE (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.REQ_CRITERIA.CREW_SKINS (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.REQ_CRITERIA.DEMOUNT_KIT (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.REQ_CRITERIA - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.REQ_CRITERIA.BOOSTER (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.CustomizationHangarVehicleFilterLogger - **INHERITS** -> uilogging.customization_3d_objects.logger.CustomizationMetricsLogger (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.filter_popover.CustomizationHangarVehicleFilterLogger - **INHERITS** -> uilogging.customization_3d_objects.logger._TutorialMixin (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.filter_popover.CustomizationHangarVehicleFilterLogger - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.CustomizationHangarVehicleFilterLogger.onFilterButtonClick (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.BattlePassCarouselFilterPopover - **INHERITS** -> gui.Scaleform.daapi.view.common.filter_popover.HangarTankCarouselFilterPopover (Runtime class __bases__)
- gui.Scaleform.daapi.view.common.filter_popover.BattlePassCarouselFilterPopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.BattlePassCarouselFilterPopover._getInitialVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover.BattlePassCarouselFilterPopover - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover.BattlePassCarouselFilterPopover._generateMapping (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover._CAPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover._CAPS.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover._CAPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover._CAPS.checkAny (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover._CAPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover._CAPS.get (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover._CAPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover._CAPS.check (Runtime class dictionary)
- gui.Scaleform.daapi.view.common.filter_popover._CAPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.common.filter_popover._CAPS.checkAll (Runtime class dictionary)