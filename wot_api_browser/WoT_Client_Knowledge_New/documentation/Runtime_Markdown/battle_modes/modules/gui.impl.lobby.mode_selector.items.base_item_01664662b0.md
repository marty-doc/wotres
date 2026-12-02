# gui.impl.lobby.mode_selector.items.base_item

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/gui.impl.lobby.mode_selector.items.base_item
- **Objects:** 126
- **Updated:** 2026-12-02 11:12:39

## Objects

### gui.impl.lobby.mode_selector.items.base_item

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/mode_selector/items/base_item.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 39, 
  "attribute_names": [
    "ABCMeta", 
    "COLUMN_SETTINGS", 
    "DEFAULT_COLUMN", 
    "DEFAULT_MODE_SETTING", 
    "DEFAULT_PRIORITY", 
    "Event", 
    "GUI_SETTINGS", 
    "ILimitedUIController", 
    "LUI_RULES", 
    "ModeSelectorCardTypes", 
    "ModeSelectorItem", 
    "ModeSelectorLegacyItem", 
    "ModeSelectorNormalCardItem", 
    "ModeSelectorNormalCardModel", 
    "ModeSelectorRewardID", 
    "ModeSelectorRewardModel", 
    "R", 
    "SoftException", 
    "VIEW_ALIAS", 
    "WindowLayer", 
    "_INFO_PAGE_KEY_TEMPLATE", 
    "_rMode", 
    "abstractmethod", 
    "backport", 
    "dependency", 
    "formatSeasonLeftTime", 
    "getFormattedTimeLeft", 
    "getInfoPageKey", 
    "i18n", 
    "showBrowserOverlayView", 
    "time_formatters", 
    "time_utils", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.base_item.ABCMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_abc_invalidation_counter", 
    "_dump_registry", 
    "register"
  ], 
  "bases": [
    "__builtin__.type"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.base_item.ABCMeta._dump_registry

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.base_item.ABCMeta"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.mode_selector.items.base_item.ABCMeta.register

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, subclass)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.base_item.ABCMeta"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.base_item.DEFAULT_COLUMN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

2

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.base_item.DEFAULT_MODE_SETTING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

default

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.base_item.DEFAULT_PRIORITY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

-1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.base_item.GUI_SETTINGS

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_GuiSettings__settings", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "gui.GuiSettings.GuiSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.mode_selector.items.base_item.ILimitedUIController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "completeAllRules", 
    "completeAllRulesByTypes", 
    "completeRule", 
    "configVersion", 
    "isEnabled", 
    "isInited", 
    "isRuleCompleted", 
    "isUserSettingsMayShow", 
    "onConfigChanged", 
    "onStateChanged", 
    "onVersionUpdated", 
    "startObserve", 
    "startObserves", 
    "stopObserve", 
    "stopObserves", 
    "version"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.base_item.ILimitedUIController.completeAllRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.base_item.ILimitedUIController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.base_item.ILimitedUIController.completeAllRulesByTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleTypes)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.base_item.ILimitedUIController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.base_item.ILimitedUIController.completeRule

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.base_item.ILimitedUIController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.base_item.ILimitedUIController.configVersion

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.items.base_item.ILimitedUIController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.lobby.mode_selector.items.base_item.ILimitedUIController.isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.items.base_item.ILimitedUIController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.base_item.ILimitedUIController.isInited

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.items.base_item.ILimitedUIController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.base_item.ILimitedUIController.isRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.base_item.ILimitedUIController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.base_item.ILimitedUIController.isUserSettingsMayShow

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.items.base_item.ILimitedUIController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface, Resources and Configuration

### gui.impl.lobby.mode_selector.items.base_item.ILimitedUIController.startObserve

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleID, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.base_item.ILimitedUIController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.base_item.ILimitedUIController.startObserves

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleIDs, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.base_item.ILimitedUIController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.base_item.ILimitedUIController.stopObserve

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleID, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.base_item.ILimitedUIController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.base_item.ILimitedUIController.stopObserves

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ruleIDs, handler)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.base_item.ILimitedUIController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.base_item.ILimitedUIController.version

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.items.base_item.ILimitedUIController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.base_item.ModeSelectorCardTypes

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

