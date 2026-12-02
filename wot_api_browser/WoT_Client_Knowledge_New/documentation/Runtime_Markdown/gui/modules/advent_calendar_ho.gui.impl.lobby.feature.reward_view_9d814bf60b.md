# advent_calendar_ho.gui.impl.lobby.feature.reward_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/advent_calendar_ho.gui.impl.lobby.feature.reward_view
- **Objects:** 52
- **Updated:** 2026-12-02 10:57:24

## Objects

### advent_calendar_ho.gui.impl.lobby.feature.reward_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

advent_calendar_ho/scripts/client/advent_calendar_ho/gui/impl/lobby/feature/reward_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "AdventCalendarBigLootBoxTooltip", 
    "BaseRewardView", 
    "LobbyWindow", 
    "NyGiftMachineTokenTooltip", 
    "R", 
    "RewardBonusGrouper", 
    "RewardView", 
    "RewardWindow", 
    "RewardsBonusGroups", 
    "WindowFlags", 
    "WindowLayer", 
    "_BONUSES_ORDER", 
    "absolute_import", 
    "getRewardBonusPacker", 
    "showLootBoxEntry", 
    "sortBonuses", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advent_calendar_ho.gui.impl.lobby.feature.reward_view.AdventCalendarBigLootBoxTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_AdventCalendarBigLootBoxTooltip__adventController", 
    "_AdventCalendarBigLootBoxTooltip__fillBonusModelItems", 
    "_AdventCalendarBigLootBoxTooltip__fillViewModel", 
    "_AdventCalendarBigLootBoxTooltip__getModelInfo", 
    "_AdventCalendarBigLootBoxTooltip__onLootBoxesConfigChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advent_calendar_ho.gui.impl.lobby.feature.reward_view.AdventCalendarBigLootBoxTooltip._AdventCalendarBigLootBoxTooltip__fillBonusModelItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (groupModel, groupName, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.reward_view.AdventCalendarBigLootBoxTooltip"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### advent_calendar_ho.gui.impl.lobby.feature.reward_view.AdventCalendarBigLootBoxTooltip._AdventCalendarBigLootBoxTooltip__fillViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, viewModel, lootBoxInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.reward_view.AdventCalendarBigLootBoxTooltip"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### advent_calendar_ho.gui.impl.lobby.feature.reward_view.AdventCalendarBigLootBoxTooltip._AdventCalendarBigLootBoxTooltip__getModelInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.reward_view.AdventCalendarBigLootBoxTooltip"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### advent_calendar_ho.gui.impl.lobby.feature.reward_view.AdventCalendarBigLootBoxTooltip._AdventCalendarBigLootBoxTooltip__onLootBoxesConfigChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.reward_view.AdventCalendarBigLootBoxTooltip"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Resources and Configuration

### advent_calendar_ho.gui.impl.lobby.feature.reward_view.AdventCalendarBigLootBoxTooltip._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.reward_view.AdventCalendarBigLootBoxTooltip"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### advent_calendar_ho.gui.impl.lobby.feature.reward_view.AdventCalendarBigLootBoxTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.reward_view.AdventCalendarBigLootBoxTooltip"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advent_calendar_ho.gui.impl.lobby.feature.reward_view.AdventCalendarBigLootBoxTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.reward_view.AdventCalendarBigLootBoxTooltip"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### advent_calendar_ho.gui.impl.lobby.feature.reward_view.BaseRewardView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_adventController", 
    "_finalize", 
    "_getEvents", 
    "_getRewardBonusPacker", 
    "_getSortedBonuses", 
    "_isLootBoxInBonuses", 
    "_onClose", 
    "_onLoading", 
    "_onOpenBoxes", 
    "_onRequestOpenDoor", 
    "_onSetBlur", 
    "_processServerDoorOpen", 
    "_requestOpenDoor", 
    "createToolTip", 
    "createToolTipContent", 
    "getTooltipData", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advent_calendar_ho.gui.impl.lobby.feature.reward_view.BaseRewardView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.reward_view.BaseRewardView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advent_calendar_ho.gui.impl.lobby.feature.reward_view.BaseRewardView._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.reward_view.BaseRewardView"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Progression and Economy

