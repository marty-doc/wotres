# comp7.gui.impl.lobby.comp7_event_banner

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/comp7.gui.impl.lobby.comp7_event_banner
- **Objects:** 103
- **Updated:** 2026-12-02 10:58:15

## Objects

### comp7.gui.impl.lobby.comp7_event_banner

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7/scripts/client/comp7/gui/impl/lobby/comp7_event_banner.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "COMP7_BANNER_FIRST_APPEARANCE_TIMESTAMP", 
    "COMP7_ENTRY_POINT_ALIAS", 
    "Comp7CoreEventBanner", 
    "Comp7EntryPointTooltip", 
    "Comp7EventBanner", 
    "Comp7SeasonState", 
    "IComp7Controller", 
    "SELECTOR_BATTLE_TYPES", 
    "absolute_import", 
    "dependency", 
    "selectComp7", 
    "weakref"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### comp7.gui.impl.lobby.comp7_event_banner.COMP7_BANNER_FIRST_APPEARANCE_TIMESTAMP

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

comp7BannerFirstAppearanceTimestamp

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Vehicle Customization, Events and Handlers, User Interface

### comp7.gui.impl.lobby.comp7_event_banner.COMP7_ENTRY_POINT_ALIAS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

Comp7EntryPoint

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Events and Handlers, User Interface

### comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner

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

### comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner._Comp7CoreEventBanner__onUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner._accountSettingsTimestampFlag

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner._modeController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Events and Handlers, User Interface

### comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner._seasonStateClazz

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner._selectMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner"
}

**Additional Topics:** Battle Modes and Scenarios, Events and Handlers, User Interface

### comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner._selectorBattleType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner"
}

**Additional Topics:** Battle Logic, Events and Handlers, User Interface

### comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner._vehicleLevel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner.bannerState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner.eventEndDate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner.eventStartDate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner.isEntryPointAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (modeCtrl=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner.isMode

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner"
}

**Additional Topics:** Battle Modes and Scenarios, Events and Handlers, User Interface

### comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner.onAppear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner.onClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner.onDisappear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner.playAppearAnim

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner.timerValue

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner"
}

**Additional Topics:** Events and Handlers, User Interface, Timers and Scheduling

### comp7.gui.impl.lobby.comp7_event_banner.Comp7EntryPointTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_Comp7EntryPointTooltip__comp7Controller", 
    "_Comp7EntryPointTooltip__onConfigChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_modeController", 
    "_seasonNameClazz", 
    "_seasonStateClazz"
  ], 
  "bases": [
    "comp7_core.gui.impl.lobby.tooltips.entry_point_tooltip.Comp7CoreEntryPointTooltip"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### comp7.gui.impl.lobby.comp7_event_banner.Comp7EntryPointTooltip._Comp7EntryPointTooltip__onConfigChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.Comp7EntryPointTooltip"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration

### comp7.gui.impl.lobby.comp7_event_banner.Comp7EntryPointTooltip._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.Comp7EntryPointTooltip"
}

**Additional Topics:** Events and Handlers, User Interface

### comp7.gui.impl.lobby.comp7_event_banner.Comp7EntryPointTooltip._modeController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.Comp7EntryPointTooltip"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Events and Handlers, User Interface

### comp7.gui.impl.lobby.comp7_event_banner.Comp7EntryPointTooltip._seasonNameClazz

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.Comp7EntryPointTooltip"
}

**Additional Topics:** Events and Handlers, User Interface

### comp7.gui.impl.lobby.comp7_event_banner.Comp7EntryPointTooltip._seasonStateClazz

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.Comp7EntryPointTooltip"
}

**Additional Topics:** Events and Handlers, User Interface

### comp7.gui.impl.lobby.comp7_event_banner.Comp7EventBanner

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "NAME", 
    "_Comp7EventBanner__comp7Controller", 
    "_accountSettingsTimestampFlag", 
    "_modeController", 
    "_seasonStateClazz", 
    "_selectMode", 
    "_selectorBattleType", 
    "borderColor", 
    "createToolTipContent", 
    "isEntryPointAvailable"
  ], 
  "bases": [
    "comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### comp7.gui.impl.lobby.comp7_event_banner.Comp7EventBanner._accountSettingsTimestampFlag

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.Comp7EventBanner"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, XML and Game Configuration

### comp7.gui.impl.lobby.comp7_event_banner.Comp7EventBanner._modeController

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.Comp7EventBanner"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Events and Handlers, User Interface

### comp7.gui.impl.lobby.comp7_event_banner.Comp7EventBanner._seasonStateClazz

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.Comp7EventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### comp7.gui.impl.lobby.comp7_event_banner.Comp7EventBanner._selectMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.Comp7EventBanner"
}

