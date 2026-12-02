# gui.impl.lobby.hangar.presenters.vehicle_filters_presenter

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.hangar.presenters.vehicle_filters_presenter
- **Objects:** 84
- **Updated:** 2026-12-02 11:12:15

## Objects

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/hangar/presenters/vehicle_filters_presenter.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "BattlePassFilterConsts", 
    "BigWorld", 
    "CarouselTypeSetting", 
    "FILTER_KEYS", 
    "FilterSection", 
    "GUI_NATIONS", 
    "ISettingsCore", 
    "RoleSection", 
    "SETTINGS_SECTIONS", 
    "VEHICLE_CLASS_NAME", 
    "VEHICLE_LEVELS", 
    "VEHICLE_ROLES_LABELS_BY_CLASS", 
    "VEHICLE_TYPES_ORDER", 
    "VehicleFilterModel", 
    "VehicleFiltersDataProvider", 
    "ViewComponent", 
    "_CAROUSEL_ROW_COUNT_TYPE", 
    "_VEHICLE_LEVEL_FILTERS", 
    "absolute_import", 
    "dependency", 
    "json", 
    "level", 
    "settings_constants", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.BattlePassFilterConsts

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

**Additional Topics:** Battle Logic, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.CarouselTypeSetting

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "CAROUSEL_TYPES", 
    "OPTIONS", 
    "_getOptions", 
    "getDefaultValue", 
    "getRowCount"
  ], 
  "bases": [
    "account_helpers.settings_core.options.StorageDumpSetting"
  ]
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.CarouselTypeSetting.OPTIONS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.CarouselTypeSetting"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.CarouselTypeSetting._getOptions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.CarouselTypeSetting"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.CarouselTypeSetting.getDefaultValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.CarouselTypeSetting"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.CarouselTypeSetting.getRowCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.CarouselTypeSetting"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.FILTER_KEYS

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

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.FilterSection

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "BATTLEPASS", 
    "LEVELS", 
    "NATIONS", 
    "ROLES", 
    "SPECIALS", 
    "TEXTSEARCH", 
    "VEHICLETYPES", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.FilterSection._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.FilterSection"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore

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

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore.applySetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore.applySettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore.applyStorages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore.clearStorages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore.confirmChanges

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmators)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore.getApplyMethod

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore.interfaceScale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore.isReady

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore.isSettingChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore.options

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore.packSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore.previewSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore.revertSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Hangar and Garage, Resources and Configuration

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore.setOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, overrideDict, disableStorages)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore.storages

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore.unsetOverrideSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.RoleSection

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "ATSPG", 
    "HEAVYTANK", 
    "LIGHTTANK", 
    "MEDIUMTANK", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.RoleSection._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.RoleSection"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.SETTINGS_SECTIONS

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

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Equipment and Consumables, Hangar and Garage

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VEHICLE_CLASS_NAME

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

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFilterModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_initialize", 
    "getCarouselRowCount", 
    "getDefaultFilters", 
    "getFilters", 
    "getNationsOrder", 
    "getNationsOrderType", 
    "onCarouselTypeChange", 
    "onResetFilter", 
    "onSaveFilter", 
    "setCarouselRowCount", 
    "setDefaultFilters", 
    "setFilters", 
    "setNationsOrder"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFilterModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFilterModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFilterModel.getCarouselRowCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFilterModel"
}

**Additional Topics:** Hangar and Garage, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFilterModel.getDefaultFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFilterModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFilterModel.getFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFilterModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFilterModel.getNationsOrder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFilterModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFilterModel.getNationsOrderType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFilterModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFilterModel.setCarouselRowCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFilterModel"
}

**Additional Topics:** Hangar and Garage, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFilterModel.setDefaultFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFilterModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFilterModel.setFilters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFilterModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFilterModel.setNationsOrder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFilterModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFiltersDataProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "_VehicleFiltersDataProvider__convertSection", 
    "_VehicleFiltersDataProvider__convertToModel", 
    "_VehicleFiltersDataProvider__onCarouselSettingsChange", 
    "_VehicleFiltersDataProvider__onCarouselTypeChanged", 
    "_VehicleFiltersDataProvider__onResetFilter", 
    "_VehicleFiltersDataProvider__onSaveFilter", 
    "_VehicleFiltersDataProvider__settingsCore", 
    "_VehicleFiltersDataProvider__updateCarousel", 
    "_VehicleFiltersDataProvider__updateModel", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_generateMappings", 
    "_getBaseSpecialSection", 
    "_getEvents", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFiltersDataProvider._VehicleFiltersDataProvider__convertSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, sectionKey, filters)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFiltersDataProvider"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFiltersDataProvider._VehicleFiltersDataProvider__convertToModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, filters)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFiltersDataProvider"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFiltersDataProvider._VehicleFiltersDataProvider__onCarouselSettingsChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFiltersDataProvider"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFiltersDataProvider._VehicleFiltersDataProvider__onCarouselTypeChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFiltersDataProvider"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFiltersDataProvider._VehicleFiltersDataProvider__onResetFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFiltersDataProvider"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFiltersDataProvider._VehicleFiltersDataProvider__onSaveFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFiltersDataProvider"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFiltersDataProvider._VehicleFiltersDataProvider__updateCarousel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFiltersDataProvider"
}