### advent_calendar_ho.gui.impl.lobby.feature.reward_view.BaseRewardView._getRewardBonusPacker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.reward_view.BaseRewardView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advent_calendar_ho.gui.impl.lobby.feature.reward_view.BaseRewardView._getSortedBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.reward_view.BaseRewardView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advent_calendar_ho.gui.impl.lobby.feature.reward_view.BaseRewardView._isLootBoxInBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.reward_view.BaseRewardView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advent_calendar_ho.gui.impl.lobby.feature.reward_view.BaseRewardView._onClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.reward_view.BaseRewardView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advent_calendar_ho.gui.impl.lobby.feature.reward_view.BaseRewardView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dayId, isProgressionReward, bonuses, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.reward_view.BaseRewardView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advent_calendar_ho.gui.impl.lobby.feature.reward_view.BaseRewardView._onOpenBoxes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.reward_view.BaseRewardView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advent_calendar_ho.gui.impl.lobby.feature.reward_view.BaseRewardView._onRequestOpenDoor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.reward_view.BaseRewardView"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Missions and Objectives, Progression and Economy

### advent_calendar_ho.gui.impl.lobby.feature.reward_view.BaseRewardView._onSetBlur

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.reward_view.BaseRewardView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advent_calendar_ho.gui.impl.lobby.feature.reward_view.BaseRewardView._processServerDoorOpen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dayId, result)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.reward_view.BaseRewardView"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Platform and System Integration, Progression and Economy

### advent_calendar_ho.gui.impl.lobby.feature.reward_view.BaseRewardView._requestOpenDoor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, doorId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.reward_view.BaseRewardView"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Missions and Objectives, Progression and Economy

### advent_calendar_ho.gui.impl.lobby.feature.reward_view.BaseRewardView.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.reward_view.BaseRewardView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advent_calendar_ho.gui.impl.lobby.feature.reward_view.BaseRewardView.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.reward_view.BaseRewardView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advent_calendar_ho.gui.impl.lobby.feature.reward_view.BaseRewardView.getTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.reward_view.BaseRewardView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advent_calendar_ho.gui.impl.lobby.feature.reward_view.BaseRewardView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.reward_view.BaseRewardView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### advent_calendar_ho.gui.impl.lobby.feature.reward_view.LobbyWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_LobbyWindow__appLoader", 
    "_LobbyWindow__gui", 
    "_LobbyWindow__loadedWindowPredicate", 
    "_getParent", 
    "getInstances"
  ], 
  "bases": [
    "frameworks.wulf.windows_system.window.Window"
  ]
}

### advent_calendar_ho.gui.impl.lobby.feature.reward_view.LobbyWindow._LobbyWindow__loadedWindowPredicate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, window)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.reward_view.LobbyWindow"
}

### advent_calendar_ho.gui.impl.lobby.feature.reward_view.LobbyWindow._getParent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, parent, content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.reward_view.LobbyWindow"
}

### advent_calendar_ho.gui.impl.lobby.feature.reward_view.LobbyWindow.getInstances

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.reward_view.LobbyWindow"
}

### advent_calendar_ho.gui.impl.lobby.feature.reward_view.NyGiftMachineTokenTooltip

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
    "_initialize", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advent_calendar_ho.gui.impl.lobby.feature.reward_view.NyGiftMachineTokenTooltip._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.reward_view.NyGiftMachineTokenTooltip"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advent_calendar_ho.gui.impl.lobby.feature.reward_view.NyGiftMachineTokenTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.reward_view.NyGiftMachineTokenTooltip"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### advent_calendar_ho.gui.impl.lobby.feature.reward_view.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Progression and Economy, Resources and Configuration

