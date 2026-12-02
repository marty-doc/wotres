# battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view
- **Objects:** 66
- **Updated:** 2026-12-02 10:57:42

## Objects

### battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

battle_royale/scripts/client/battle_royale/gui/impl/lobby/tooltips/reward_currency_tooltip_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "BRSections", 
    "CoinType", 
    "Currency", 
    "IBattleResultsService", 
    "R", 
    "RewardCurrencyTooltipView", 
    "RewardCurrencyTooltipViewModel", 
    "ViewImpl", 
    "ViewSettings", 
    "_DAILY_BONUS_CURRENCIES", 
    "_PREMIUM_BONUS_CURRENCIES", 
    "absolute_import", 
    "dependency", 
    "setEventInfo"
  ]
}

**Additional Topics:** Progression and Economy, Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.BRSections

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "ACHIEVEMENTS", 
    "BATTLE_PASS", 
    "BONUSES", 
    "BR_AWARD_TOKENS", 
    "COMMON", 
    "FINANCE", 
    "FINANCE_PREM", 
    "FINISH_REASON", 
    "IN_BATTLE", 
    "LEADERBOARD", 
    "PERSONAL", 
    "PROGRESS", 
    "REWARDS", 
    "STATS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Progression and Economy, Battle Logic, Equipment and Consumables, Resources and Configuration

### battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.CoinType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "BRCOIN", 
    "STPCOIN", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Progression and Economy, Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.CoinType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.CoinType"
}

**Additional Topics:** Progression and Economy, Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.Currency

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "ALL", 
    "BPCOIN", 
    "BRCOIN", 
    "BY_WEIGHT", 
    "CREDITS", 
    "CRYSTAL", 
    "EQUIP_COIN", 
    "EVENT_COIN", 
    "FREE_XP", 
    "GOLD", 
    "GUI_ALL", 
    "STPCOIN", 
    "TOUR_COIN", 
    "_CURRENCY_EXTERNAL_MAP", 
    "_CURRENCY_INTERNAL_MAP", 
    "convertExternal", 
    "currencyExternalName", 
    "currencyInternalName"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Progression and Economy, Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.Currency.convertExternal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.Currency"
}

**Additional Topics:** Progression and Economy, Battle Logic, Equipment and Consumables, Localization and Text

### battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.Currency.currencyExternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.Currency"
}

**Additional Topics:** Progression and Economy, Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.Currency.currencyInternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.Currency"
}

**Additional Topics:** Progression and Economy, Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "applyAdditionalBonus", 
    "areResultsPosted", 
    "clear", 
    "fini", 
    "getAdditionalXPValue", 
    "getPlayerSatisfactionRating", 
    "getResultsVO", 
    "getStatsCtrl", 
    "getVehicleForArena", 
    "init", 
    "isAddXPBonusApplied", 
    "isAddXPBonusEnabled", 
    "isCrewSameForArena", 
    "isXPToTManSameForArena", 
    "notifyBattleResultsPosted", 
    "onResultPosted", 
    "postResult", 
    "requestEmblem", 
    "requestResults", 
    "saveStatsSorting", 
    "submitPlayerSatisfactionRating"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Progression and Economy, Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService.applyAdditionalBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService"
}

**Additional Topics:** Progression and Economy, Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService.areResultsPosted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService"
}

**Additional Topics:** Progression and Economy, Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService"
}

**Additional Topics:** Progression and Economy, Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService"
}

**Additional Topics:** Progression and Economy, Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService.getAdditionalXPValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService"
}

**Additional Topics:** Progression and Economy, Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService.getPlayerSatisfactionRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService"
}

**Additional Topics:** Progression and Economy, Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService.getResultsVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService"
}

**Additional Topics:** Progression and Economy, Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService.getStatsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService"
}

**Additional Topics:** Progression and Economy, Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService.getVehicleForArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Progression and Economy, Equipment and Consumables, Vehicles

### battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService"
}

**Additional Topics:** Progression and Economy, Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService.isAddXPBonusApplied

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService"
}

**Additional Topics:** Progression and Economy, Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService.isAddXPBonusEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService"
}

**Additional Topics:** Progression and Economy, Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService.isCrewSameForArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Progression and Economy, Crew and Skills, Equipment and Consumables

### battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService.isXPToTManSameForArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic, Progression and Economy, Equipment and Consumables

### battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService.notifyBattleResultsPosted

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService"
}

**Additional Topics:** Progression and Economy, Battle Logic, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService.postResult

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService"
}

**Additional Topics:** Progression and Economy, Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService.requestEmblem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService"
}

**Additional Topics:** Progression and Economy, Battle Logic, Client-Server Communication, Equipment and Consumables

### battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService.requestResults

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService"
}

**Additional Topics:** Progression and Economy, Battle Logic, Client-Server Communication, Equipment and Consumables

### battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService.saveStatsSorting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusType, iconType, sortDirection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService"
}

**Additional Topics:** Progression and Economy, Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService.submitPlayerSatisfactionRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID, rating)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService"
}

**Additional Topics:** Progression and Economy, Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.R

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

**Additional Topics:** Progression and Economy, XML and Game Configuration, Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.RewardCurrencyTooltipView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_RewardCurrencyTooltipView__battleResults", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

**Additional Topics:** Progression and Economy, Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.RewardCurrencyTooltipView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.RewardCurrencyTooltipView"
}

**Additional Topics:** Progression and Economy, Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.RewardCurrencyTooltipView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.RewardCurrencyTooltipView"
}

**Additional Topics:** Progression and Economy, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.RewardCurrencyTooltipViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_initialize", 
    "dailyBonus", 
    "eventInfo", 
    "getCurrencyType", 
    "getDailyBonusType", 
    "getEventInfoType", 
    "getHasPremiumBonus", 
    "setCurrencyType", 
    "setHasPremiumBonus"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Progression and Economy, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.RewardCurrencyTooltipViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.RewardCurrencyTooltipViewModel"
}

**Additional Topics:** Progression and Economy, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.RewardCurrencyTooltipViewModel.dailyBonus

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.RewardCurrencyTooltipViewModel"
}

**Additional Topics:** Progression and Economy, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.RewardCurrencyTooltipViewModel.eventInfo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.RewardCurrencyTooltipViewModel"
}

**Additional Topics:** Progression and Economy, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.RewardCurrencyTooltipViewModel.getCurrencyType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.RewardCurrencyTooltipViewModel"
}

**Additional Topics:** Progression and Economy, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.RewardCurrencyTooltipViewModel.getDailyBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.RewardCurrencyTooltipViewModel"
}

**Additional Topics:** Progression and Economy, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.RewardCurrencyTooltipViewModel.getEventInfoType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.RewardCurrencyTooltipViewModel"
}

**Additional Topics:** Progression and Economy, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.RewardCurrencyTooltipViewModel.getHasPremiumBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.RewardCurrencyTooltipViewModel"
}

**Additional Topics:** Progression and Economy, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.RewardCurrencyTooltipViewModel.setCurrencyType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.RewardCurrencyTooltipViewModel"
}

**Additional Topics:** Progression and Economy, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.RewardCurrencyTooltipViewModel.setHasPremiumBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.RewardCurrencyTooltipViewModel"
}

**Additional Topics:** Progression and Economy, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewImpl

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

**Additional Topics:** Progression and Economy, Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewImpl"
}

**Additional Topics:** Progression and Economy

### battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewImpl"
}

**Additional Topics:** Progression and Economy, Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewImpl"
}

**Additional Topics:** Progression and Economy

### battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewImpl"
}

**Additional Topics:** Progression and Economy, Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewImpl"
}

**Additional Topics:** Progression and Economy, Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewImpl"
}

**Additional Topics:** Progression and Economy, Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewImpl"
}

**Additional Topics:** Progression and Economy, Battle Logic, Equipment and Consumables, Localization and Text

### battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewImpl"
}

**Additional Topics:** Progression and Economy, Battle Logic, Equipment and Consumables, Localization and Text

### battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewImpl"
}

**Additional Topics:** Progression and Economy, Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewImpl"
}

**Additional Topics:** Progression and Economy, Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewImpl"
}

**Additional Topics:** Progression and Economy, Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewImpl"
}

**Additional Topics:** Progression and Economy, Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewImpl"
}

**Additional Topics:** Progression and Economy, Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewImpl"
}

**Additional Topics:** Progression and Economy, Battle Logic, Equipment and Consumables

### battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewSettings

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

**Additional Topics:** Progression and Economy, Battle Logic, Equipment and Consumables, Resources and Configuration

### battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewSettings"
}

**Additional Topics:** Progression and Economy, Battle Logic, Equipment and Consumables, Resources and Configuration

### battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewSettings"
}

**Additional Topics:** Progression and Economy, Battle Logic, Equipment and Consumables, Resources and Configuration

### battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewSettings"
}

**Additional Topics:** Progression and Economy, Battle Logic, Equipment and Consumables, Resources and Configuration

### battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewSettings"
}

**Additional Topics:** Progression and Economy, Battle Logic, Battle Modes and Scenarios, Equipment and Consumables

### battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewSettings"
}

**Additional Topics:** Progression and Economy, Battle Logic, Equipment and Consumables, Resources and Configuration

### battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewSettings"
}

**Additional Topics:** Progression and Economy, Battle Logic, Equipment and Consumables, Resources and Configuration

### battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.setEventInfo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Progression and Economy, Battle Logic, Equipment and Consumables, Events and Handlers

## Relationships

- battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService.getPlayerSatisfactionRating (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService.isAddXPBonusEnabled (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService.notifyBattleResultsPosted (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService.getResultsVO (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService.fini (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService.isCrewSameForArena (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService.requestResults (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService.requestEmblem (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService.isAddXPBonusApplied (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService.areResultsPosted (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService.applyAdditionalBonus (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService.getAdditionalXPValue (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService.saveStatsSorting (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService.clear (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService.postResult (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService.init (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService.getVehicleForArena (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService.getStatsCtrl (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService.isXPToTManSameForArena (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.IBattleResultsService.submitPlayerSatisfactionRating (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.Currency - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.Currency - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.Currency.currencyExternalName (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.Currency - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.Currency.currencyInternalName (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.Currency - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.Currency.convertExternal (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.BRSections - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.CoinType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.CoinType - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.CoinType._member_type_ (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewSettings - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewSettings.sharedLayoutID (Runtime property descriptor)
- battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewSettings - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewSettings.layoutID (Runtime property descriptor)
- battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewSettings - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewSettings.clear (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewSettings - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewSettings.flags (Runtime property descriptor)
- battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewSettings - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewSettings.proxy (Runtime property descriptor)
- battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewSettings - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewSettings.model (Runtime property descriptor)
- battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewImpl - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewImpl._finalize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewImpl - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewImpl - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewImpl - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewImpl.createPopOver (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewImpl - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewImpl - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewImpl.createContextMenu (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewImpl - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewImpl.createPopOverContent (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewImpl - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewImpl - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewImpl._onLoading (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewImpl - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewImpl.createContextMenuContent (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewImpl - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewImpl.createToolTip (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewImpl - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewImpl._getPopOverLayer (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewImpl - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewImpl.createToolTipContent (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewImpl - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.RewardCurrencyTooltipViewModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.RewardCurrencyTooltipViewModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.RewardCurrencyTooltipViewModel.getDailyBonusType (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.RewardCurrencyTooltipViewModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.RewardCurrencyTooltipViewModel.getHasPremiumBonus (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.RewardCurrencyTooltipViewModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.RewardCurrencyTooltipViewModel._initialize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.RewardCurrencyTooltipViewModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.RewardCurrencyTooltipViewModel.getCurrencyType (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.RewardCurrencyTooltipViewModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.RewardCurrencyTooltipViewModel.getEventInfoType (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.RewardCurrencyTooltipViewModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.RewardCurrencyTooltipViewModel.setHasPremiumBonus (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.RewardCurrencyTooltipViewModel - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.RewardCurrencyTooltipViewModel.dailyBonus (Runtime property descriptor)
- battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.RewardCurrencyTooltipViewModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.RewardCurrencyTooltipViewModel.setCurrencyType (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.RewardCurrencyTooltipViewModel - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.RewardCurrencyTooltipViewModel.eventInfo (Runtime property descriptor)
- battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.RewardCurrencyTooltipView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.RewardCurrencyTooltipView - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.RewardCurrencyTooltipView._onLoading (Runtime class dictionary)
- battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.RewardCurrencyTooltipView - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.tooltips.reward_currency_tooltip_view.RewardCurrencyTooltipView.viewModel (Runtime property descriptor)