**Additional Topics:** Battle Modes and Scenarios, Events and Handlers, User Interface

### comp7.gui.impl.lobby.comp7_event_banner.Comp7EventBanner._selectorBattleType

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.Comp7EventBanner"
}

**Additional Topics:** Battle Logic, Events and Handlers, User Interface

### comp7.gui.impl.lobby.comp7_event_banner.Comp7EventBanner.borderColor

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.Comp7EventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### comp7.gui.impl.lobby.comp7_event_banner.Comp7EventBanner.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.Comp7EventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### comp7.gui.impl.lobby.comp7_event_banner.Comp7EventBanner.isEntryPointAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.Comp7EventBanner"
}

**Additional Topics:** Events and Handlers, User Interface

### comp7.gui.impl.lobby.comp7_event_banner.Comp7SeasonState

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

### comp7.gui.impl.lobby.comp7_event_banner.Comp7SeasonState._member_type_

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
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.Comp7SeasonState"
}

**Additional Topics:** Events and Handlers, User Interface, Localization and Text

### comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 75, 
  "attribute_names": [
    "activityPoints", 
    "banDuration", 
    "bans", 
    "battleModifiers", 
    "getActualSeasonNumber", 
    "getCurrentSeason", 
    "getEquipmentStartLevel", 
    "getMaxAvailableSeasonPoints", 
    "getMaxRankNumberForSeason", 
    "getPlatoonMaxRankRestriction", 
    "getPlatoonRankRestriction", 
    "getPoiEquipmentOverrides", 
    "getPreannouncedSeason", 
    "getRanksConfig", 
    "getRatingForSeason", 
    "getReceivedSeasonPoints", 
    "getRoleEquipment", 
    "getRoleEquipmentKey", 
    "getRoleEquipmentOverrides", 
    "getStatsSeasonsKeys", 
    "getViewData", 
    "getYearlyRewards", 
    "hasActiveSeason", 
    "hasEnoughReadyToFightVehicles", 
    "hasPlayableVehicle", 
    "hasSuitableVehicles", 
    "isAvailable", 
    "isBanned", 
    "isBattleModifiersAvailable", 
    "isElite", 
    "isEliteForSeason", 
    "isEnabled", 
    "isFrozen", 
    "isInPreannounceState", 
    "isModePrbActive", 
    "isOffline", 
    "isQualificationActive", 
    "isQualificationCalculationRating", 
    "isQualificationPassedInSeason", 
    "isQualificationResultsProcessing", 
    "isQualificationSquadAllowed", 
    "isSuitableVehicle", 
    "isSuperSquadEnabled", 
    "isTrainingEnabled", 
    "isVehicleBanEnabled", 
    "leaderboard", 
    "onBanUpdated", 
    "onComp7RanksConfigChanged", 
    "onComp7RewardsConfigChanged", 
    "onEntitlementsUpdateFailed", 
    "onEntitlementsUpdated", 
    "onModeConfigChanged", 
    "onNewMaxRank", 
    "onOfflineStatusUpdated", 
    "onQualificationBattlesUpdated", 
    "onQualificationStateUpdated", 
    "onRankUpdated", 
    "onSeasonPointsUpdated", 
    "onStatusTick", 
    "onStatusUpdated", 
    "preannounceSeasonId", 
    "progression", 
    "qualificationBattlesNumber", 
    "qualificationBattlesStatuses", 
    "qualificationState", 
    "rating", 
    "remainingOfferTokensNotifications", 
    "subModes", 
    "tryToShowSeasonStatistics", 
    "updateEntitlementsCache", 
    "vehicleCopiesInfo", 
    "vehicleIsAvailableForBuy", 
    "vehicleIsAvailableForRestore"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.activityPoints

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.banDuration

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.bans

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.battleModifiers

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller"
}