### advent_calendar_ho.gui.impl.lobby.feature.reward_view.RewardBonusGrouper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_extractBattleTokens", 
    "_extractCurrencies", 
    "_extractToy", 
    "_itemsCache"
  ], 
  "bases": [
    "advent_calendar.gui.impl.lobby.feature.bonus_grouper.RewardBonusGrouper"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advent_calendar_ho.gui.impl.lobby.feature.reward_view.RewardBonusGrouper._extractBattleTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.reward_view.RewardBonusGrouper"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Progression and Economy

### advent_calendar_ho.gui.impl.lobby.feature.reward_view.RewardBonusGrouper._extractCurrencies

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.reward_view.RewardBonusGrouper"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advent_calendar_ho.gui.impl.lobby.feature.reward_view.RewardBonusGrouper._extractToy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.reward_view.RewardBonusGrouper"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advent_calendar_ho.gui.impl.lobby.feature.reward_view.RewardView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_REWARD_INFO_RESOURCE", 
    "_REWARD_RESOURCE", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getRewardBonusPacker", 
    "_getSortedBonuses", 
    "_onLoading", 
    "_onOpenBoxes", 
    "createToolTipContent"
  ], 
  "bases": [
    "advent_calendar.gui.impl.lobby.feature.reward_view.RewardView"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advent_calendar_ho.gui.impl.lobby.feature.reward_view.RewardView._getRewardBonusPacker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.reward_view.RewardView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advent_calendar_ho.gui.impl.lobby.feature.reward_view.RewardView._getSortedBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.reward_view.RewardView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advent_calendar_ho.gui.impl.lobby.feature.reward_view.RewardView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dayId, isProgressionReward, bonuses, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.reward_view.RewardView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advent_calendar_ho.gui.impl.lobby.feature.reward_view.RewardView._onOpenBoxes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.reward_view.RewardView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advent_calendar_ho.gui.impl.lobby.feature.reward_view.RewardView.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.reward_view.RewardView"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advent_calendar_ho.gui.impl.lobby.feature.reward_view.RewardWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.pub.lobby_window.LobbyWindow"
  ]
}

