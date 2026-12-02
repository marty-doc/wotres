# fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view
- **Objects:** 199
- **Updated:** 2026-12-02 10:59:45

## Objects

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

fun_random/scripts/client/fun_random/gui/impl/lobby/mode_selector/fun_sub_selector_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 58, 
  "attribute_names": [
    "CardState", 
    "ClientDomain", 
    "DEFAULT_ASSETS_PACK", 
    "FunAssetPacksMixin", 
    "FunModeSubSelectorView", 
    "FunProgressionWatcher", 
    "FunRandomDomainTooltipView", 
    "FunRandomLootBoxTooltipView", 
    "FunRandomProgressionTooltipView", 
    "FunRandomSubSelectorCardModel", 
    "FunRandomSubSelectorModel", 
    "FunSubModesState", 
    "FunSubModesStatus", 
    "FunSubModesWatcher", 
    "ILobbyContext", 
    "ModeSelectorTooltipsConstants", 
    "ModeSubSelectorEvent", 
    "NearestAdditionalRewardsTooltip", 
    "R", 
    "UNKNOWN_EVENT_ID", 
    "ViewFlags", 
    "ViewImpl", 
    "ViewSettings", 
    "ViewStatus", 
    "_SUB_MODE_CARD_STATE_MAP", 
    "absolute_import", 
    "adisp_process", 
    "avoidSubModesStates", 
    "backport", 
    "createBackportTooltipDecorator", 
    "createSimpleIconTooltip", 
    "defineProgressionStatus", 
    "dependency", 
    "events", 
    "findFirst", 
    "g_eventBus", 
    "g_eventDispatcher", 
    "getConditionText", 
    "getFormattedTimeLeft", 
    "hasActiveProgression", 
    "hasMultipleSubModes", 
    "makeTooltip", 
    "packAdditionalRewards", 
    "packInfiniteProgressionConditions", 
    "packInfiniteProgressionStage", 
    "packInfiniteProgressionState", 
    "packPerformanceAlertInfo", 
    "packProgressionActiveStage", 
    "packProgressionConditions", 
    "packProgressionState", 
    "time_utils", 
    "typing"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.CardState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "ACTIVE", 
    "DISABLED", 
    "FINISHED", 
    "NOT_STARTED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.CardState._member_type_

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
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.CardState"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ClientDomain

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "ACCURACY", 
    "ALL", 
    "ARMOR_PIERCING", 
    "BATTLE_PARAMS", 
    "CONCEALMENT", 
    "DAMAGE_DEALING", 
    "MOBILITY", 
    "RANDOMIZATION", 
    "SUSTAINING", 
    "UNDEFINED", 
    "VISIBILITY", 
    "VITALITY"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.DEFAULT_ASSETS_PACK

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

undefined

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunAssetPacksMixin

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunAssetPacksMixin.getModeAssetsConfiguration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunAssetPacksMixin"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Equipment and Consumables, XML and Game Configuration

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunAssetPacksMixin.getModeAssetsPointer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunAssetPacksMixin"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunAssetPacksMixin.getModeDetailedUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunAssetPacksMixin"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunAssetPacksMixin.getModeIconsResRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunAssetPacksMixin"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunAssetPacksMixin.getModeLocalsResRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunAssetPacksMixin"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunAssetPacksMixin.getModeNameKwargs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunAssetPacksMixin"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunAssetPacksMixin.getModeUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunAssetPacksMixin"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunAssetPacksMixin.getPrebattleConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunAssetPacksMixin"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunModeSubSelectorView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 37, 
  "attribute_names": [
    "_FunModeSubSelectorView__addListeners", 
    "_FunModeSubSelectorView__createCardModel", 
    "_FunModeSubSelectorView__fillProgression", 
    "_FunModeSubSelectorView__getSubModeByEvent", 
    "_FunModeSubSelectorView__getSubModeEndDelta", 
    "_FunModeSubSelectorView__getSubModeStartDelta", 
    "_FunModeSubSelectorView__invalidate", 
    "_FunModeSubSelectorView__invalidateAll", 
    "_FunModeSubSelectorView__invalidateProgression", 
    "_FunModeSubSelectorView__invalidateProgressionTimer", 
    "_FunModeSubSelectorView__invalidateSubModesCards", 
    "_FunModeSubSelectorView__invalidateSubModesTimer", 
    "_FunModeSubSelectorView__lobbyContext", 
    "_FunModeSubSelectorView__onSelectSubMode", 
    "_FunModeSubSelectorView__onShowSubInfoPage", 
    "_FunModeSubSelectorView__removeListeners", 
    "_FunModeSubSelectorView__toggleSelectorClickProcessing", 
    "_FunModeSubSelectorView__tooltips", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_onLoading", 
    "abortSelection", 
    "createToolTip", 
    "createToolTipContent", 
    "getTooltipData", 
    "setDisabledProgression", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl", 
    "fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin", 
    "fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher", 
    "fun_random.gui.feature.util.fun_mixins.FunProgressionWatcher"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunModeSubSelectorView._FunModeSubSelectorView__addListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunModeSubSelectorView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunModeSubSelectorView._FunModeSubSelectorView__createCardModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, subMode, selectedSubModeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunModeSubSelectorView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunModeSubSelectorView._FunModeSubSelectorView__fillProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (progressionWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunModeSubSelectorView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunModeSubSelectorView._FunModeSubSelectorView__getSubModeByEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunModeSubSelectorView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunModeSubSelectorView._FunModeSubSelectorView__getSubModeEndDelta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunModeSubSelectorView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunModeSubSelectorView._FunModeSubSelectorView__getSubModeStartDelta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunModeSubSelectorView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunModeSubSelectorView._FunModeSubSelectorView__invalidate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, status)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunModeSubSelectorView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Security and Validation

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunModeSubSelectorView._FunModeSubSelectorView__invalidateAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (subModesWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunModeSubSelectorView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Security and Validation

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunModeSubSelectorView._FunModeSubSelectorView__invalidateProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (progressionWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunModeSubSelectorView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy, Security and Validation

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunModeSubSelectorView._FunModeSubSelectorView__invalidateProgressionTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (progressionWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunModeSubSelectorView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy, Security and Validation

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunModeSubSelectorView._FunModeSubSelectorView__invalidateSubModesCards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (subModesWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunModeSubSelectorView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Security and Validation

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunModeSubSelectorView._FunModeSubSelectorView__invalidateSubModesTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunModeSubSelectorView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Security and Validation, Timers and Scheduling

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunModeSubSelectorView._FunModeSubSelectorView__onSelectSubMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunModeSubSelectorView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunModeSubSelectorView._FunModeSubSelectorView__onShowSubInfoPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunModeSubSelectorView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunModeSubSelectorView._FunModeSubSelectorView__removeListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunModeSubSelectorView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunModeSubSelectorView._FunModeSubSelectorView__toggleSelectorClickProcessing

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isClickProcessing)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunModeSubSelectorView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunModeSubSelectorView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunModeSubSelectorView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunModeSubSelectorView._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunModeSubSelectorView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunModeSubSelectorView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunModeSubSelectorView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunModeSubSelectorView.abortSelection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunModeSubSelectorView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunModeSubSelectorView.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunModeSubSelectorView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunModeSubSelectorView.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunModeSubSelectorView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunModeSubSelectorView.getTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunModeSubSelectorView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunModeSubSelectorView.setDisabledProgression

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunModeSubSelectorView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunModeSubSelectorView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunModeSubSelectorView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunProgressionWatcher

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunProgressionWatcher.getActiveProgression

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunProgressionWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunProgressionWatcher.showActiveProgressionPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (progressionWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunProgressionWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunProgressionWatcher.startProgressionListening

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunProgressionWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunProgressionWatcher.stopProgressionListening

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunProgressionWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomDomainTooltipView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_onLoading", 
    "getModifiersDataProvider"
  ], 
  "bases": [
    "battle_modifiers.gui.impl.lobby.tooltips.modifiers_domain_tooltip_view.ModifiersDomainTooltipView", 
    "fun_random.gui.feature.util.fun_mixins.FunSubModeHolder"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomDomainTooltipView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomDomainTooltipView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomDomainTooltipView._onLoading

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomDomainTooltipView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomDomainTooltipView.getModifiersDataProvider

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (subModesHolder, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomDomainTooltipView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomLootBoxTooltipView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_FunRandomLootBoxTooltipView__itemsCache", 
    "_FunRandomLootBoxTooltipView__lobbyContext", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl", 
    "fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomLootBoxTooltipView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, lootboxTokenID, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomLootBoxTooltipView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomLootBoxTooltipView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomLootBoxTooltipView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomProgressionTooltipView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_FunRandomProgressionTooltipView__invalidateAll", 
    "_FunRandomProgressionTooltipView__invalidateTimer", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl", 
    "fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin", 
    "fun_random.gui.feature.util.fun_mixins.FunProgressionWatcher", 
    "fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomProgressionTooltipView._FunRandomProgressionTooltipView__invalidateAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (progressionWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomProgressionTooltipView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy, Security and Validation

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomProgressionTooltipView._FunRandomProgressionTooltipView__invalidateTimer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (progressionWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomProgressionTooltipView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy, Security and Validation

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomProgressionTooltipView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomProgressionTooltipView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomProgressionTooltipView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomProgressionTooltipView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomProgressionTooltipView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomProgressionTooltipView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomSubSelectorCardModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "_initialize", 
    "getAssetsPointer", 
    "getConditions", 
    "getIsSelected", 
    "getModifiersDomains", 
    "getModifiersDomainsType", 
    "getPerformanceType", 
    "getState", 
    "getSubModeId", 
    "getTimeLeft", 
    "getTimeToStart", 
    "performance", 
    "setAssetsPointer", 
    "setConditions", 
    "setIsSelected", 
    "setModifiersDomains", 
    "setState", 
    "setSubModeId", 
    "setTimeLeft", 
    "setTimeToStart"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomSubSelectorCardModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomSubSelectorCardModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomSubSelectorCardModel.getAssetsPointer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomSubSelectorCardModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomSubSelectorCardModel.getConditions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomSubSelectorCardModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomSubSelectorCardModel.getIsSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomSubSelectorCardModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomSubSelectorCardModel.getModifiersDomains

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomSubSelectorCardModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomSubSelectorCardModel.getModifiersDomainsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomSubSelectorCardModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomSubSelectorCardModel.getPerformanceType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomSubSelectorCardModel"
}

**Additional Topics:** Statistics and Analytics, Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomSubSelectorCardModel.getState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomSubSelectorCardModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomSubSelectorCardModel.getSubModeId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomSubSelectorCardModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomSubSelectorCardModel.getTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomSubSelectorCardModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomSubSelectorCardModel.getTimeToStart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomSubSelectorCardModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomSubSelectorCardModel.performance

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomSubSelectorCardModel"
}

**Additional Topics:** Statistics and Analytics, Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomSubSelectorCardModel.setAssetsPointer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomSubSelectorCardModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomSubSelectorCardModel.setConditions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomSubSelectorCardModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomSubSelectorCardModel.setIsSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomSubSelectorCardModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomSubSelectorCardModel.setModifiersDomains

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomSubSelectorCardModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomSubSelectorCardModel.setState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomSubSelectorCardModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomSubSelectorCardModel.setSubModeId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomSubSelectorCardModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomSubSelectorCardModel.setTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomSubSelectorCardModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomSubSelectorCardModel.setTimeToStart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomSubSelectorCardModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomSubSelectorModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "_initialize", 
    "condition", 
    "currentStage", 
    "getAssetsPointer", 
    "getCardList", 
    "getCardListType", 
    "getConditionType", 
    "getCurrentStageType", 
    "getModeName", 
    "getStateType", 
    "onBackBtnClicked", 
    "onClosed", 
    "onInfoClicked", 
    "onItemClicked", 
    "setAssetsPointer", 
    "setCardList", 
    "setModeName", 
    "state"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomSubSelectorModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomSubSelectorModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomSubSelectorModel.condition

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomSubSelectorModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomSubSelectorModel.currentStage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomSubSelectorModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomSubSelectorModel.getAssetsPointer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomSubSelectorModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomSubSelectorModel.getCardList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomSubSelectorModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomSubSelectorModel.getCardListType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomSubSelectorModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomSubSelectorModel.getConditionType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomSubSelectorModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomSubSelectorModel.getCurrentStageType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomSubSelectorModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomSubSelectorModel.getModeName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomSubSelectorModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomSubSelectorModel.getStateType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomSubSelectorModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomSubSelectorModel.setAssetsPointer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomSubSelectorModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomSubSelectorModel.setCardList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomSubSelectorModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomSubSelectorModel.setModeName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomSubSelectorModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomSubSelectorModel.state

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomSubSelectorModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunSubModesState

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunSubModesStatus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "endTime", 
    "primeDelta", 
    "rightBorder", 
    "state"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunSubModesWatcher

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunSubModesWatcher.getBattleSubMode

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunSubModesWatcher"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunSubModesWatcher.getDesiredSubMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunSubModesWatcher.getSubMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, subModeID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunSubModesWatcher.getSubModes

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunSubModesWatcher.getSubModesStatus

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunSubModesWatcher.selectFunRandomBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunSubModesWatcher"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunSubModesWatcher.showCommonInfoPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (subModesWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunSubModesWatcher.showSubModeInfoPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (subModesWatcher, subModeID, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunSubModesWatcher.showSubModesInfoPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (subModesWatcher, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunSubModesWatcher.startSubSelectionListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, method)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunSubModesWatcher.startSubSettingsListening

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunSubModesWatcher.startSubStatusListening

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunSubModesWatcher.stopSubSelectionListening

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, method)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunSubModesWatcher.stopSubSettingsListening

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunSubModesWatcher.stopSubStatusListening

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunSubModesWatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ILobbyContext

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Clans and Team Play, Equipment and Consumables, Localization and Text

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, Localization and Text

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Localization and Text

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, Localization and Text

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ILobbyContext"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ModeSelectorTooltipsConstants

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ModeSelectorTooltipsConstants._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ModeSelectorTooltipsConstants"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ModeSubSelectorEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "CHANGE_VISIBILITY", 
    "CLICK_PROCESSING"
  ], 
  "bases": [
    "gui.shared.events.HasCtxEvent"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.NearestAdditionalRewardsTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getHeader", 
    "_getHeaderCount"
  ], 
  "bases": [
    "gui.impl.lobby.tooltips.additional_rewards_tooltip.AdditionalRewardsTooltip", 
    "fun_random.gui.feature.util.fun_mixins.FunProgressionWatcher"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.NearestAdditionalRewardsTooltip._getHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.NearestAdditionalRewardsTooltip"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.NearestAdditionalRewardsTooltip._getHeaderCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.NearestAdditionalRewardsTooltip"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.R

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

**Additional Topics:** XML and Game Configuration, Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.UNKNOWN_EVENT_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ViewFlags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "LOBBY_SUB_VIEW", 
    "LOBBY_TOP_SUB_VIEW", 
    "MAIN_VIEW", 
    "OLD_STYLE_VIEW", 
    "POP_OVER_DECORATOR", 
    "VIEW", 
    "VIEW_TYPE_MASK", 
    "WINDOW_DECORATOR", 
    "getViewType"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ViewFlags.getViewType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, flags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ViewFlags"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ViewImpl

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ViewImpl"
}

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ViewImpl"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ViewImpl"
}

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ViewImpl"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ViewImpl"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ViewImpl"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ViewImpl"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ViewImpl"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ViewImpl"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ViewImpl"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ViewImpl"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ViewImpl"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ViewImpl"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ViewImpl"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ViewSettings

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ViewSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ViewSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ViewSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ViewSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ViewSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ViewSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ViewStatus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "CREATED", 
    "DESTROYED", 
    "DESTROYING", 
    "LOADED", 
    "LOADING", 
    "UNDEFINED"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.avoidSubModesStates

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (states=(), defReturn=, abortAction=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.createBackportTooltipDecorator

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Python API and Object Model

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.createSimpleIconTooltip

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (event)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.defineProgressionStatus

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (progression)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.findFirst

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.g_eventDispatcher

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_EventDispatcher__prbDispatcher", 
      "type": "__builtin__.weakproxy"
    }, 
    {
      "name": "_EventDispatcher__loadingEvent", 
      "type": "__builtin__.NoneType"
    }
  ], 
  "class": "gui.prb_control.events_dispatcher.EventDispatcher"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.getConditionText

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (rootStrPath, levels)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Localization and Text

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.getFormattedTimeLeft

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (seconds)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.hasActiveProgression

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (defReturn=, abortAction=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.hasMultipleSubModes

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (defReturn=, abortAction=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.makeTooltip

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (header=, body=, note=, attention=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.packAdditionalRewards

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.packInfiniteProgressionConditions

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (progression, conditionModel)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.packInfiniteProgressionStage

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.packInfiniteProgressionState

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (progression, stateModel)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.packPerformanceAlertInfo

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Statistics and Analytics, Battle Modes and Scenarios, Equipment and Consumables

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.packProgressionActiveStage

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.packProgressionConditions

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (progression, conditionModel)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.packProgressionState

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (progression, stateModel)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

## Relationships

- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ViewStatus - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.CardState - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.CardState - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.CardState._member_type_ (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunSubModesStatus - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomDomainTooltipView - **INHERITS** -> battle_modifiers.gui.impl.lobby.tooltips.modifiers_domain_tooltip_view.ModifiersDomainTooltipView (Runtime class __bases__)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomDomainTooltipView - **INHERITS** -> fun_random.gui.feature.util.fun_mixins.FunSubModeHolder (Runtime class __bases__)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomDomainTooltipView - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomDomainTooltipView._finalize (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomDomainTooltipView - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomDomainTooltipView.getModifiersDataProvider (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomDomainTooltipView - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomDomainTooltipView._onLoading (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunSubModesWatcher - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunSubModesWatcher.showSubModeInfoPage (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunSubModesWatcher.getBattleSubMode (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunSubModesWatcher.getSubModes (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunSubModesWatcher.showSubModesInfoPage (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunSubModesWatcher.startSubSettingsListening (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunSubModesWatcher.stopSubSettingsListening (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunSubModesWatcher.startSubSelectionListening (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunSubModesWatcher.getSubMode (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunSubModesWatcher.showCommonInfoPage (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunSubModesWatcher.selectFunRandomBattle (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunSubModesWatcher.stopSubSelectionListening (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunSubModesWatcher.getSubModesStatus (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunSubModesWatcher.startSubStatusListening (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunSubModesWatcher.getDesiredSubMode (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunSubModesWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunSubModesWatcher.stopSubStatusListening (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ModeSubSelectorEvent - **INHERITS** -> gui.shared.events.HasCtxEvent (Runtime class __bases__)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomLootBoxTooltipView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomLootBoxTooltipView - **INHERITS** -> fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin (Runtime class __bases__)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomLootBoxTooltipView - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomLootBoxTooltipView.viewModel (Runtime property descriptor)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomLootBoxTooltipView - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomLootBoxTooltipView._onLoading (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ViewSettings - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ViewSettings - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ViewSettings.layoutID (Runtime property descriptor)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ViewSettings - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ViewSettings.clear (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ViewSettings - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ViewSettings.flags (Runtime property descriptor)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ViewSettings - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ViewSettings.proxy (Runtime property descriptor)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ViewSettings - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ViewSettings.model (Runtime property descriptor)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ViewImpl - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ViewImpl._finalize (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ViewImpl - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ViewImpl - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ViewImpl - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ViewImpl.createPopOver (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ViewImpl - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ViewImpl - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ViewImpl.createContextMenu (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ViewImpl - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ViewImpl - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ViewImpl - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ViewImpl._onLoading (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ViewImpl - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ViewImpl - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ViewImpl.createToolTip (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ViewImpl - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ViewImpl - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ViewImpl - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view - **EXPOSES_RUNTIME_INSTANCE** -> gui.prb_control.events_dispatcher.EventDispatcher (Instance found in module global namespace)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ViewFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ViewFlags - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ViewFlags.getViewType (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomProgressionTooltipView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomProgressionTooltipView - **INHERITS** -> fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin (Runtime class __bases__)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomProgressionTooltipView - **INHERITS** -> fun_random.gui.feature.util.fun_mixins.FunProgressionWatcher (Runtime class __bases__)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomProgressionTooltipView - **INHERITS** -> fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher (Runtime class __bases__)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomProgressionTooltipView - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomProgressionTooltipView.viewModel (Runtime property descriptor)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomProgressionTooltipView - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomProgressionTooltipView._finalize (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomProgressionTooltipView - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomProgressionTooltipView._onLoading (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomProgressionTooltipView - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomProgressionTooltipView._FunRandomProgressionTooltipView__invalidateTimer (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomProgressionTooltipView - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomProgressionTooltipView._FunRandomProgressionTooltipView__invalidateAll (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view - **IMPORTS** -> typing (Runtime module namespace reference)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ClientDomain - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunProgressionWatcher - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunProgressionWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunProgressionWatcher.stopProgressionListening (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunProgressionWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunProgressionWatcher.showActiveProgressionPage (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunProgressionWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunProgressionWatcher.startProgressionListening (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunProgressionWatcher - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunProgressionWatcher.getActiveProgression (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomSubSelectorCardModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomSubSelectorCardModel - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomSubSelectorCardModel.setAssetsPointer (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomSubSelectorCardModel - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomSubSelectorCardModel.getState (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomSubSelectorCardModel - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomSubSelectorCardModel.setModifiersDomains (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomSubSelectorCardModel - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomSubSelectorCardModel.getTimeToStart (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomSubSelectorCardModel - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomSubSelectorCardModel.setIsSelected (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomSubSelectorCardModel - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomSubSelectorCardModel.performance (Runtime property descriptor)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomSubSelectorCardModel - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomSubSelectorCardModel.setSubModeId (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomSubSelectorCardModel - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomSubSelectorCardModel.setConditions (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomSubSelectorCardModel - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomSubSelectorCardModel.getSubModeId (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomSubSelectorCardModel - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomSubSelectorCardModel.getAssetsPointer (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomSubSelectorCardModel - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomSubSelectorCardModel.setState (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomSubSelectorCardModel - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomSubSelectorCardModel.getModifiersDomainsType (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomSubSelectorCardModel - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomSubSelectorCardModel.getTimeLeft (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomSubSelectorCardModel - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomSubSelectorCardModel.setTimeLeft (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomSubSelectorCardModel - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomSubSelectorCardModel._initialize (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomSubSelectorCardModel - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomSubSelectorCardModel.getIsSelected (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomSubSelectorCardModel - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomSubSelectorCardModel.getConditions (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomSubSelectorCardModel - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomSubSelectorCardModel.setTimeToStart (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomSubSelectorCardModel - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomSubSelectorCardModel.getPerformanceType (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomSubSelectorCardModel - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomSubSelectorCardModel.getModifiersDomains (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunAssetPacksMixin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunAssetPacksMixin.getModeAssetsPointer (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunAssetPacksMixin.getModeUserName (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunAssetPacksMixin.getModeLocalsResRoot (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunAssetPacksMixin.getPrebattleConditionIcon (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunAssetPacksMixin.getModeNameKwargs (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunAssetPacksMixin.getModeAssetsConfiguration (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunAssetPacksMixin.getModeDetailedUserName (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunAssetPacksMixin - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunAssetPacksMixin.getModeIconsResRoot (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.NearestAdditionalRewardsTooltip - **INHERITS** -> gui.impl.lobby.tooltips.additional_rewards_tooltip.AdditionalRewardsTooltip (Runtime class __bases__)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.NearestAdditionalRewardsTooltip - **INHERITS** -> fun_random.gui.feature.util.fun_mixins.FunProgressionWatcher (Runtime class __bases__)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.NearestAdditionalRewardsTooltip - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.NearestAdditionalRewardsTooltip._getHeaderCount (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.NearestAdditionalRewardsTooltip - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.NearestAdditionalRewardsTooltip._getHeader (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomSubSelectorModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomSubSelectorModel - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomSubSelectorModel.currentStage (Runtime property descriptor)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomSubSelectorModel - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomSubSelectorModel.getCardListType (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomSubSelectorModel - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomSubSelectorModel.setAssetsPointer (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomSubSelectorModel - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomSubSelectorModel.getModeName (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomSubSelectorModel - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomSubSelectorModel.getConditionType (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomSubSelectorModel - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomSubSelectorModel.condition (Runtime property descriptor)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomSubSelectorModel - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomSubSelectorModel.getCurrentStageType (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomSubSelectorModel - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomSubSelectorModel.getCardList (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomSubSelectorModel - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomSubSelectorModel.setModeName (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomSubSelectorModel - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomSubSelectorModel.setCardList (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomSubSelectorModel - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomSubSelectorModel._initialize (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomSubSelectorModel - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomSubSelectorModel.getStateType (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomSubSelectorModel - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomSubSelectorModel.state (Runtime property descriptor)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomSubSelectorModel - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunRandomSubSelectorModel.getAssetsPointer (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunSubModesState - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ModeSelectorTooltipsConstants - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ModeSelectorTooltipsConstants - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ModeSelectorTooltipsConstants._initialize (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunModeSubSelectorView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunModeSubSelectorView - **INHERITS** -> fun_random.gui.feature.util.fun_mixins.FunAssetPacksMixin (Runtime class __bases__)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunModeSubSelectorView - **INHERITS** -> fun_random.gui.feature.util.fun_mixins.FunSubModesWatcher (Runtime class __bases__)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunModeSubSelectorView - **INHERITS** -> fun_random.gui.feature.util.fun_mixins.FunProgressionWatcher (Runtime class __bases__)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunModeSubSelectorView - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunModeSubSelectorView.setDisabledProgression (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunModeSubSelectorView - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunModeSubSelectorView._finalize (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunModeSubSelectorView - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunModeSubSelectorView._FunModeSubSelectorView__getSubModeEndDelta (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunModeSubSelectorView - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunModeSubSelectorView._FunModeSubSelectorView__getSubModeByEvent (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunModeSubSelectorView - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunModeSubSelectorView._FunModeSubSelectorView__onShowSubInfoPage (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunModeSubSelectorView - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunModeSubSelectorView.viewModel (Runtime property descriptor)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunModeSubSelectorView - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunModeSubSelectorView._FunModeSubSelectorView__removeListeners (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunModeSubSelectorView - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunModeSubSelectorView._getEvents (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunModeSubSelectorView - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunModeSubSelectorView._FunModeSubSelectorView__invalidate (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunModeSubSelectorView - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunModeSubSelectorView._FunModeSubSelectorView__toggleSelectorClickProcessing (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunModeSubSelectorView - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunModeSubSelectorView.abortSelection (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunModeSubSelectorView - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunModeSubSelectorView._FunModeSubSelectorView__addListeners (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunModeSubSelectorView - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunModeSubSelectorView._onLoading (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunModeSubSelectorView - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunModeSubSelectorView.createToolTip (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunModeSubSelectorView - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunModeSubSelectorView._FunModeSubSelectorView__invalidateAll (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunModeSubSelectorView - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunModeSubSelectorView.createToolTipContent (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunModeSubSelectorView - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunModeSubSelectorView._FunModeSubSelectorView__createCardModel (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunModeSubSelectorView - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunModeSubSelectorView.getTooltipData (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunModeSubSelectorView - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunModeSubSelectorView._FunModeSubSelectorView__fillProgression (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunModeSubSelectorView - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunModeSubSelectorView._FunModeSubSelectorView__invalidateProgression (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunModeSubSelectorView - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunModeSubSelectorView._FunModeSubSelectorView__invalidateSubModesTimer (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunModeSubSelectorView - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunModeSubSelectorView._FunModeSubSelectorView__getSubModeStartDelta (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunModeSubSelectorView - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunModeSubSelectorView._FunModeSubSelectorView__invalidateSubModesCards (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunModeSubSelectorView - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunModeSubSelectorView._FunModeSubSelectorView__onSelectSubMode (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunModeSubSelectorView - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.FunModeSubSelectorView._FunModeSubSelectorView__invalidateProgressionTimer (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ILobbyContext - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ILobbyContext.getCredentials (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ILobbyContext - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ILobbyContext - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ILobbyContext - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ILobbyContext - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ILobbyContext.getRegionCode (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ILobbyContext - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ILobbyContext.getServerSettings (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ILobbyContext - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ILobbyContext - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ILobbyContext - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ILobbyContext - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ILobbyContext - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ILobbyContext - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ILobbyContext - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ILobbyContext - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ILobbyContext - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ILobbyContext - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ILobbyContext.isAccountComplete (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ILobbyContext - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ILobbyContext - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ILobbyContext.getPeripheryName (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ILobbyContext - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ILobbyContext.setCredentials (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ILobbyContext - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ILobbyContext - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ILobbyContext.update (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ILobbyContext - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ILobbyContext - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ILobbyContext - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ILobbyContext.setServerSettings (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ILobbyContext - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ILobbyContext.setAccountComplete (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ILobbyContext - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ILobbyContext - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ILobbyContext.getBattlesCount (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ILobbyContext - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ILobbyContext - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ILobbyContext.clear (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ILobbyContext - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ILobbyContext.getGuiCtx (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ILobbyContext - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ILobbyContext - **DECLARES_PROPERTY** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ILobbyContext.collectUiStats (Runtime property descriptor)
- fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ILobbyContext - **DECLARES_METHOD** -> fun_random.gui.impl.lobby.mode_selector.fun_sub_selector_view.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)