# comp7_light.gui.impl.lobby.comp7_light_event_banner

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/comp7_light.gui.impl.lobby.comp7_light_event_banner
- **Objects:** 65
- **Updated:** 2026-12-02 10:58:42

## Objects

### comp7_light.gui.impl.lobby.comp7_light_event_banner

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7_light/scripts/client/comp7_light/gui/impl/lobby/comp7_light_event_banner.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "COMP7_LIGHT_BANNER_FIRST_APPEARANCE_TIMESTAMP", 
    "COMP7_LIGHT_ENTRY_POINT_ALIAS", 
    "Comp7CoreEventBanner", 
    "Comp7LightEntryPointTooltip", 
    "Comp7LightEventBanner", 
    "Comp7LightSeasonState", 
    "IComp7LightController", 
    "R", 
    "SELECTOR_BATTLE_TYPES", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "selectComp7Light", 
    "weakref"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### comp7_light.gui.impl.lobby.comp7_light_event_banner.COMP7_LIGHT_BANNER_FIRST_APPEARANCE_TIMESTAMP

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

comp7LightBannerFirstAppearanceTimestamp

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Vehicle Customization, Events and Handlers, User Interface

### comp7_light.gui.impl.lobby.comp7_light_event_banner.COMP7_LIGHT_ENTRY_POINT_ALIAS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

Comp7LightEntryPoint

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Events and Handlers, User Interface

### comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_Comp7CoreEventBanner__eventsService", 
    "_Comp7CoreEventBanner__onUpdate", 
    "_accountSettingsTimestampFlag", 
    "_modeController", 
    "_seasonStateClazz", 
    "_selectMode", 
    "_selectorBattleType", 
    "_vehicleLevel", 
    "bannerState", 
    "createToolTipContent", 
    "eventEndDate", 
    "eventStartDate", 
    "isEntryPointAvailable", 
    "isMode", 
    "onAppear", 
    "onClick", 
    "onDisappear", 
    "playAppearAnim", 
    "prepare", 
    "timerValue"
  ], 
  "bases": [
    "gui.impl.lobby.user_missions.hangar_widget.event_banners.standard_event_banner.StandardEventBanner"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner._Comp7CoreEventBanner__onUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner._accountSettingsTimestampFlag

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner._modeController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Events and Handlers, User Interface

### comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner._seasonStateClazz

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner._selectMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner"
}

**Additional Topics:** Battle Modes and Scenarios, Events and Handlers, User Interface

### comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner._selectorBattleType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner"
}

**Additional Topics:** Battle Logic, Events and Handlers, User Interface

### comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner._vehicleLevel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner.bannerState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner.eventEndDate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner.eventStartDate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner.isEntryPointAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (modeCtrl=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner.isMode

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner"
}

**Additional Topics:** Battle Modes and Scenarios, Events and Handlers, User Interface

### comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner.onAppear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner.onClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner.onDisappear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner.playAppearAnim

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner.timerValue

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface, Timers and Scheduling

### comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7LightEntryPointTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_Comp7LightEntryPointTooltip__comp7LightController", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_modeController", 
    "_seasonNameClazz", 
    "_seasonStateClazz"
  ], 
  "bases": [
    "comp7_core.gui.impl.lobby.tooltips.entry_point_tooltip.Comp7CoreEntryPointTooltip"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7LightEntryPointTooltip._modeController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7LightEntryPointTooltip"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Events and Handlers, User Interface

### comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7LightEntryPointTooltip._seasonNameClazz

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7LightEntryPointTooltip"
}

**Additional Topics:** Events and Handlers, User Interface

### comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7LightEntryPointTooltip._seasonStateClazz

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7LightEntryPointTooltip"
}

**Additional Topics:** Events and Handlers, User Interface

### comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7LightEventBanner

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "NAME", 
    "_Comp7LightEventBanner__comp7LightController", 
    "_accountSettingsTimestampFlag", 
    "_modeController", 
    "_seasonStateClazz", 
    "_selectMode", 
    "_selectorBattleType", 
    "borderColor", 
    "createToolTipContent", 
    "inProgressDescription", 
    "introDescription", 
    "isEntryPointAvailable"
  ], 
  "bases": [
    "comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7LightEventBanner._accountSettingsTimestampFlag

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7LightEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7LightEventBanner._modeController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7LightEventBanner"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Events and Handlers, User Interface

### comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7LightEventBanner._seasonStateClazz

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7LightEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7LightEventBanner._selectMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7LightEventBanner"
}

**Additional Topics:** Battle Modes and Scenarios, Events and Handlers, User Interface

### comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7LightEventBanner._selectorBattleType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7LightEventBanner"
}

**Additional Topics:** Battle Logic, Events and Handlers, User Interface

### comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7LightEventBanner.borderColor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7LightEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7LightEventBanner.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7LightEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7LightEventBanner.inProgressDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7LightEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7LightEventBanner.introDescription

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7LightEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7LightEventBanner.isEntryPointAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7LightEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7LightSeasonState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "ACTIVE", 
    "DISABLED", 
    "END", 
    "ENDSOON", 
    "JUSTSTARTED", 
    "NOTSTARTED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7LightSeasonState._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

int(x=0) -> int or long
int(x, base=10) -> int or long

Convert a number or string to an integer, or return 0 if no arguments
are given.  If x is floating point, the conversion truncates towards zero.
If x is outside the integer range, the function returns a long instead.

If x is not a number or if base is given, then x must be a string or
Unicode object representing an integer literal in the given base.  The
literal can be preceded by '+' or '-' and be surrounded by whitespace.
The base defaults to 10.  Valid bases are 0 and 2-36.  Base 0 means to
interpret the base from the string as an integer literal.
>>> int('0b100', base=0)
4

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7LightSeasonState"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text

### comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "battleModifiers", 
    "getCurrentSeason", 
    "getEquipmentStartLevel", 
    "getPoiEquipmentOverrides", 
    "getPreannouncedSeason", 
    "getRoleEquipment", 
    "getRoleEquipmentKey", 
    "getRoleEquipmentOverrides", 
    "hasSuitableVehicles", 
    "isAvailable", 
    "isBanned", 
    "isBattleModifiersAvailable", 
    "isEnabled", 
    "isFrozen", 
    "isModePrbActive", 
    "isOffline", 
    "isProgressionActive", 
    "isSuitableVehicle", 
    "onModeConfigChanged", 
    "onStatusTick", 
    "onStatusUpdated", 
    "vehicleIsAvailableForBuy", 
    "vehicleIsAvailableForRestore"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController.battleModifiers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController"
}

**Additional Topics:** Battle Logic, Entities and Components, Events and Handlers, User Interface

### comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController.getCurrentSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController.getEquipmentStartLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController.getPoiEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, poiName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController.getPreannouncedSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController.getRoleEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController.getRoleEquipmentKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController.getRoleEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Vehicles

### comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController.isBanned

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController.isBattleModifiersAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController"
}

**Additional Topics:** Battle Logic, Entities and Components, Events and Handlers, User Interface

### comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController.isFrozen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController.isModePrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Events and Handlers, User Interface

### comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController.isOffline

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController.isProgressionActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Progression and Economy

### comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController.isSuitableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Vehicles

### comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController.vehicleIsAvailableForBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Vehicles

### comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController.vehicleIsAvailableForRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Store and Purchases

### comp7_light.gui.impl.lobby.comp7_light_event_banner.R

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

**Additional Topics:** XML and Game Configuration, Events and Handlers, User Interface, Resources and Configuration

### comp7_light.gui.impl.lobby.comp7_light_event_banner.SELECTOR_BATTLE_TYPES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "COMP7_LIGHT", 
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.prb_control.settings.SELECTOR_BATTLE_TYPES", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Battle Logic, Events and Handlers, User Interface

### comp7_light.gui.impl.lobby.comp7_light_event_banner.SELECTOR_BATTLE_TYPES._const_type

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_event_banner.SELECTOR_BATTLE_TYPES"
}

**Additional Topics:** Battle Logic, Events and Handlers, User Interface