**Additional Topics:** Battle Logic, Entities and Components, Events and Handlers, User Interface

### comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.getActualSeasonNumber

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.getCurrentSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.getEquipmentStartLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.getMaxAvailableSeasonPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.getMaxRankNumberForSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.getPlatoonMaxRankRestriction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.getPlatoonRankRestriction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.getPoiEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, poiName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.getPreannouncedSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.getRanksConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Resources and Configuration

### comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.getRatingForSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.getReceivedSeasonPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.getRoleEquipment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.getRoleEquipmentKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.getRoleEquipmentOverrides

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, roleName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.getStatsSeasonsKeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.getViewData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewAlias)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller"
}

**Additional Topics:** User Interface, Entities and Components, Events and Handlers

### comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.getYearlyRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Progression and Economy

### comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.hasActiveSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.hasEnoughReadyToFightVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Vehicles

### comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.hasPlayableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Vehicles

### comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Vehicles

### comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.isBanned

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.isBattleModifiersAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller"
}

**Additional Topics:** Battle Logic, Entities and Components, Events and Handlers, User Interface

### comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.isElite

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.isEliteForSeason

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.isFrozen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.isInPreannounceState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.isModePrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Events and Handlers, User Interface

### comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.isOffline

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.isQualificationActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Events and Handlers, User Interface

### comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.isQualificationCalculationRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Events and Handlers, User Interface

### comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.isQualificationPassedInSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seasonNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Events and Handlers, User Interface

### comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.isQualificationResultsProcessing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Events and Handlers, User Interface

### comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.isQualificationSquadAllowed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Events and Handlers, User Interface

### comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.isSuitableVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Vehicles

### comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.isSuperSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.isTrainingEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Events and Handlers, User Interface

### comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.isVehicleBanEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Vehicles

### comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.leaderboard

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.preannounceSeasonId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.progression

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Progression and Economy

### comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.qualificationBattlesNumber

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Events and Handlers

### comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.qualificationBattlesStatuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Events and Handlers

### comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.qualificationState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller"
}

**Additional Topics:** Crew and Skills, Entities and Components, Events and Handlers, User Interface

### comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.rating

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.remainingOfferTokensNotifications

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Social Features and Communication

### comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.subModes

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller"
}

**Additional Topics:** Battle Modes and Scenarios, Entities and Components, Events and Handlers, User Interface

### comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.tryToShowSeasonStatistics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Events and Handlers, User Interface

### comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.updateEntitlementsCache

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface

### comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.vehicleCopiesInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Vehicles

### comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.vehicleIsAvailableForBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Vehicles

### comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.vehicleIsAvailableForRestore

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller"
}

**Additional Topics:** Entities and Components, Events and Handlers, User Interface, Store and Purchases

### comp7.gui.impl.lobby.comp7_event_banner.SELECTOR_BATTLE_TYPES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "COMP7", 
    "_const_type", 
    "_extra_attrs"
  ], 
  "bases": [
    "gui.prb_control.settings.SELECTOR_BATTLE_TYPES", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Battle Logic, Events and Handlers, User Interface

### comp7.gui.impl.lobby.comp7_event_banner.SELECTOR_BATTLE_TYPES._const_type

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.comp7_event_banner.SELECTOR_BATTLE_TYPES"
}

**Additional Topics:** Battle Logic, Events and Handlers, User Interface

### comp7.gui.impl.lobby.comp7_event_banner.selectComp7

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface

## Relationships