### advent_calendar_ho.gui.impl.lobby.feature.reward_view.RewardsBonusGroups

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 32, 
  "attribute_names": [
    "BATTLE_BONUS_5X", 
    "COMPONENTS", 
    "CREDITS", 
    "CREW_BONUSES", 
    "CREW_MEMBER", 
    "DECAL", 
    "EXPERIMENTAL_EQUIPMENT", 
    "FREEXP", 
    "HO_COIN", 
    "LOOTBOX", 
    "MENTORING_LICENSE", 
    "NONE", 
    "NY_CURRENCY", 
    "NY_GP_TOKEN", 
    "NY_TOY", 
    "PREMIUM", 
    "RECERTIFICATION_FORM", 
    "RESERVE_COMBINED_EXP", 
    "RESERVE_CREDITS", 
    "RESERVE_EXP", 
    "STYLE_2D", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advent_calendar_ho.gui.impl.lobby.feature.reward_view.RewardsBonusGroups._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.reward_view.RewardsBonusGroups"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advent_calendar_ho.gui.impl.lobby.feature.reward_view.WindowFlags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "APP_MODAL", 
    "CONTEXT_MENU", 
    "DIALOG", 
    "DROP_DOWN", 
    "GLOBAL_WINDOW", 
    "MAIN_WINDOW", 
    "POP_OVER", 
    "SERVICE_WINDOW", 
    "SURFACE", 
    "TOOLTIP", 
    "UNDEFINED", 
    "WAITING", 
    "WINDOW", 
    "WINDOW_FULLSCREEN", 
    "WINDOW_MAXIMIZED", 
    "WINDOW_MINIMIZED", 
    "WINDOW_MODAL", 
    "WINDOW_MODALITY_MASK", 
    "WINDOW_STATE_MASK", 
    "WINDOW_TYPE_MASK"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### advent_calendar_ho.gui.impl.lobby.feature.reward_view.WindowLayer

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

### advent_calendar_ho.gui.impl.lobby.feature.reward_view.getRewardBonusPacker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advent_calendar_ho.gui.impl.lobby.feature.reward_view.showLootBoxEntry

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### advent_calendar_ho.gui.impl.lobby.feature.reward_view.sortBonuses

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

## Relationships

- advent_calendar_ho.gui.impl.lobby.feature.reward_view.AdventCalendarBigLootBoxTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.reward_view.AdventCalendarBigLootBoxTooltip - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.reward_view.AdventCalendarBigLootBoxTooltip._onLoading (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.reward_view.AdventCalendarBigLootBoxTooltip - **DECLARES_PROPERTY** -> advent_calendar_ho.gui.impl.lobby.feature.reward_view.AdventCalendarBigLootBoxTooltip.viewModel (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.reward_view.AdventCalendarBigLootBoxTooltip - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.reward_view.AdventCalendarBigLootBoxTooltip._AdventCalendarBigLootBoxTooltip__getModelInfo (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.reward_view.AdventCalendarBigLootBoxTooltip - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.reward_view.AdventCalendarBigLootBoxTooltip._AdventCalendarBigLootBoxTooltip__fillBonusModelItems (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.reward_view.AdventCalendarBigLootBoxTooltip - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.reward_view.AdventCalendarBigLootBoxTooltip._AdventCalendarBigLootBoxTooltip__onLootBoxesConfigChanged (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.reward_view.AdventCalendarBigLootBoxTooltip - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.reward_view.AdventCalendarBigLootBoxTooltip._getEvents (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.reward_view.AdventCalendarBigLootBoxTooltip - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.reward_view.AdventCalendarBigLootBoxTooltip._AdventCalendarBigLootBoxTooltip__fillViewModel (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.reward_view.RewardWindow - **INHERITS** -> gui.impl.pub.lobby_window.LobbyWindow (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.reward_view.NyGiftMachineTokenTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.reward_view.NyGiftMachineTokenTooltip - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.reward_view.NyGiftMachineTokenTooltip._initialize (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.reward_view.NyGiftMachineTokenTooltip - **DECLARES_PROPERTY** -> advent_calendar_ho.gui.impl.lobby.feature.reward_view.NyGiftMachineTokenTooltip.viewModel (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.reward_view.LobbyWindow - **INHERITS** -> frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.reward_view.LobbyWindow - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.reward_view.LobbyWindow._getParent (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.reward_view.LobbyWindow - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.reward_view.LobbyWindow._LobbyWindow__loadedWindowPredicate (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.reward_view.LobbyWindow - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.reward_view.LobbyWindow.getInstances (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.reward_view.RewardView - **INHERITS** -> advent_calendar.gui.impl.lobby.feature.reward_view.RewardView (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.reward_view.RewardView - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.reward_view.RewardView._onLoading (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.reward_view.RewardView - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.reward_view.RewardView._getRewardBonusPacker (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.reward_view.RewardView - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.reward_view.RewardView._onOpenBoxes (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.reward_view.RewardView - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.reward_view.RewardView.createToolTipContent (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.reward_view.RewardView - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.reward_view.RewardView._getSortedBonuses (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.reward_view.WindowLayer - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.reward_view.WindowFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.reward_view - **IMPORTS** -> typing (Runtime module namespace reference)
- advent_calendar_ho.gui.impl.lobby.feature.reward_view.RewardBonusGrouper - **INHERITS** -> advent_calendar.gui.impl.lobby.feature.bonus_grouper.RewardBonusGrouper (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.reward_view.RewardBonusGrouper - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.reward_view.RewardBonusGrouper._extractCurrencies (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.reward_view.RewardBonusGrouper - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.reward_view.RewardBonusGrouper._extractToy (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.reward_view.RewardBonusGrouper - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.reward_view.RewardBonusGrouper._extractBattleTokens (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.reward_view.RewardsBonusGroups - **INHERITS** -> enum.Enum (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.reward_view.RewardsBonusGroups - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.reward_view.RewardsBonusGroups._member_type_ (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.reward_view.BaseRewardView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.reward_view.BaseRewardView - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.reward_view.BaseRewardView._onSetBlur (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.reward_view.BaseRewardView - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.reward_view.BaseRewardView.getTooltipData (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.reward_view.BaseRewardView - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.reward_view.BaseRewardView._finalize (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.reward_view.BaseRewardView - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.reward_view.BaseRewardView._getRewardBonusPacker (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.reward_view.BaseRewardView - **DECLARES_PROPERTY** -> advent_calendar_ho.gui.impl.lobby.feature.reward_view.BaseRewardView.viewModel (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.reward_view.BaseRewardView - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.reward_view.BaseRewardView._onClose (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.reward_view.BaseRewardView - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.reward_view.BaseRewardView._getEvents (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.reward_view.BaseRewardView - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.reward_view.BaseRewardView._requestOpenDoor (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.reward_view.BaseRewardView - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.reward_view.BaseRewardView._onRequestOpenDoor (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.reward_view.BaseRewardView - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.reward_view.BaseRewardView._onLoading (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.reward_view.BaseRewardView - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.reward_view.BaseRewardView.createToolTip (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.reward_view.BaseRewardView - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.reward_view.BaseRewardView._onOpenBoxes (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.reward_view.BaseRewardView - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.reward_view.BaseRewardView.createToolTipContent (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.reward_view.BaseRewardView - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.reward_view.BaseRewardView._processServerDoorOpen (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.reward_view.BaseRewardView - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.reward_view.BaseRewardView._isLootBoxInBonuses (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.reward_view.BaseRewardView - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.reward_view.BaseRewardView._getSortedBonuses (Runtime class dictionary)