**Additional Topics:** Hangar and Garage, Equipment and Consumables, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFiltersDataProvider._VehicleFiltersDataProvider__updateModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFiltersDataProvider"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFiltersDataProvider._generateMappings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFiltersDataProvider"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFiltersDataProvider._getBaseSpecialSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFiltersDataProvider"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Resources and Configuration, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFiltersDataProvider._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFiltersDataProvider"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFiltersDataProvider._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFiltersDataProvider"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFiltersDataProvider.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFiltersDataProvider"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "_ViewComponent__constructChildFromFactory", 
    "_ViewComponent__onChildEnabledChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_constructChild", 
    "_finalize", 
    "_getChild", 
    "_getChildComponents", 
    "_getRoot", 
    "_initChildren", 
    "_onLoading", 
    "_prepareChild", 
    "_prepareChildren", 
    "_registerChild", 
    "_removeChildren", 
    "_setChild", 
    "_unregisterChild", 
    "dependencies", 
    "dependents", 
    "getChildByPosId", 
    "isEnabled", 
    "prepare", 
    "setEnabled"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent._ViewComponent__constructChildFromFactory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resId, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent._ViewComponent__onChildEnabledChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent._constructChild

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent._getChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent._getRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent._initChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent._prepareChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent._prepareChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent._registerChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent._removeChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent._setChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent._unregisterChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, destroy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent.dependencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent.dependents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent.getChildByPosId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent.setEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent"
}

### gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.level

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

11

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

## Relationships

- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFiltersDataProvider - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFiltersDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFiltersDataProvider._VehicleFiltersDataProvider__onSaveFilter (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFiltersDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFiltersDataProvider._VehicleFiltersDataProvider__convertSection (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFiltersDataProvider - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFiltersDataProvider.viewModel (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFiltersDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFiltersDataProvider._getEvents (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFiltersDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFiltersDataProvider._VehicleFiltersDataProvider__onCarouselSettingsChange (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFiltersDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFiltersDataProvider._VehicleFiltersDataProvider__onCarouselTypeChanged (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFiltersDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFiltersDataProvider._VehicleFiltersDataProvider__updateCarousel (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFiltersDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFiltersDataProvider._onLoading (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFiltersDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFiltersDataProvider._VehicleFiltersDataProvider__updateModel (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFiltersDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFiltersDataProvider._VehicleFiltersDataProvider__onResetFilter (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFiltersDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFiltersDataProvider._generateMappings (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFiltersDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFiltersDataProvider._VehicleFiltersDataProvider__convertToModel (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFiltersDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFiltersDataProvider._getBaseSpecialSection (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.FILTER_KEYS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFilterModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFilterModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFilterModel.setCarouselRowCount (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFilterModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFilterModel.getFilters (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFilterModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFilterModel.getCarouselRowCount (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFilterModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFilterModel._initialize (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFilterModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFilterModel.getNationsOrderType (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFilterModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFilterModel.setDefaultFilters (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFilterModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFilterModel.setNationsOrder (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFilterModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFilterModel.getDefaultFilters (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFilterModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFilterModel.getNationsOrder (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFilterModel - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VehicleFilterModel.setFilters (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.SETTINGS_SECTIONS - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent.setEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent._finalize (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent._initChildren (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent._prepareChild (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent.dependencies (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent.getChildByPosId (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent._setChild (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent._registerChild (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent._constructChild (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent.prepare (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent._onLoading (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent._prepareChildren (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent._removeChildren (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent._getChildComponents (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent._unregisterChild (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent._getRoot (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent.dependents (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent._getChild (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent.isEnabled (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore.clearStorages (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore.isReady (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore.setOverrideSettings (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore.revertSettings (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore.applySetting (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore.fini (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore.applyStorages (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore.interfaceScale (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore.packSettings (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore.isSettingChanged (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore.clear (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore.serverSettings (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore.init (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore.previewSetting (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore.unsetOverrideSettings (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore.getSetting (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore.getApplyMethod (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore.storages (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore - **DECLARES_PROPERTY** -> gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore.options (Runtime property descriptor)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore.applySettings (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.ISettingsCore.confirmChanges (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter - **IMPORTS** -> account_helpers.settings_core.settings_constants (Runtime module namespace reference)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.FilterSection - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.FilterSection - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.FilterSection._member_type_ (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.CarouselTypeSetting - **INHERITS** -> account_helpers.settings_core.options.StorageDumpSetting (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.CarouselTypeSetting - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.CarouselTypeSetting._getOptions (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.CarouselTypeSetting - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.CarouselTypeSetting.getDefaultValue (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.CarouselTypeSetting - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.CarouselTypeSetting.getRowCount (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.CarouselTypeSetting - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.CarouselTypeSetting.OPTIONS (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.VEHICLE_CLASS_NAME - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.BattlePassFilterConsts - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter - **IMPORTS** -> json (Runtime module namespace reference)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.RoleSection - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.RoleSection - **DECLARES_METHOD** -> gui.impl.lobby.hangar.presenters.vehicle_filters_presenter.RoleSection._member_type_ (Runtime class dictionary)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.hangar.presenters.vehicle_filters_presenter - **IMPORTS** -> BigWorld (Runtime module namespace reference)