# holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip
- **Objects:** 77
- **Updated:** 2026-12-02 11:19:32

## Objects

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/tooltips/ny_economic_bonus_tooltip.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "EconomicBonusHelper", 
    "GuestsQuestsConfigHelper", 
    "GuestsQuestsTokens", 
    "HoEconomicBonusModel", 
    "HoEconomicBonusTooltipModel", 
    "NyEconomicBonusTooltip", 
    "R", 
    "ViewImpl", 
    "ViewSettings", 
    "absolute_import", 
    "getBonusTokensDependencies", 
    "toPrettyCumulativeBonusValue", 
    "toPrettySingleBonusValue", 
    "viewitems"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.EconomicBonusHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_EconomicBonusHelper__getBonuses", 
    "_EconomicBonusHelper__getBonusesDataByCounter", 
    "_EconomicBonusHelper__itemsCache", 
    "getBonusesDataByToken", 
    "getBonusesDataInventory", 
    "getMaxBonuses"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.EconomicBonusHelper._EconomicBonusHelper__getBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, counts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.EconomicBonusHelper"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.EconomicBonusHelper._EconomicBonusHelper__getBonusesDataByCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, counter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.EconomicBonusHelper"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.EconomicBonusHelper.getBonusesDataByToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tokenID, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.EconomicBonusHelper"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.EconomicBonusHelper.getBonusesDataInventory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.EconomicBonusHelper"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.EconomicBonusHelper.getMaxBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.EconomicBonusHelper"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_getGuestsActionQuests", 
    "_getTokensRewardCount", 
    "getAnimatedGuestQuests", 
    "getDecorationGuestQuests", 
    "getGuestNameByQuest", 
    "getGuestQuestByQuestID", 
    "getGuestsActionTokens", 
    "getHOGuestsQuestsConfig", 
    "getHOQuestsByGuest", 
    "getQuestActionToken", 
    "getQuestIndex", 
    "getQuestPrice", 
    "getQuestsIDs", 
    "getQuestsWithRewards", 
    "getStoryGuestQuests", 
    "hasAnyAvailableGuestQuest", 
    "hasQuestID", 
    "isQuestAvailable"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper._getGuestsActionQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper._getTokensRewardCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper.getAnimatedGuestQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, guestName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper.getDecorationGuestQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, guestName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper.getGuestNameByQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper.getGuestQuestByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper.getGuestsActionTokens

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper.getHOGuestsQuestsConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper.getHOQuestsByGuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, guestName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper.getQuestActionToken

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper.getQuestIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, guestQuest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper.getQuestPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, guestQuest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper.getQuestsIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper.getQuestsWithRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tokenIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper.getStoryGuestQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, guestName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper.hasAnyAvailableGuestQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, guestName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper.hasQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper.isQuestAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, guestQuest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsTokens

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "ACTION_TOKEN_PREFIX", 
    "ECONOMIC_GUESTS_TOKENS", 
    "GUESTS_ALL", 
    "GUEST_A", 
    "GUEST_ALL_COMPLETED", 
    "GUEST_A_COMPLETED", 
    "GUEST_DEPENDENCIES", 
    "GUEST_TOKEN", 
    "TOKEN_SACK_OWNER", 
    "generateDefaultActionToken", 
    "getGuestCompletedTokenName", 
    "getUIActionIconID", 
    "isActionToken"
  ], 
  "bases": [
    "holiday_ops_common.settings.GuestsQuestsConsts"
  ]
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsTokens.generateDefaultActionToken

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsTokens"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsTokens.getGuestCompletedTokenName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, guestName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsTokens"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsTokens.getUIActionIconID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsTokens"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsTokens.isActionToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsTokens"
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.HoEconomicBonusModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "getBonusName", 
    "getBonusValue", 
    "setBonusName", 
    "setBonusValue"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.HoEconomicBonusModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.HoEconomicBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.HoEconomicBonusModel.getBonusName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.HoEconomicBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.HoEconomicBonusModel.getBonusValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.HoEconomicBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.HoEconomicBonusModel.setBonusName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.HoEconomicBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.HoEconomicBonusModel.setBonusValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.HoEconomicBonusModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.HoEconomicBonusTooltipModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_initialize", 
    "getEconomicBonuses", 
    "getEconomicBonusesType", 
    "getIsMaxBonus", 
    "getTotalQuestsQuantity", 
    "setEconomicBonuses", 
    "setIsMaxBonus", 
    "setTotalQuestsQuantity"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.HoEconomicBonusTooltipModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.HoEconomicBonusTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.HoEconomicBonusTooltipModel.getEconomicBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.HoEconomicBonusTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.HoEconomicBonusTooltipModel.getEconomicBonusesType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.HoEconomicBonusTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.HoEconomicBonusTooltipModel.getIsMaxBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.HoEconomicBonusTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.HoEconomicBonusTooltipModel.getTotalQuestsQuantity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.HoEconomicBonusTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.HoEconomicBonusTooltipModel.setEconomicBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.HoEconomicBonusTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.HoEconomicBonusTooltipModel.setIsMaxBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.HoEconomicBonusTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.HoEconomicBonusTooltipModel.setTotalQuestsQuantity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.HoEconomicBonusTooltipModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.NyEconomicBonusTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_NyEconomicBonusTooltip__updateEconomicBonus", 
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

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.NyEconomicBonusTooltip._NyEconomicBonusTooltip__updateEconomicBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.NyEconomicBonusTooltip"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.NyEconomicBonusTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.NyEconomicBonusTooltip"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.NyEconomicBonusTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.NyEconomicBonusTooltip"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Resources and Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewImpl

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

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewImpl"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, parentWindow)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewImpl"
}

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewImpl._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewImpl._getPopOverLayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewImpl._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewImpl.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewImpl.createContextMenuContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewImpl.createPopOver

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewImpl.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewImpl.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewImpl.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewImpl.prepareBackportPopOverArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewImpl.prepareBackportTooltipArgs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewImpl"
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewSettings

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

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewSettings"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, XML and Game Configuration

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.getBonusTokensDependencies

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.toPrettyCumulativeBonusValue

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.toPrettySingleBonusValue

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