### comp7_light.gui.impl.lobby.comp7_light_event_banner.selectComp7Light

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface

## Relationships

- comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7LightEventBanner - **INHERITS** -> comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner (Runtime class __bases__)
- comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7LightEventBanner - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7LightEventBanner.borderColor (Runtime property descriptor)
- comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7LightEventBanner - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7LightEventBanner._modeController (Runtime property descriptor)
- comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7LightEventBanner - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7LightEventBanner.inProgressDescription (Runtime property descriptor)
- comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7LightEventBanner - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7LightEventBanner.introDescription (Runtime property descriptor)
- comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7LightEventBanner - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7LightEventBanner.isEntryPointAvailable (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7LightEventBanner - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7LightEventBanner._selectorBattleType (Runtime property descriptor)
- comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7LightEventBanner - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7LightEventBanner._seasonStateClazz (Runtime property descriptor)
- comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7LightEventBanner - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7LightEventBanner.createToolTipContent (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7LightEventBanner - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7LightEventBanner._selectMode (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7LightEventBanner - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7LightEventBanner._accountSettingsTimestampFlag (Runtime property descriptor)
- comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController.getPreannouncedSeason (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController.isFrozen (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController.isProgressionActive (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController.battleModifiers (Runtime property descriptor)
- comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController.isOffline (Runtime property descriptor)
- comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController.getEquipmentStartLevel (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController.isBanned (Runtime property descriptor)
- comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController.getCurrentSeason (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController.isEnabled (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController.isModePrbActive (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController.isSuitableVehicle (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController.getRoleEquipmentKey (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController.hasSuitableVehicles (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController.isBattleModifiersAvailable (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController.isAvailable (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_event_banner.IComp7LightController.getRoleEquipment (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_event_banner.SELECTOR_BATTLE_TYPES - **INHERITS** -> gui.prb_control.settings.SELECTOR_BATTLE_TYPES (Runtime class __bases__)
- comp7_light.gui.impl.lobby.comp7_light_event_banner.SELECTOR_BATTLE_TYPES - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- comp7_light.gui.impl.lobby.comp7_light_event_banner.SELECTOR_BATTLE_TYPES - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_event_banner.SELECTOR_BATTLE_TYPES._const_type (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_event_banner - **IMPORTS** -> weakref (Runtime module namespace reference)
- comp7_light.gui.impl.lobby.comp7_light_event_banner - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7LightSeasonState - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7LightSeasonState - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7LightSeasonState._member_type_ (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_event_banner - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.standard_event_banner.StandardEventBanner (Runtime class __bases__)
- comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner._vehicleLevel (Runtime property descriptor)
- comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner._accountSettingsTimestampFlag (Runtime property descriptor)
- comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner.onClick (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner.eventEndDate (Runtime property descriptor)
- comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner.onAppear (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner._seasonStateClazz (Runtime property descriptor)
- comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner.playAppearAnim (Runtime property descriptor)
- comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner.isEntryPointAvailable (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner.isMode (Runtime property descriptor)
- comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner.prepare (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner._modeController (Runtime property descriptor)
- comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner.bannerState (Runtime property descriptor)
- comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner.createToolTipContent (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner._selectorBattleType (Runtime property descriptor)
- comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner.timerValue (Runtime property descriptor)
- comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner.eventStartDate (Runtime property descriptor)
- comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner.onDisappear (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner._selectMode (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7CoreEventBanner._Comp7CoreEventBanner__onUpdate (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7LightEntryPointTooltip - **INHERITS** -> comp7_core.gui.impl.lobby.tooltips.entry_point_tooltip.Comp7CoreEntryPointTooltip (Runtime class __bases__)
- comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7LightEntryPointTooltip - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7LightEntryPointTooltip._seasonNameClazz (Runtime property descriptor)
- comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7LightEntryPointTooltip - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7LightEntryPointTooltip._modeController (Runtime property descriptor)
- comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7LightEntryPointTooltip - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.comp7_light_event_banner.Comp7LightEntryPointTooltip._seasonStateClazz (Runtime property descriptor)