### gui.impl.lobby.mode_selector.items.base_item.ModeSelectorCardTypes._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorCardTypes"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.base_item.ModeSelectorItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 39, 
  "attribute_names": [
    "_CARD_VISUAL_TYPE", 
    "_ModeSelectorItem__limitedUIController", 
    "_VIEW_MODEL", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getDisabledTooltipText", 
    "_getIsDisabled", 
    "_getIsNew", 
    "_getPositionByModeName", 
    "_initialized", 
    "_isInfoIconVisible", 
    "_isNewLabelVisible", 
    "_onDisposing", 
    "_onInitializing", 
    "_preferredColumn", 
    "_priority", 
    "_urlProcessing", 
    "_viewModel", 
    "checkHeaderNavigation", 
    "disabledTooltipText", 
    "dispose", 
    "getFactory", 
    "handleClick", 
    "handleInfoPageClick", 
    "initialize", 
    "isSelectable", 
    "isVisible", 
    "modeName", 
    "preferredColumn", 
    "priority", 
    "viewModel"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.base_item.ModeSelectorItem._getDisabledTooltipText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.mode_selector.items.base_item.ModeSelectorItem._getIsDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.base_item.ModeSelectorItem._getIsNew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.base_item.ModeSelectorItem._getPositionByModeName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.base_item.ModeSelectorItem._isInfoIconVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.base_item.ModeSelectorItem._isNewLabelVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.base_item.ModeSelectorItem._onDisposing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.base_item.ModeSelectorItem._onInitializing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.base_item.ModeSelectorItem._urlProcessing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, url)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Platform and System Integration

### gui.impl.lobby.mode_selector.items.base_item.ModeSelectorItem.checkHeaderNavigation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.base_item.ModeSelectorItem.disabledTooltipText

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.mode_selector.items.base_item.ModeSelectorItem.dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.base_item.ModeSelectorItem.getFactory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.base_item.ModeSelectorItem.handleClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.base_item.ModeSelectorItem.handleInfoPageClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.base_item.ModeSelectorItem.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.base_item.ModeSelectorItem.isSelectable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.base_item.ModeSelectorItem.isVisible

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.base_item.ModeSelectorItem.modeName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.base_item.ModeSelectorItem.preferredColumn

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.base_item.ModeSelectorItem.priority

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.base_item.ModeSelectorItem.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorItem"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.mode_selector.items.base_item.ModeSelectorLegacyItem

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

### gui.impl.lobby.mode_selector.items.base_item.ModeSelectorLegacyItem._getIsDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorLegacyItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.base_item.ModeSelectorLegacyItem._getIsNew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorLegacyItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.base_item.ModeSelectorLegacyItem._onInitializing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorLegacyItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.base_item.ModeSelectorLegacyItem.getFactory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorLegacyItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.base_item.ModeSelectorLegacyItem.isSelectable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorLegacyItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.base_item.ModeSelectorLegacyItem.isVisible

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorLegacyItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.base_item.ModeSelectorLegacyItem.modeName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorLegacyItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "_VIEW_MODEL", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addReward", 
    "_getModeStringsRoot", 
    "_isNeedToHideCard", 
    "_onDisposing", 
    "_onInitializing", 
    "_setModeDescription", 
    "_setModeTexts", 
    "_setResourcesFolderName", 
    "calendarTooltipText", 
    "getExtendedCalendarTooltip", 
    "hasExtendedCalendarTooltip", 
    "modeName", 
    "onCardChange", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorItem"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardItem._VIEW_MODEL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardItem"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardItem._addReward

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardItem._getModeStringsRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardItem._isNeedToHideCard

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardItem._onDisposing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardItem._onInitializing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardItem._setModeDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, modeStrings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardItem._setModeTexts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardItem._setResourcesFolderName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardItem"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardItem.calendarTooltipText

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardItem.getExtendedCalendarTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardItem.hasExtendedCalendarTooltip

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardItem.modeName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardItem.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardItem"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "_initialize", 
    "getBattlePassState", 
    "getConditions", 
    "getDescription", 
    "getEventName", 
    "getExternalPath", 
    "getName", 
    "getPerformanceType", 
    "getRewardList", 
    "getRewardListType", 
    "getStatusActive", 
    "getStatusNotActive", 
    "getTimeLeft", 
    "getWidgetType", 
    "performance", 
    "setBattlePassState", 
    "setConditions", 
    "setDescription", 
    "setEventName", 
    "setExternalPath", 
    "setName", 
    "setRewardList", 
    "setStatusActive", 
    "setStatusNotActive", 
    "setTimeLeft", 
    "widget"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.mode_selector.mode_selector_card_model.ModeSelectorCardModel"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardModel"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardModel.getBattlePassState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardModel"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardModel.getConditions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardModel"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardModel.getDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardModel"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardModel.getEventName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardModel"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardModel.getExternalPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardModel"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Localization and Text

### gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardModel.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardModel"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardModel.getPerformanceType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardModel"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardModel.getRewardList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardModel"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardModel.getRewardListType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardModel"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardModel.getStatusActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardModel"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardModel.getStatusNotActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardModel"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardModel.getTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardModel"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardModel.getWidgetType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardModel"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardModel.performance

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardModel"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardModel.setBattlePassState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardModel"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardModel.setConditions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardModel"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardModel.setDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardModel"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardModel.setEventName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardModel"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardModel.setExternalPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardModel"
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface, Localization and Text

### gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardModel.setName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardModel"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardModel.setRewardList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardModel"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardModel.setStatusActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardModel"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardModel.setStatusNotActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardModel"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardModel.setTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardModel"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardModel.widget

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardModel"
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.mode_selector.items.base_item.ModeSelectorRewardID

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

### gui.impl.lobby.mode_selector.items.base_item.ModeSelectorRewardID._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorRewardID"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.mode_selector.items.base_item.ModeSelectorRewardModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_initialize", 
    "getDescription", 
    "getIconName", 
    "getIsPremium", 
    "getName", 
    "getTooltipID", 
    "getVehicleLevel", 
    "getVehicleType", 
    "setDescription", 
    "setIconName", 
    "setIsPremium", 
    "setName", 
    "setTooltipID", 
    "setVehicleLevel", 
    "setVehicleType"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.mode_selector.items.base_item.ModeSelectorRewardModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorRewardModel"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.mode_selector.items.base_item.ModeSelectorRewardModel.getDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorRewardModel"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.mode_selector.items.base_item.ModeSelectorRewardModel.getIconName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorRewardModel"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.mode_selector.items.base_item.ModeSelectorRewardModel.getIsPremium

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorRewardModel"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Store and Purchases

### gui.impl.lobby.mode_selector.items.base_item.ModeSelectorRewardModel.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorRewardModel"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.mode_selector.items.base_item.ModeSelectorRewardModel.getTooltipID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorRewardModel"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.mode_selector.items.base_item.ModeSelectorRewardModel.getVehicleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorRewardModel"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.mode_selector.items.base_item.ModeSelectorRewardModel.getVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorRewardModel"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.mode_selector.items.base_item.ModeSelectorRewardModel.setDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorRewardModel"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.mode_selector.items.base_item.ModeSelectorRewardModel.setIconName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorRewardModel"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.mode_selector.items.base_item.ModeSelectorRewardModel.setIsPremium

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorRewardModel"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Store and Purchases

### gui.impl.lobby.mode_selector.items.base_item.ModeSelectorRewardModel.setName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorRewardModel"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.mode_selector.items.base_item.ModeSelectorRewardModel.setTooltipID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorRewardModel"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### gui.impl.lobby.mode_selector.items.base_item.ModeSelectorRewardModel.setVehicleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorRewardModel"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.mode_selector.items.base_item.ModeSelectorRewardModel.setVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorRewardModel"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Vehicles

### gui.impl.lobby.mode_selector.items.base_item.R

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

