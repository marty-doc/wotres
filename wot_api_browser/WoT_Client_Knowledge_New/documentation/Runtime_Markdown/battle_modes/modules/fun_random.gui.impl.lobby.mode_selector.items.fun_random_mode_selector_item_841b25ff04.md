# fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Modes and Scenarios
- **Identifier:** REPL://module/fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item
- **Objects:** 98
- **Updated:** 2026-12-02 10:59:46

## Objects

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

fun_random/scripts/client/fun_random/gui/impl/lobby/mode_selector/items/fun_random_mode_selector_item.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 35, 
  "attribute_names": [
    "FunAssetPacksMixin", 
    "FunProgressionWatcher", 
    "FunRandomProgressionStatus", 
    "FunRandomSelectorItem", 
    "FunSubModesState", 
    "FunSubModesWatcher", 
    "LootBoxTokensBonus", 
    "ModeSelectorCardTypes", 
    "ModeSelectorFunRandomModel", 
    "ModeSelectorLegacyItem", 
    "ModeSelectorRewardID", 
    "ModeSelectorTooltipsConstants", 
    "R", 
    "SimpleFunProgressionStatus", 
    "_PROGRESSION_STATUS_MAP", 
    "absolute_import", 
    "avoidSubModesStates", 
    "backport", 
    "createSelectorHelper", 
    "defineProgressionStatus", 
    "g_clientUpdateManager", 
    "getFormattedTimeLeft", 
    "hasActiveProgression", 
    "hasAnySubMode", 
    "hasMultipleSubModes", 
    "math_utils", 
    "packPerformanceAlertInfo", 
    "time_utils", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunAssetPacksMixin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_funRandomCtrl", 
    "getModeAssetsConfiguration", 
    "getModeAssetsPointer", 
    "getModeDetailedUserName", 
    "getModeIconsResRoot", 
    "getModeLocalsResRoot", 
    "getModeNameKwargs", 
    "getModeUserName", 
    "getPrebattleConditionIcon"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunAssetPacksMixin.getModeAssetsConfiguration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunAssetPacksMixin"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables, User Interface, XML and Game Configuration

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunAssetPacksMixin.getModeAssetsPointer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunAssetPacksMixin"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunAssetPacksMixin.getModeDetailedUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunAssetPacksMixin"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunAssetPacksMixin.getModeIconsResRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunAssetPacksMixin"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunAssetPacksMixin.getModeLocalsResRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunAssetPacksMixin"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunAssetPacksMixin.getModeNameKwargs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunAssetPacksMixin"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunAssetPacksMixin.getModeUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunAssetPacksMixin"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunAssetPacksMixin.getPrebattleConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunAssetPacksMixin"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunProgressionWatcher

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_funRandomCtrl", 
    "getActiveProgression", 
    "showActiveProgressionPage", 
    "startProgressionListening", 
    "stopProgressionListening"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunProgressionWatcher.getActiveProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunProgressionWatcher"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunProgressionWatcher.showActiveProgressionPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (progressionWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunProgressionWatcher"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunProgressionWatcher.startProgressionListening

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunProgressionWatcher"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunProgressionWatcher.stopProgressionListening

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunProgressionWatcher"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomProgressionStatus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "ACTIVE_FINAL", 
    "ACTIVE_INFINITE_FINAL", 
    "ACTIVE_INFINITE_RESETTABLE", 
    "ACTIVE_RESETTABLE", 
    "COMPLETED_FINAL", 
    "COMPLETED_RESETTABLE", 
    "DISABLED", 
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

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomProgressionStatus._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomProgressionStatus"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 37, 
  "attribute_names": [
    "_CARD_VISUAL_TYPE", 
    "_FunRandomSelectorItem__addListeners", 
    "_FunRandomSelectorItem__fillCardModel", 
    "_FunRandomSelectorItem__fillProgression", 
    "_FunRandomSelectorItem__fillProgressionReward", 
    "_FunRandomSelectorItem__getStatusText", 
    "_FunRandomSelectorItem__getTimeLeftText", 
    "_FunRandomSelectorItem__invalidateAll", 
    "_FunRandomSelectorItem__invalidateNewLabel", 
    "_FunRandomSelectorItem__invalidateProgression", 
    "_FunRandomSelectorItem__invalidateProgressionTimer", 
    "_FunRandomSelectorItem__invalidateRewards", 
    "_FunRandomSelectorItem__invalidateSubModesTimer", 
    "_FunRandomSelectorItem__reloadModeHelper", 
    "_FunRandomSelectorItem__removeListeners", 
    "_FunRandomSelectorItem__subModesHelper", 
    "_VIEW_MODEL", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getModeStringsRoot", 
    "_isInfoIconVisible", 
    "_isNewLabelVisible", 
    "_onDisposing", 
    "_onInitializing", 
    "checkHeaderNavigation", 
    "handleInfoPageClick", 
    "setDisabledProgression", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.mode_selector.items.base_item.ModeSelectorLegacyItem", 
    "fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin", 
    "fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher", 
    "fun_random.gui.feature.util.fun_mixins.FunProgressionWatcher"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem._FunRandomSelectorItem__addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem._FunRandomSelectorItem__fillCardModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (subModesWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem._FunRandomSelectorItem__fillProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (progressionWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem._FunRandomSelectorItem__fillProgressionReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (progressionWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem"
}

**Additional Topics:** Progression and Economy, Equipment and Consumables, User Interface

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem._FunRandomSelectorItem__getStatusText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem._FunRandomSelectorItem__getTimeLeftText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Localization and Text

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem._FunRandomSelectorItem__invalidateAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (subModesWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Security and Validation

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem._FunRandomSelectorItem__invalidateNewLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Security and Validation

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem._FunRandomSelectorItem__invalidateProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (progressionWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Security and Validation

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem._FunRandomSelectorItem__invalidateProgressionTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (progressionWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Security and Validation

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem._FunRandomSelectorItem__invalidateRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewards)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Security and Validation

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem._FunRandomSelectorItem__invalidateSubModesTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (subModesWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Security and Validation, Timers and Scheduling

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem._FunRandomSelectorItem__reloadModeHelper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem._FunRandomSelectorItem__removeListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem._VIEW_MODEL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem"
}

**Additional Topics:** User Interface, Equipment and Consumables

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem._getModeStringsRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem._isInfoIconVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (subModesWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem._isNewLabelVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem._onDisposing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem._onInitializing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem.checkHeaderNavigation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (subModesWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem.handleInfoPageClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem.setDisabledProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem"
}

**Additional Topics:** User Interface, Equipment and Consumables

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunSubModesState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "AFTER_SEASON", 
    "AVAILABLE", 
    "BEFORE_SEASON", 
    "BEFORE_STATES", 
    "BETWEEN_SEASONS", 
    "FROZEN", 
    "HIDDEN_ENTRY_STATES", 
    "HIDDEN_SELECTOR_STATES", 
    "INNER_STATES", 
    "NOT_AVAILABLE", 
    "NOT_AVAILABLE_END", 
    "SINGLE_FROZEN", 
    "UNDEFINED"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunSubModesWatcher

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_funRandomCtrl", 
    "getBattleSubMode", 
    "getDesiredSubMode", 
    "getSubMode", 
    "getSubModes", 
    "getSubModesStatus", 
    "selectFunRandomBattle", 
    "showCommonInfoPage", 
    "showSubModeInfoPage", 
    "showSubModesInfoPage", 
    "startSubSelectionListening", 
    "startSubSettingsListening", 
    "startSubStatusListening", 
    "stopSubSelectionListening", 
    "stopSubSettingsListening", 
    "stopSubStatusListening"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunSubModesWatcher.getBattleSubMode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunSubModesWatcher"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunSubModesWatcher.getDesiredSubMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunSubModesWatcher"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunSubModesWatcher.getSubMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, subModeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunSubModesWatcher"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunSubModesWatcher.getSubModes

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunSubModesWatcher"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunSubModesWatcher.getSubModesStatus

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunSubModesWatcher"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunSubModesWatcher.selectFunRandomBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunSubModesWatcher"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, User Interface

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunSubModesWatcher.showCommonInfoPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (subModesWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunSubModesWatcher"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunSubModesWatcher.showSubModeInfoPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (subModesWatcher, subModeID, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunSubModesWatcher"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunSubModesWatcher.showSubModesInfoPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (subModesWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunSubModesWatcher"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunSubModesWatcher.startSubSelectionListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, method)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunSubModesWatcher"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunSubModesWatcher.startSubSettingsListening

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunSubModesWatcher"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunSubModesWatcher.startSubStatusListening

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunSubModesWatcher"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunSubModesWatcher.stopSubSelectionListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, method)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunSubModesWatcher"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunSubModesWatcher.stopSubSettingsListening

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunSubModesWatcher"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunSubModesWatcher.stopSubStatusListening

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunSubModesWatcher"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.LootBoxTokensBonus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "format", 
    "formattedList", 
    "getBox", 
    "getIconBySize", 
    "getTooltip", 
    "isShowInGUI", 
    "itemsCache", 
    "lootBoxID", 
    "lootBoxSystem", 
    "tokenID"
  ], 
  "bases": [
    "gui.server_events.bonuses.TokensBonus"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.LootBoxTokensBonus.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.LootBoxTokensBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.LootBoxTokensBonus.formattedList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.LootBoxTokensBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.LootBoxTokensBonus.getBox

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.LootBoxTokensBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.LootBoxTokensBonus.getIconBySize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.LootBoxTokensBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.LootBoxTokensBonus.getTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.LootBoxTokensBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.LootBoxTokensBonus.isShowInGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.LootBoxTokensBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.LootBoxTokensBonus.lootBoxID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.LootBoxTokensBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.LootBoxTokensBonus.tokenID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.LootBoxTokensBonus"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.ModeSelectorCardTypes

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

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.ModeSelectorCardTypes._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.ModeSelectorCardTypes"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.ModeSelectorFunRandomModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getWidgetType", 
    "widget"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.mode_selector.mode_selector_normal_card_model.ModeSelectorNormalCardModel"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.ModeSelectorFunRandomModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.ModeSelectorFunRandomModel"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.ModeSelectorFunRandomModel.getWidgetType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.ModeSelectorFunRandomModel"
}

**Additional Topics:** User Interface, Equipment and Consumables

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.ModeSelectorFunRandomModel.widget

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.ModeSelectorFunRandomModel"
}

**Additional Topics:** User Interface, Equipment and Consumables

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.ModeSelectorLegacyItem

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

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.ModeSelectorLegacyItem._getIsDisabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.ModeSelectorLegacyItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.ModeSelectorLegacyItem._getIsNew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.ModeSelectorLegacyItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.ModeSelectorLegacyItem._onInitializing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.ModeSelectorLegacyItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.ModeSelectorLegacyItem.getFactory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.ModeSelectorLegacyItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.ModeSelectorLegacyItem.isSelectable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.ModeSelectorLegacyItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.ModeSelectorLegacyItem.isVisible

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.ModeSelectorLegacyItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.ModeSelectorLegacyItem.modeName

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.ModeSelectorLegacyItem"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.ModeSelectorRewardID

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

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.ModeSelectorRewardID._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.ModeSelectorRewardID"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.ModeSelectorTooltipsConstants

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "CALENDAR_TOOLTIP", 
    "COMP7_CALENDAR_DAY_EXTENDED_INFO", 
    "COMP7_LIGHT_CALENDAR_DAY_EXTENDED_INFO", 
    "DISABLED_TOOLTIP", 
    "EPIC_BATTLE_CALENDAR_TOOLTIP", 
    "EPIC_BATTLE_WIDGET_INFO", 
    "FUN_RANDOM_CALENDAR_TOOLTIP", 
    "FUN_RANDOM_REWARDS", 
    "MAPBOX_CALENDAR_TOOLTIP", 
    "NOT_SUITABLE_VEHICLES_TOOLTIP", 
    "RANDOM_BP_PAUSED_TOOLTIP", 
    "RANKED_BATTLES_BONUS_TOOLTIP", 
    "RANKED_BATTLES_EFFICIENCY_TOOLTIP", 
    "RANKED_BATTLES_LEAGUE_TOOLTIP", 
    "RANKED_BATTLES_POSITION_TOOLTIP", 
    "RANKED_BATTLES_RANK_TOOLTIP", 
    "RANKED_CALENDAR_DAY_INFO_TOOLTIP", 
    "RANKED_STEP_TOOLTIP", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.ModeSelectorTooltipsConstants._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.ModeSelectorTooltipsConstants"
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.R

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

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.SimpleFunProgressionStatus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "ACTIVE", 
    "DISABLED", 
    "RESETTABLE", 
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

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.SimpleFunProgressionStatus._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.SimpleFunProgressionStatus"
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.avoidSubModesStates

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (states=(), defReturn=, abortAction=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.createSelectorHelper

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (subModes)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.defineProgressionStatus

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (progression)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.g_clientUpdateManager

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_ClientUpdateManager__handlers", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_ClientUpdateManager__removedHandlers", 
      "type": "__builtin__.set"
    }
  ], 
  "class": "gui.ClientUpdateManager._ClientUpdateManager"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, User Interface

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.getFormattedTimeLeft

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (seconds)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.hasActiveProgression

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (defReturn=, abortAction=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.hasAnySubMode

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (defReturn=, abortAction=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.hasMultipleSubModes

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (defReturn=, abortAction=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.packPerformanceAlertInfo

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface

## Relationships

- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem - **INHERITS** -> gui.impl.lobby.mode_selector.items.base_item.ModeSelectorLegacyItem (Runtime class __bases__)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem - **INHERITS** -> fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin (Runtime class __bases__)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem - **INHERITS** -> fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher (Runtime class __bases__)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem - **INHERITS** -> fun_random.gui.feature.util.fun_mixins.FunProgressionWatcher (Runtime class __bases__)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem.setDisabledProgression (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem._FunRandomSelectorItem__invalidateProgression (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem.checkHeaderNavigation (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem.viewModel (Runtime property descriptor)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem.handleInfoPageClick (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem._VIEW_MODEL (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem._FunRandomSelectorItem__invalidateSubModesTimer (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem._FunRandomSelectorItem__getTimeLeftText (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem._isInfoIconVisible (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem._FunRandomSelectorItem__fillProgressionReward (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem._FunRandomSelectorItem__invalidateProgressionTimer (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem._FunRandomSelectorItem__fillCardModel (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem._FunRandomSelectorItem__removeListeners (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem._onInitializing (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem._isNewLabelVisible (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem._FunRandomSelectorItem__invalidateNewLabel (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem._FunRandomSelectorItem__addListeners (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem._getModeStringsRoot (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem._onDisposing (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem._FunRandomSelectorItem__reloadModeHelper (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem._FunRandomSelectorItem__fillProgression (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem._FunRandomSelectorItem__getStatusText (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem._FunRandomSelectorItem__invalidateAll (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomSelectorItem._FunRandomSelectorItem__invalidateRewards (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item - **IMPORTS** -> typing (Runtime module namespace reference)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunProgressionWatcher - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunProgressionWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunProgressionWatcher.stopProgressionListening (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunProgressionWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunProgressionWatcher.showActiveProgressionPage (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunProgressionWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunProgressionWatcher.startProgressionListening (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunProgressionWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunProgressionWatcher.getActiveProgression (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunAssetPacksMixin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunAssetPacksMixin.getModeAssetsPointer (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunAssetPacksMixin.getModeUserName (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunAssetPacksMixin.getModeLocalsResRoot (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunAssetPacksMixin.getPrebattleConditionIcon (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunAssetPacksMixin.getModeNameKwargs (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunAssetPacksMixin.getModeAssetsConfiguration (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunAssetPacksMixin.getModeDetailedUserName (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunAssetPacksMixin.getModeIconsResRoot (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.SimpleFunProgressionStatus - **INHERITS** -> enum.Enum (Runtime class __bases__)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.SimpleFunProgressionStatus - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.SimpleFunProgressionStatus._member_type_ (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.ModeSelectorRewardID - **INHERITS** -> enum.Enum (Runtime class __bases__)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.ModeSelectorRewardID - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.ModeSelectorRewardID._member_type_ (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunSubModesWatcher - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunSubModesWatcher.showSubModeInfoPage (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunSubModesWatcher.getBattleSubMode (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunSubModesWatcher.getSubModes (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunSubModesWatcher.showSubModesInfoPage (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunSubModesWatcher.startSubSettingsListening (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunSubModesWatcher.stopSubSettingsListening (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunSubModesWatcher.startSubSelectionListening (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunSubModesWatcher.getSubMode (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunSubModesWatcher.showCommonInfoPage (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunSubModesWatcher.selectFunRandomBattle (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunSubModesWatcher.stopSubSelectionListening (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunSubModesWatcher.getSubModesStatus (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunSubModesWatcher.startSubStatusListening (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunSubModesWatcher.getDesiredSubMode (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunSubModesWatcher.stopSubStatusListening (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.LootBoxTokensBonus - **INHERITS** -> gui.server_events.bonuses.TokensBonus (Runtime class __bases__)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.LootBoxTokensBonus - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.LootBoxTokensBonus.tokenID (Runtime property descriptor)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.LootBoxTokensBonus - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.LootBoxTokensBonus.formattedList (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.LootBoxTokensBonus - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.LootBoxTokensBonus.getTooltip (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.LootBoxTokensBonus - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.LootBoxTokensBonus.format (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.LootBoxTokensBonus - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.LootBoxTokensBonus.lootBoxID (Runtime property descriptor)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.LootBoxTokensBonus - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.LootBoxTokensBonus.isShowInGUI (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.LootBoxTokensBonus - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.LootBoxTokensBonus.getBox (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.LootBoxTokensBonus - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.LootBoxTokensBonus.getIconBySize (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.ModeSelectorFunRandomModel - **INHERITS** -> gui.impl.gen.view_models.views.lobby.mode_selector.mode_selector_normal_card_model.ModeSelectorNormalCardModel (Runtime class __bases__)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.ModeSelectorFunRandomModel - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.ModeSelectorFunRandomModel.widget (Runtime property descriptor)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.ModeSelectorFunRandomModel - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.ModeSelectorFunRandomModel.getWidgetType (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.ModeSelectorFunRandomModel - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.ModeSelectorFunRandomModel._initialize (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.ModeSelectorCardTypes - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.ModeSelectorCardTypes - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.ModeSelectorCardTypes._initialize (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.ModeSelectorLegacyItem - **INHERITS** -> gui.impl.lobby.mode_selector.items.base_item.ModeSelectorNormalCardItem (Runtime class __bases__)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.ModeSelectorLegacyItem - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.ModeSelectorLegacyItem.modeName (Runtime property descriptor)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.ModeSelectorLegacyItem - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.ModeSelectorLegacyItem.getFactory (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.ModeSelectorLegacyItem - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.ModeSelectorLegacyItem._getIsNew (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.ModeSelectorLegacyItem - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.ModeSelectorLegacyItem._onInitializing (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.ModeSelectorLegacyItem - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.ModeSelectorLegacyItem._getIsDisabled (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.ModeSelectorLegacyItem - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.ModeSelectorLegacyItem.isSelectable (Runtime property descriptor)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.ModeSelectorLegacyItem - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.ModeSelectorLegacyItem.isVisible (Runtime property descriptor)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item - **IMPORTS** -> math_utils (Runtime module namespace reference)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.ModeSelectorTooltipsConstants - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.ModeSelectorTooltipsConstants - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.ModeSelectorTooltipsConstants._initialize (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item - **EXPOSES_RUNTIME_INSTANCE** -> gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunSubModesState - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomProgressionStatus - **INHERITS** -> enum.Enum (Runtime class __bases__)
- fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomProgressionStatus - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.items.fun_random_mode_selector_item.FunRandomProgressionStatus._member_type_ (Runtime class dictionary)