- comp7.gui.impl.lobby.comp7_event_banner.Comp7EntryPointTooltip - **INHERITS** -> comp7_core.gui.impl.lobby.tooltips.entry_point_tooltip.Comp7CoreEntryPointTooltip (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_event_banner.Comp7EntryPointTooltip - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_event_banner.Comp7EntryPointTooltip._seasonNameClazz (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_event_banner.Comp7EntryPointTooltip - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_event_banner.Comp7EntryPointTooltip._Comp7EntryPointTooltip__onConfigChanged (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_event_banner.Comp7EntryPointTooltip - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_event_banner.Comp7EntryPointTooltip._getEvents (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_event_banner.Comp7EntryPointTooltip - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_event_banner.Comp7EntryPointTooltip._modeController (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_event_banner.Comp7EntryPointTooltip - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_event_banner.Comp7EntryPointTooltip._seasonStateClazz (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_event_banner.SELECTOR_BATTLE_TYPES - **INHERITS** -> gui.prb_control.settings.SELECTOR_BATTLE_TYPES (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_event_banner.SELECTOR_BATTLE_TYPES - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_event_banner.SELECTOR_BATTLE_TYPES - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_event_banner.SELECTOR_BATTLE_TYPES._const_type (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_event_banner - **IMPORTS** -> weakref (Runtime module namespace reference)
- comp7.gui.impl.lobby.comp7_event_banner - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- comp7.gui.impl.lobby.comp7_event_banner.Comp7EventBanner - **INHERITS** -> comp7_core.gui.impl.lobby.event_banner.Comp7CoreEventBanner (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_event_banner.Comp7EventBanner - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_event_banner.Comp7EventBanner.borderColor (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_event_banner.Comp7EventBanner - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_event_banner.Comp7EventBanner._modeController (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_event_banner.Comp7EventBanner - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_event_banner.Comp7EventBanner.createToolTipContent (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_event_banner.Comp7EventBanner - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_event_banner.Comp7EventBanner._accountSettingsTimestampFlag (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_event_banner.Comp7EventBanner - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_event_banner.Comp7EventBanner._selectorBattleType (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_event_banner.Comp7EventBanner - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_event_banner.Comp7EventBanner._seasonStateClazz (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_event_banner.Comp7EventBanner - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_event_banner.Comp7EventBanner._selectMode (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_event_banner.Comp7EventBanner - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_event_banner.Comp7EventBanner.isEntryPointAvailable (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner - **INHERITS** -> gui.impl.lobby.user_missions.hangar_widget.event_banners.standard_event_banner.StandardEventBanner (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner._vehicleLevel (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner._accountSettingsTimestampFlag (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner.onClick (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner.eventEndDate (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner.onAppear (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner._seasonStateClazz (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner.playAppearAnim (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner.isEntryPointAvailable (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner.isMode (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner.prepare (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner._modeController (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner.bannerState (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner.createToolTipContent (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner._selectorBattleType (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner.timerValue (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner.eventStartDate (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner.onDisappear (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner._selectMode (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_event_banner.Comp7CoreEventBanner._Comp7CoreEventBanner__onUpdate (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_event_banner.Comp7SeasonState - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_event_banner.Comp7SeasonState - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_event_banner.Comp7SeasonState._member_type_ (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.subModes (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.isVehicleBanEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.rating (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.isQualificationActive (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.getRatingForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.isEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.getRoleEquipmentKey (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.vehicleIsAvailableForBuy (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.getStatsSeasonsKeys (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.getMaxRankNumberForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.bans (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.isInPreannounceState (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.isQualificationSquadAllowed (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.getPreannouncedSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.isElite (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.isQualificationResultsProcessing (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.qualificationState (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.isEliteForSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.getYearlyRewards (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.getPlatoonMaxRankRestriction (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.getEquipmentStartLevel (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.progression (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.isModePrbActive (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.leaderboard (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.isBattleModifiersAvailable (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.qualificationBattlesStatuses (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.getCurrentSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.updateEntitlementsCache (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.preannounceSeasonId (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.isSuperSquadEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.getPoiEquipmentOverrides (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.isTrainingEnabled (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.getReceivedSeasonPoints (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.qualificationBattlesNumber (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.getActualSeasonNumber (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.getRoleEquipmentOverrides (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.isOffline (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.getViewData (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.isFrozen (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.getMaxAvailableSeasonPoints (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.getRoleEquipment (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.banDuration (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.activityPoints (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.hasEnoughReadyToFightVehicles (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.isQualificationCalculationRating (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.battleModifiers (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.isQualificationPassedInSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.getPlatoonRankRestriction (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.vehicleIsAvailableForRestore (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.vehicleCopiesInfo (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.remainingOfferTokensNotifications (Runtime property descriptor)
- comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.tryToShowSeasonStatistics (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.isSuitableVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.hasActiveSeason (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.hasSuitableVehicles (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.getRanksConfig (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.hasPlayableVehicle (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller - **DECLARES_METHOD** -> comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.isAvailable (Runtime class dictionary)
- comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.comp7_event_banner.IComp7Controller.isBanned (Runtime property descriptor)