### gui.impl.lobby.mode_selector.items.base_item.SoftException

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [], 
  "bases": [
    "exceptions.Exception"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.impl.lobby.mode_selector.items.base_item.VIEW_ALIAS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 234, 
  "attribute_names": [
    "ACOUSTIC_POPOVER", 
    "ADVANCED_ACHIEVEMENTS_EARNING_VIEW", 
    "AMMUNITION_SETUP_VIEW", 
    "AWARD_WINDOW", 
    "AWARD_WINDOW_MODAL", 
    "BADGES_PAGE", 
    "BATTLEPASS_CAROUSEL_FILTER_POPOVER", 
    "BATTLE_ABILITY_SELECT_POPOVER", 
    "BATTLE_LOADING", 
    "BATTLE_PAGES", 
    "BATTLE_PASS", 
    "BATTLE_PASS_BADGES_DEMO", 
    "BATTLE_PASS_BROWSER", 
    "BATTLE_PASS_VEHICLE_PREVIEW", 
    "BATTLE_PASS_VIDEO_BROWSER", 
    "BATTLE_QUEUE", 
    "BATTLE_RESULTS", 
    "BATTLE_ROYALE_PAGE", 
    "BATTLE_STRONGHOLDS_QUEUE", 
    "BLUEPRINTS_EXCHANGE_VIEW", 
    "BOOSTERS_PANEL", 
    "BOOSTER_INFO_WINDOW", 
    "BOTS_MENU", 
    "BROWSER", 
    "BROWSER_LOBBY_TOP_SUB", 
    "BROWSER_OVERLAY", 
    "BROWSER_VIEW", 
    "BROWSER_WINDOW", 
    "BROWSER_WINDOW_MODAL", 
    "BUTTON_DIALOG", 
    "CALENDAR", 
    "CAMPAIGN_SELECTOR", 
    "CHALLENGES_INFO", 
    "CHECK_BOX_DIALOG", 
    "CLAN_NOTIFICATION_WINDOW", 
    "CLAN_SUPPLY_INFO_VIEW", 
    "CLASSIC_BATTLE_PAGE", 
    "COLLECTIONS_PAGE", 
    "COLOR_SETTING", 
    "COMP7_BATTLE_PAGE", 
    "COMP7_LIGHT_BATTLE_PAGE", 
    "CONFIGURABLE_VEHICLE_PREVIEW", 
    "CONFIRM_EXCHANGE_DIALOG", 
    "CONFIRM_EXCHANGE_DIALOG_MODAL", 
    "CONFIRM_MODULE_DIALOG", 
    "CREW_OPERATIONS_POPOVER", 
    "CUSTOMIZATION_ANCHOR_POPOVER", 
    "CUSTOMIZATION_BOTTOM_PANEL", 
    "CUSTOMIZATION_EDITED_KIT_POPOVER", 
    "CUSTOMIZATION_FILTER_POPOVER", 
    "CUSTOMIZATION_INSCRIPTION_CONTROLLER", 
    "CUSTOMIZATION_ITEMS_POPOVER", 
    "CUSTOMIZATION_KIT_POPOVER", 
    "CUSTOMIZATION_PROGRESSIVE_KIT_POPOVER", 
    "CUSTOMIZATION_PROPERTIES_SHEET", 
    "CUSTOMIZATION_STYLE_INFO", 
    "DEMONSTRATOR_WINDOW", 
    "DEV_BATTLE_PAGE", 
    "EPIC_BATTLE_PAGE", 
    "EPIC_RANDOM_PAGE", 
    "EULA", 
    "EULA_FULL", 
    "EVENT_BATTLE_PAGE", 
    "EVENT_LOADING", 
    "EXIT_FROM_RESEARCH", 
    "FEEDBACK_BATTLE_BORDER_MAP", 
    "FEEDBACK_BATTLE_EVENTS", 
    "FEEDBACK_DAMAGE_INDICATOR", 
    "FEEDBACK_DAMAGE_LOG", 
    "FEEDBACK_QUESTS_PROGRESS", 
    "FITTING_SELECT_POPOVER", 
    "FREE_X_P_INFO_WINDOW", 
    "GAMMA_WIZARD", 
    "GOODIE_INFO_WINDOW", 
    "GRINCH_BATTLE_PAGE", 
    "GRINCH_LOADING", 
    "GRINCH_SETTINGS_WINDOW", 
    "G_E_INSPECT_WINDOW", 
    "HANGAR_TANK_CAROUSEL_FILTER_POPOVER", 
    "HERO_VEHICLE_PREVIEW", 
    "HOLIDAY_OPS", 
    "HOLIDAY_OPS_GAMEBOARD", 
    "HOLIDAY_OPS_GAMEBOARD_INFO", 
    "HO_LOOT_BOXES_INFO_VIEW", 
    "HO_LOOT_BOXES_MAIN_VIEW", 
    "ICON_DIALOG", 
    "ICON_PRICE_DIALOG", 
    "IMAGE_VIEW", 
    "INGAME_DETAILS_HELP", 
    "INGAME_HELP", 
    "INGAME_MENU", 
    "LAST_STAND_BATTLE_PAGE", 
    "LEGACY_LOBBY_HANGAR", 
    "LEGAL_INFO_TOP_WINDOW", 
    "LEGAL_INFO_WINDOW", 
    "LOBBY_BARRACKS", 
    "LOBBY_CLAN_SUPPLY", 
    "LOBBY_CUSTOMIZATION", 
    "LOBBY_EVENT_BOARDS_AWARDGROUP", 
    "LOBBY_EVENT_BOARDS_MAINTENANCE", 
    "LOBBY_EVENT_BOARDS_PAGINATION", 
    "LOBBY_EVENT_BOARDS_TABLE", 
    "LOBBY_FOOTER_OVERLAPPING", 
    "LOBBY_HANGAR", 
    "LOBBY_HEADER", 
    "LOBBY_HEADER_OVERLAPPING", 
    "LOBBY_MENU", 
    "LOBBY_MISSIONS", 
    "LOBBY_MISSION_DETAILS", 
    "LOBBY_PERSONAL_MISSIONS", 
    "LOBBY_PERSONAL_MISSION_DETAILS", 
    "LOBBY_PROFILE", 
    "LOBBY_STORAGE", 
    "LOBBY_STORE", 
    "LOBBY_STRONGHOLD", 
    "LOBBY_TECHTREE", 
    "LOBBY_TOURNAMENTS", 
    "LOBBY_VEHICLE_MARKER_VIEW", 
    "LOGIN_QUEUE", 
    "LOOT_BOXES_AUTO_OPEN_VIEW", 
    "LOOT_BOXES_INFO_VIEW", 
    "LOOT_BOXES_INTRO_BROWSER_VIEW", 
    "LOOT_BOXES_MAIN_VIEW", 
    "LS_BATTLE_RESULTS", 
    "LS_OVERLAY_WEB_STORE", 
    "MANUAL_BROWSER_VIEW", 
    "MANUAL_CHAPTER_VIEW", 
    "MAPBOX_INFO_OVERLAY", 
    "MAPS_TRAINING_BATTLE_RESULTS", 
    "MAPS_TRAINING_PAGE", 
    "MARATHON_VEHICLE_PREVIEW", 
    "MINIMAP_GRID", 
    "MINIMAP_LOBBY", 
    "MINIMAP_ON_BATTLE_LOADING", 
    "MISSION_AWARD_WINDOW", 
    "MODULE_INFO_WINDOW", 
    "NOTIFICATIONS_LIST", 
    "NOTIFICATION_VIEWER", 
    "OFFER_GIFT_VEHICLE_PREVIEW", 
    "OFFER_GIFT_VIEW", 
    "ONBOARDING_BATTLE_PAGE", 
    "ONBOARDING_SETTINGS_WINDOW", 
    "OPT_DEVICES_SELECT_POPOVER", 
    "OVERLAY_WEB_STORE", 
    "PACK_ITEM_POPOVER", 
    "PERSONAL_MISSIONS_3", 
    "PERSONAL_MISSIONS_BROWSER_VIEW", 
    "PERSONAL_MISSIONS_PAGE", 
    "PET_EVENT", 
    "PET_EVENT_FULLSCREEN", 
    "PET_STORAGE", 
    "PM_CONFIRMATION_DIALOG", 
    "POST_BATTLE_RESULTS", 
    "PROFILE_ACHIEVEMENTS_PAGE", 
    "PROFILE_ACHIEVEMENTS_WINDOW", 
    "PROFILE_AWARDS", 
    "PROFILE_COLLECTIONS_PAGE", 
    "PROFILE_FORMATIONS_PAGE", 
    "PROFILE_HOF", 
    "PROFILE_PRESTIGE_EMBLEM_WIDGET", 
    "PROFILE_PRESTIGE_WIDGET", 
    "PROFILE_STATISTICS", 
    "PROFILE_SUMMARY_PAGE", 
    "PROFILE_SUMMARY_WINDOW", 
    "PROFILE_TAB_NAVIGATOR", 
    "PROFILE_TECHNIQUE_PAGE", 
    "PROFILE_TECHNIQUE_WINDOW", 
    "PROFILE_TOTAL_PAGE", 
    "PROFILE_WINDOW", 
    "PROGRESSIVE_ITEMS_BROWSER_VIEW", 
    "PROMO_PREMIUM_IGR_WINDOW", 
    "QUESTS_CONTROL", 
    "QUESTS_SEASON_AWARDS_WINDOW", 
    "RANDOM_BATTLE_HUD", 
    "RANKED_BATTLE_PAGE", 
    "RECRUIT_PARAMS", 
    "REFERRAL_PROGRAM_WINDOW", 
    "RENTAL_VEHICLE_PREVIEW", 
    "REPORT_BUG", 
    "RESERVE_SELECT_POPOVER", 
    "RESOURCE_WELL_BROWSER_VIEW", 
    "RESOURCE_WELL_COMPLETED_PROGRESSION", 
    "RESOURCE_WELL_PROGRESSION", 
    "RESOURCE_WELL_VEHICLE_PREVIEW", 
    "RSS_NEWS_FEED", 
    "SERVERS_STATS", 
    "SETTINGS_WINDOW", 
    "SHOWCASE_STYLE_BUYING_PREVIEW", 
    "SIMPLE_DIALOG", 
    "SQUAD_TYPE_SELECT_POPOVER", 
    "STORAGE_BLUEPRINTS_FILTER_POPOVER", 
    "STORAGE_VEHICLES_FILTER_POPOVER", 
    "STORAGE_VEHICLE_SELECTOR_POPOVER", 
    "STORY_MODE_BATTLE_PAGE", 
    "STORY_MODE_BATTLE_RESULTS", 
    "STORY_MODE_INTRO_VIDEO_WINDOW", 
    "STORY_MODE_OUTRO_VIDEO_WINDOW", 
    "STORY_MODE_WEB_VIEW_TRANSPARENT", 
    "STRONGHOLD_ADS", 
    "STRONGHOLD_BATTLE_PAGE", 
    "STYLE_BUYING_PREVIEW", 
    "STYLE_PREVIEW", 
    "STYLE_PROGRESSION_PREVIEW", 
    "SWITCH_MODE_PANEL", 
    "SWITCH_PERIPHERY_WINDOW", 
    "SWITCH_PERIPHERY_WINDOW_MODAL", 
    "SYSTEM_MESSAGE_DIALOG", 
    "TANK_CAROUSEL_FILTER_POPOVER", 
    "TELECOM_RENTAL_VIEW", 
    "TEST_WINDOW", 
    "TICKER", 
    "TRADEIN_POPOVER", 
    "TRADE_IN_VEHICLE_PREVIEW", 
    "UI_LOGGER_TEST_DIALOG", 
    "UNBOUND_INJECT_WINDOW", 
    "USER_MISSIONS_HUB_CONTAINER", 
    "USE_FREEW_AWARD_SHEET_DIALOG", 
    "VEHICLES_FILTER_POPOVER", 
    "VEHICLE_BUY_WINDOW", 
    "VEHICLE_COMPARE", 
    "VEHICLE_COMPARE_MAIN_CONFIGURATOR", 
    "VEHICLE_HUB", 
    "VEHICLE_INFO_WINDOW", 
    "VEHICLE_PREVIEW", 
    "VEHICLE_RESTORE_WINDOW", 
    "VEHICLE_SELL_DIALOG", 
    "VEH_POST_PROGRESSION", 
    "VEH_POST_PROGRESSION_CMP", 
    "WEB_VIEW_TRANSPARENT", 
    "WIKI_VIEW", 
    "WINBACK_BATTLE_PAGE", 
    "WOT_PLUS_INFO_VIEW"
  ], 
  "bases": [
    "gui.Scaleform.framework.COMMON_VIEW_ALIAS"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.mode_selector.items.base_item.WindowLayer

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

**Additional Topics:** User Interface, Equipment and Consumables

### gui.impl.lobby.mode_selector.items.base_item._INFO_PAGE_KEY_TEMPLATE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

infoPage%s

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.base_item._rMode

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

### gui.impl.lobby.mode_selector.items.base_item.abstractmethod

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (funcobj)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.base_item.formatSeasonLeftTime

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (currentSeason)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.base_item.getFormattedTimeLeft

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (seconds)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.base_item.getInfoPageKey

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (modeName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.impl.lobby.mode_selector.items.base_item.showBrowserOverlayView

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables

## Relationships

- gui.impl.lobby.mode_selector.items.base_item - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.mode_selector.items.base_item.ILimitedUIController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.mode_selector.items.base_item.ILimitedUIController - **DECLARES_PROPERTY** -> gui.impl.lobby.mode_selector.items.base_item.ILimitedUIController.isInited (Runtime property descriptor)
- gui.impl.lobby.mode_selector.items.base_item.ILimitedUIController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.base_item.ILimitedUIController.isRuleCompleted (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.base_item.ILimitedUIController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.base_item.ILimitedUIController.stopObserves (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.base_item.ILimitedUIController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.base_item.ILimitedUIController.completeRule (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.base_item.ILimitedUIController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.base_item.ILimitedUIController.completeAllRules (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.base_item.ILimitedUIController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.base_item.ILimitedUIController.completeAllRulesByTypes (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.base_item.ILimitedUIController - **DECLARES_PROPERTY** -> gui.impl.lobby.mode_selector.items.base_item.ILimitedUIController.isEnabled (Runtime property descriptor)
- gui.impl.lobby.mode_selector.items.base_item.ILimitedUIController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.base_item.ILimitedUIController.startObserves (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.base_item.ILimitedUIController - **DECLARES_PROPERTY** -> gui.impl.lobby.mode_selector.items.base_item.ILimitedUIController.version (Runtime property descriptor)
- gui.impl.lobby.mode_selector.items.base_item.ILimitedUIController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.base_item.ILimitedUIController.stopObserve (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.base_item.ILimitedUIController - **DECLARES_PROPERTY** -> gui.impl.lobby.mode_selector.items.base_item.ILimitedUIController.configVersion (Runtime property descriptor)
- gui.impl.lobby.mode_selector.items.base_item.ILimitedUIController - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.base_item.ILimitedUIController.startObserve (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.base_item.ILimitedUIController - **DECLARES_PROPERTY** -> gui.impl.lobby.mode_selector.items.base_item.ILimitedUIController.isUserSettingsMayShow (Runtime property descriptor)
- gui.impl.lobby.mode_selector.items.base_item - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- gui.impl.lobby.mode_selector.items.base_item - **IMPORTS** -> helpers.i18n (Runtime module namespace reference)
- gui.impl.lobby.mode_selector.items.base_item - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.mode_selector.items.base_item.VIEW_ALIAS - **INHERITS** -> gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- gui.impl.lobby.mode_selector.items.base_item.ModeSelectorItem - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.mode_selector.items.base_item.ModeSelectorItem - **DECLARES_PROPERTY** -> gui.impl.lobby.mode_selector.items.base_item.ModeSelectorItem.modeName (Runtime property descriptor)
- gui.impl.lobby.mode_selector.items.base_item.ModeSelectorItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.base_item.ModeSelectorItem._getIsNew (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.base_item.ModeSelectorItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.base_item.ModeSelectorItem.handleClick (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.base_item.ModeSelectorItem - **DECLARES_PROPERTY** -> gui.impl.lobby.mode_selector.items.base_item.ModeSelectorItem.viewModel (Runtime property descriptor)
- gui.impl.lobby.mode_selector.items.base_item.ModeSelectorItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.base_item.ModeSelectorItem.handleInfoPageClick (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.base_item.ModeSelectorItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.base_item.ModeSelectorItem._getIsDisabled (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.base_item.ModeSelectorItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.base_item.ModeSelectorItem._getPositionByModeName (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.base_item.ModeSelectorItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.base_item.ModeSelectorItem._onDisposing (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.base_item.ModeSelectorItem - **DECLARES_PROPERTY** -> gui.impl.lobby.mode_selector.items.base_item.ModeSelectorItem.isSelectable (Runtime property descriptor)
- gui.impl.lobby.mode_selector.items.base_item.ModeSelectorItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.base_item.ModeSelectorItem._isInfoIconVisible (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.base_item.ModeSelectorItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.base_item.ModeSelectorItem._onInitializing (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.base_item.ModeSelectorItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.base_item.ModeSelectorItem.initialize (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.base_item.ModeSelectorItem - **DECLARES_PROPERTY** -> gui.impl.lobby.mode_selector.items.base_item.ModeSelectorItem.disabledTooltipText (Runtime property descriptor)
- gui.impl.lobby.mode_selector.items.base_item.ModeSelectorItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.base_item.ModeSelectorItem._urlProcessing (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.base_item.ModeSelectorItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.base_item.ModeSelectorItem.getFactory (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.base_item.ModeSelectorItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.base_item.ModeSelectorItem._isNewLabelVisible (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.base_item.ModeSelectorItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.base_item.ModeSelectorItem._getDisabledTooltipText (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.base_item.ModeSelectorItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.base_item.ModeSelectorItem.checkHeaderNavigation (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.base_item.ModeSelectorItem - **DECLARES_PROPERTY** -> gui.impl.lobby.mode_selector.items.base_item.ModeSelectorItem.priority (Runtime property descriptor)
- gui.impl.lobby.mode_selector.items.base_item.ModeSelectorItem - **DECLARES_PROPERTY** -> gui.impl.lobby.mode_selector.items.base_item.ModeSelectorItem.preferredColumn (Runtime property descriptor)
- gui.impl.lobby.mode_selector.items.base_item.ModeSelectorItem - **DECLARES_PROPERTY** -> gui.impl.lobby.mode_selector.items.base_item.ModeSelectorItem.isVisible (Runtime property descriptor)
- gui.impl.lobby.mode_selector.items.base_item.ModeSelectorItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.base_item.ModeSelectorItem.dispose (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.base_item.ModeSelectorRewardID - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.mode_selector.items.base_item.ModeSelectorRewardID - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.base_item.ModeSelectorRewardID._member_type_ (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.base_item.ModeSelectorRewardModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.mode_selector.items.base_item.ModeSelectorRewardModel - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.base_item.ModeSelectorRewardModel.getVehicleLevel (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.base_item.ModeSelectorRewardModel - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.base_item.ModeSelectorRewardModel.setIconName (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.base_item.ModeSelectorRewardModel - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.base_item.ModeSelectorRewardModel.setName (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.base_item.ModeSelectorRewardModel - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.base_item.ModeSelectorRewardModel.getDescription (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.base_item.ModeSelectorRewardModel - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.base_item.ModeSelectorRewardModel.getIconName (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.base_item.ModeSelectorRewardModel - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.base_item.ModeSelectorRewardModel.getIsPremium (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.base_item.ModeSelectorRewardModel - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.base_item.ModeSelectorRewardModel.setVehicleLevel (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.base_item.ModeSelectorRewardModel - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.base_item.ModeSelectorRewardModel.setDescription (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.base_item.ModeSelectorRewardModel - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.base_item.ModeSelectorRewardModel.getTooltipID (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.base_item.ModeSelectorRewardModel - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.base_item.ModeSelectorRewardModel.setVehicleType (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.base_item.ModeSelectorRewardModel - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.base_item.ModeSelectorRewardModel.setIsPremium (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.base_item.ModeSelectorRewardModel - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.base_item.ModeSelectorRewardModel.getName (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.base_item.ModeSelectorRewardModel - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.base_item.ModeSelectorRewardModel.getVehicleType (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.base_item.ModeSelectorRewardModel - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.base_item.ModeSelectorRewardModel._initialize (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.base_item.ModeSelectorRewardModel - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.base_item.ModeSelectorRewardModel.setTooltipID (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardItem - **INHERITS** -> gui.impl.lobby.mode_selector.items.base_item.ModeSelectorItem (Runtime class __bases__)
- gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardItem - **DECLARES_PROPERTY** -> gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardItem.modeName (Runtime property descriptor)
- gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardItem - **DECLARES_PROPERTY** -> gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardItem.calendarTooltipText (Runtime property descriptor)
- gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardItem - **DECLARES_PROPERTY** -> gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardItem.viewModel (Runtime property descriptor)
- gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardItem - **DECLARES_PROPERTY** -> gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardItem.hasExtendedCalendarTooltip (Runtime property descriptor)
- gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardItem._setModeTexts (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardItem._setResourcesFolderName (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardItem._onDisposing (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardItem._onInitializing (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardItem._VIEW_MODEL (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardItem._addReward (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardItem._getModeStringsRoot (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardItem._setModeDescription (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardItem.getExtendedCalendarTooltip (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardItem._isNeedToHideCard (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.base_item.ModeSelectorCardTypes - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.mode_selector.items.base_item.ModeSelectorCardTypes - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.base_item.ModeSelectorCardTypes._initialize (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.base_item.WindowLayer - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.mode_selector.items.base_item.ModeSelectorLegacyItem - **INHERITS** -> gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardItem (Runtime class __bases__)
- gui.impl.lobby.mode_selector.items.base_item.ModeSelectorLegacyItem - **DECLARES_PROPERTY** -> gui.impl.lobby.mode_selector.items.base_item.ModeSelectorLegacyItem.modeName (Runtime property descriptor)
- gui.impl.lobby.mode_selector.items.base_item.ModeSelectorLegacyItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.base_item.ModeSelectorLegacyItem.getFactory (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.base_item.ModeSelectorLegacyItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.base_item.ModeSelectorLegacyItem._getIsNew (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.base_item.ModeSelectorLegacyItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.base_item.ModeSelectorLegacyItem._onInitializing (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.base_item.ModeSelectorLegacyItem - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.base_item.ModeSelectorLegacyItem._getIsDisabled (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.base_item.ModeSelectorLegacyItem - **DECLARES_PROPERTY** -> gui.impl.lobby.mode_selector.items.base_item.ModeSelectorLegacyItem.isSelectable (Runtime property descriptor)
- gui.impl.lobby.mode_selector.items.base_item.ModeSelectorLegacyItem - **DECLARES_PROPERTY** -> gui.impl.lobby.mode_selector.items.base_item.ModeSelectorLegacyItem.isVisible (Runtime property descriptor)
- gui.impl.lobby.mode_selector.items.base_item.ABCMeta - **INHERITS** -> __builtin__.type (Runtime class __bases__)
- gui.impl.lobby.mode_selector.items.base_item.ABCMeta - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.base_item.ABCMeta._dump_registry (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.base_item.ABCMeta - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.base_item.ABCMeta.register (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.base_item - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.mode_selector.items.base_item.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- gui.impl.lobby.mode_selector.items.base_item - **EXPOSES_RUNTIME_INSTANCE** -> gui.GuiSettings.GuiSettings (Instance found in module global namespace)
- gui.impl.lobby.mode_selector.items.base_item - **IMPORTS** -> gui.shared.formatters.time_formatters (Runtime module namespace reference)
- gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardModel - **INHERITS** -> gui.impl.gen.view_models.views.lobby.mode_selector.mode_selector_card_model.ModeSelectorCardModel (Runtime class __bases__)
- gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardModel - **DECLARES_PROPERTY** -> gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardModel.widget (Runtime property descriptor)
- gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardModel - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardModel.setName (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardModel - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardModel.getRewardListType (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardModel - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardModel.getExternalPath (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardModel - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardModel.getDescription (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardModel - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardModel.setStatusActive (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardModel - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardModel.setEventName (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardModel - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardModel.getEventName (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardModel - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardModel.setStatusNotActive (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardModel - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardModel.getBattlePassState (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardModel - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardModel.setConditions (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardModel - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardModel.getRewardList (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardModel - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardModel.setDescription (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardModel - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardModel.getTimeLeft (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardModel - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardModel.getStatusNotActive (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardModel - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardModel.getWidgetType (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardModel - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardModel.setTimeLeft (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardModel - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardModel.setRewardList (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardModel - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardModel.getName (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardModel - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardModel.getStatusActive (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardModel - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardModel.setBattlePassState (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardModel - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardModel.getConditions (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardModel - **DECLARES_PROPERTY** -> gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardModel.performance (Runtime property descriptor)
- gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardModel - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardModel.getPerformanceType (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardModel - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardModel._initialize (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardModel - **DECLARES_METHOD** -> gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardModel.setExternalPath (Runtime class dictionary)
- gui.impl.lobby.mode_selector.items.base_item - **IMPORTS** -> Event (Runtime module namespace reference)