## Relationships

- holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.NyEconomicBonusTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.NyEconomicBonusTooltip - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.NyEconomicBonusTooltip._NyEconomicBonusTooltip__updateEconomicBonus (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.NyEconomicBonusTooltip - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.NyEconomicBonusTooltip._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.NyEconomicBonusTooltip - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.NyEconomicBonusTooltip.viewModel (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.EconomicBonusHelper - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.EconomicBonusHelper - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.EconomicBonusHelper.getBonusesDataInventory (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.EconomicBonusHelper - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.EconomicBonusHelper.getBonusesDataByToken (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.EconomicBonusHelper - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.EconomicBonusHelper._EconomicBonusHelper__getBonuses (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.EconomicBonusHelper - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.EconomicBonusHelper.getMaxBonuses (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.EconomicBonusHelper - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.EconomicBonusHelper._EconomicBonusHelper__getBonusesDataByCounter (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper.getDecorationGuestQuests (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper.getQuestsIDs (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper.getQuestActionToken (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper.getStoryGuestQuests (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper.isQuestAvailable (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper.hasAnyAvailableGuestQuest (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper.getQuestPrice (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper.getGuestNameByQuest (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper.getGuestQuestByQuestID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper.getGuestsActionTokens (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper.getHOQuestsByGuest (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper._getGuestsActionQuests (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper.getAnimatedGuestQuests (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper.getQuestsWithRewards (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper.hasQuestID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper.getHOGuestsQuestsConfig (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper.getQuestIndex (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsConfigHelper._getTokensRewardCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsTokens - **INHERITS** -> holiday_ops_common.settings.GuestsQuestsConsts (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsTokens - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsTokens.isActionToken (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsTokens - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsTokens.generateDefaultActionToken (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsTokens - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsTokens.getGuestCompletedTokenName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsTokens - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.GuestsQuestsTokens.getUIActionIconID (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.HoEconomicBonusModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.HoEconomicBonusModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.HoEconomicBonusModel.setBonusName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.HoEconomicBonusModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.HoEconomicBonusModel.getBonusName (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.HoEconomicBonusModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.HoEconomicBonusModel._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.HoEconomicBonusModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.HoEconomicBonusModel.setBonusValue (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.HoEconomicBonusModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.HoEconomicBonusModel.getBonusValue (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.HoEconomicBonusTooltipModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.HoEconomicBonusTooltipModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.HoEconomicBonusTooltipModel.setIsMaxBonus (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.HoEconomicBonusTooltipModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.HoEconomicBonusTooltipModel._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.HoEconomicBonusTooltipModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.HoEconomicBonusTooltipModel.setEconomicBonuses (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.HoEconomicBonusTooltipModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.HoEconomicBonusTooltipModel.getEconomicBonusesType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.HoEconomicBonusTooltipModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.HoEconomicBonusTooltipModel.getEconomicBonuses (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.HoEconomicBonusTooltipModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.HoEconomicBonusTooltipModel.getIsMaxBonus (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.HoEconomicBonusTooltipModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.HoEconomicBonusTooltipModel.getTotalQuestsQuantity (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.HoEconomicBonusTooltipModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.HoEconomicBonusTooltipModel.setTotalQuestsQuantity (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewSettings - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewSettings.sharedLayoutID (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewSettings - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewSettings.layoutID (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewSettings - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewSettings.clear (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewSettings - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewSettings.flags (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewSettings - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewSettings.proxy (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewSettings - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewSettings.model (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewImpl - **INHERITS** -> frameworks.wulf.view.view.View (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewImpl - **INHERITS** -> helpers.events_handler.EventsHandler (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewImpl - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewImpl - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewImpl._finalize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewImpl - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewImpl._ViewImpl__createAdvancedTooltipContentWindow (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewImpl - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewImpl.prepareBackportPopOverArgs (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewImpl - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewImpl.createPopOver (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewImpl - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewImpl._ViewImpl__createSpecialTooltipContentWindow (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewImpl - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewImpl.createContextMenu (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewImpl - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewImpl.createPopOverContent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewImpl - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewImpl.prepareBackportTooltipArgs (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewImpl - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewImpl._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewImpl - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewImpl.createContextMenuContent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewImpl - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewImpl.createToolTip (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewImpl - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewImpl._getPopOverLayer (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewImpl - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewImpl.createToolTipContent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewImpl - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.tooltips.ny_economic_bonus_tooltip.ViewImpl._ViewImpl__createBackportPopOverContent (Runtime class dictionary)