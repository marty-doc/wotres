# gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item
- **Objects:** 57
- **Updated:** 2026-12-02 11:12:40

## Objects

### gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/mode_selector/items/mapbox_mode_selector_item.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "IMapboxController", 
    "MapboxModeSelectorItem", 
    "ModeSelectorCardTypes", 
    "ModeSelectorLegacyItem", 
    "ModeSelectorRewardID", 
    "PerformanceRiskEnum", 
    "R", 
    "backport", 
    "dependency", 
    "formatSeasonLeftTime", 
    "isLowPreset", 
    "setBattlePassState", 
    "showMapboxIntro", 
    "time_utils", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "addProgressionListener", 
    "addVisitedMap", 
    "forceUpdateProgressData", 
    "getAlertBlock", 
    "getModeSettings", 
    "getPrevBattlesPlayed", 
    "getProgressionData", 
    "getProgressionRestartTime", 
    "getUnseenItemsCount", 
    "handleSurveyCompleted", 
    "isActive", 
    "isEnabled", 
    "isMapVisited", 
    "isMapboxMode", 
    "isMapboxPrbActive", 
    "onMapboxSurveyCompleted", 
    "onMapboxSurveyShown", 
    "onPrimeTimeStatusUpdated", 
    "removeProgressionListener", 
    "selectMapboxBattle", 
    "setPrevBattlesPlayed", 
    "showMapboxInfoPage", 
    "showSurvey", 
    "surveyManager"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController.addProgressionListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController.addVisitedMap

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mapName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController.forceUpdateProgressData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController.getAlertBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController.getModeSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController.getPrevBattlesPlayed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController.getProgressionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController.getProgressionRestartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController.getUnseenItemsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController.handleSurveyCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, surveyData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController.isMapVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mapName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController.isMapboxMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController.isMapboxPrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController.removeProgressionListener

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, listener)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController.selectMapboxBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController.setPrevBattlesPlayed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, numBattles)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController.showMapboxInfoPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController.showSurvey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mapName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController.surveyManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.MapboxModeSelectorItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "_CARD_VISUAL_TYPE", 
    "_MapboxModeSelectorItem__fillViewModel", 
    "_MapboxModeSelectorItem__getCurrentSeasonDate", 
    "_MapboxModeSelectorItem__getDate", 
    "_MapboxModeSelectorItem__getNotActiveStatus", 
    "_MapboxModeSelectorItem__mapboxCtrl", 
    "_MapboxModeSelectorItem__onPrimeTimeStatusUpdate", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getIsDisabled", 
    "_isInfoIconVisible", 
    "_isNeedToHideCard", 
    "_onDisposing", 
    "_onInitializing", 
    "calendarTooltipText", 
    "handleClick", 
    "handleInfoPageClick", 
    "isSelectable"
  ], 
  "bases": [
    "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorLegacyItem"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.MapboxModeSelectorItem._MapboxModeSelectorItem__fillViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.MapboxModeSelectorItem"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.MapboxModeSelectorItem._MapboxModeSelectorItem__getCurrentSeasonDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.MapboxModeSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.MapboxModeSelectorItem._MapboxModeSelectorItem__getDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, date)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.MapboxModeSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.MapboxModeSelectorItem._MapboxModeSelectorItem__getNotActiveStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.MapboxModeSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.MapboxModeSelectorItem._MapboxModeSelectorItem__onPrimeTimeStatusUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.MapboxModeSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.MapboxModeSelectorItem._getIsDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.MapboxModeSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.MapboxModeSelectorItem._isInfoIconVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.MapboxModeSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.MapboxModeSelectorItem._isNeedToHideCard

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.MapboxModeSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.MapboxModeSelectorItem._onDisposing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.MapboxModeSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.MapboxModeSelectorItem._onInitializing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.MapboxModeSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.MapboxModeSelectorItem.calendarTooltipText

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.MapboxModeSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.MapboxModeSelectorItem.handleClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.MapboxModeSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.MapboxModeSelectorItem.handleInfoPageClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.MapboxModeSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.MapboxModeSelectorItem.isSelectable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.MapboxModeSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.ModeSelectorCardTypes

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "DEFAULT", 
    "EPIC_BATTLE", 
    "FUN_RANDOM", 
    "MAPBOX", 
    "RANDOM", 
    "RANKED", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.ModeSelectorCardTypes._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.ModeSelectorCardTypes"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.ModeSelectorLegacyItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getIsDisabled", 
    "_getIsNew", 
    "_legacySelectorItem", 
    "_onInitializing", 
    "getFactory", 
    "isSelectable", 
    "isVisible", 
    "modeName"
  ], 
  "bases": [
    "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardItem"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.ModeSelectorLegacyItem._getIsDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.ModeSelectorLegacyItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.ModeSelectorLegacyItem._getIsNew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.ModeSelectorLegacyItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.ModeSelectorLegacyItem._onInitializing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.ModeSelectorLegacyItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.ModeSelectorLegacyItem.getFactory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.ModeSelectorLegacyItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.ModeSelectorLegacyItem.isSelectable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.ModeSelectorLegacyItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.ModeSelectorLegacyItem.isVisible

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.ModeSelectorLegacyItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.ModeSelectorLegacyItem.modeName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.ModeSelectorLegacyItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.ModeSelectorRewardID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "ATTACHMENT", 
    "BONES", 
    "BOUNTY_EQUIPMENT", 
    "CREDITS", 
    "CREW", 
    "EXPERIENCE", 
    "EXPERIMENTAL_EQUIPMENT", 
    "IMPROVED_EQUIPMENT", 
    "LOOT_BOXES", 
    "OTHER", 
    "PROGRESSION_STYLE", 
    "RANDOM", 
    "STYLE", 
    "VEHICLE", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.ModeSelectorRewardID._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.ModeSelectorRewardID"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.PerformanceRiskEnum

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "HIGHRISK", 
    "LOWRISK", 
    "MEDIUMRISK", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.PerformanceRiskEnum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.PerformanceRiskEnum"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.formatSeasonLeftTime

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (currentSeason)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.isLowPreset

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.setBattlePassState

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (itemVM)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.showMapboxIntro

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (closeCallback=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

## Relationships

- gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.MapboxModeSelectorItem - **INHERITS** -> gui.impl.lobby.mode_selector.items.base_item.ModeSelectorLegacyItem (Runtime class __bases__)
- gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.MapboxModeSelectorItem - **DECLARES_PROPERTY** -> gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.MapboxModeSelectorItem.calendarTooltipText (Runtime property descriptor)
- gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.MapboxModeSelectorItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.MapboxModeSelectorItem.handleClick (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.MapboxModeSelectorItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.MapboxModeSelectorItem._MapboxModeSelectorItem__getNotActiveStatus (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.MapboxModeSelectorItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.MapboxModeSelectorItem.handleInfoPageClick (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.MapboxModeSelectorItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.MapboxModeSelectorItem._getIsDisabled (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.MapboxModeSelectorItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.MapboxModeSelectorItem._onDisposing (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.MapboxModeSelectorItem - **DECLARES_PROPERTY** -> gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.MapboxModeSelectorItem.isSelectable (Runtime property descriptor)
- gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.MapboxModeSelectorItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.MapboxModeSelectorItem._MapboxModeSelectorItem__onPrimeTimeStatusUpdate (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.MapboxModeSelectorItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.MapboxModeSelectorItem._MapboxModeSelectorItem__getDate (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.MapboxModeSelectorItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.MapboxModeSelectorItem._onInitializing (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.MapboxModeSelectorItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.MapboxModeSelectorItem._isInfoIconVisible (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.MapboxModeSelectorItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.MapboxModeSelectorItem._MapboxModeSelectorItem__fillViewModel (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.MapboxModeSelectorItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.MapboxModeSelectorItem._MapboxModeSelectorItem__getCurrentSeasonDate (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.MapboxModeSelectorItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.MapboxModeSelectorItem._isNeedToHideCard (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController.isMapboxMode (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController.isMapboxPrbActive (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController.setPrevBattlesPlayed (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController.addProgressionListener (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController.handleSurveyCompleted (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController.addVisitedMap (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController.getProgressionData (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController.getUnseenItemsCount (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController.getProgressionRestartTime (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController.getAlertBlock (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController.showMapboxInfoPage (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController.isEnabled (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController.getPrevBattlesPlayed (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController.isMapVisited (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController.selectMapboxBattle (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController.isActive (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController.forceUpdateProgressData (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController.getModeSettings (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController.showSurvey (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController.removeProgressionListener (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController - **DECLARES_PROPERTY** -> gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.IMapboxController.surveyManager (Runtime property descriptor)
- gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.ModeSelectorCardTypes - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.ModeSelectorCardTypes - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.ModeSelectorCardTypes._initialize (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.PerformanceRiskEnum - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.PerformanceRiskEnum - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.PerformanceRiskEnum._member_type_ (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.ModeSelectorLegacyItem - **INHERITS** -> gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardItem (Runtime class __bases__)
- gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.ModeSelectorLegacyItem - **DECLARES_PROPERTY** -> gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.ModeSelectorLegacyItem.modeName (Runtime property descriptor)
- gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.ModeSelectorLegacyItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.ModeSelectorLegacyItem.getFactory (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.ModeSelectorLegacyItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.ModeSelectorLegacyItem._getIsNew (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.ModeSelectorLegacyItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.ModeSelectorLegacyItem._onInitializing (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.ModeSelectorLegacyItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.ModeSelectorLegacyItem._getIsDisabled (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.ModeSelectorLegacyItem - **DECLARES_PROPERTY** -> gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.ModeSelectorLegacyItem.isSelectable (Runtime property descriptor)
- gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.ModeSelectorLegacyItem - **DECLARES_PROPERTY** -> gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.ModeSelectorLegacyItem.isVisible (Runtime property descriptor)
- gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.ModeSelectorRewardID - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.ModeSelectorRewardID - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.mapbox_mode_selector_item.ModeSelectorRewardID._member_type_ (Runtime class dictionary)