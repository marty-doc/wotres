# comp7.gui.impl.lobby.rewards_selection_screen

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/comp7.gui.impl.lobby.rewards_selection_screen
- **Objects:** 96
- **Updated:** 2026-12-02 10:58:21

## Objects

### comp7.gui.impl.lobby.rewards_selection_screen

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7/scripts/client/comp7/gui/impl/lobby/rewards_selection_screen.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "COMP7_OFFER_YEARLY_REWARD_TOKEN_PREFIX", 
    "Comp7RewardsSelectionView", 
    "Comp7RewardsSelectionWindow", 
    "Comp7SelectableRewardManager", 
    "Comp7SelectableRewardType", 
    "Enum", 
    "IGuiLoader", 
    "LobbyWindow", 
    "MetaRootViews", 
    "R", 
    "RES_SUCCESS", 
    "RewardsSelectionScreenModel", 
    "SelectableRewardBase", 
    "SystemMessages", 
    "TABS_PRIORITY", 
    "WEEKLY_TAB_PARTIAL", 
    "WindowFlags", 
    "YEARLY_TAB_PARTIAL", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "getComp7OfferWeeklyQuestsRewardTokenPrefix", 
    "offerRewardCategoryToken", 
    "showComp7SelectedRewardsScreen", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_selection_screen.COMP7_OFFER_YEARLY_REWARD_TOKEN_PREFIX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

offer:comp7_6_yearly

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Store and Purchases

### comp7.gui.impl.lobby.rewards_selection_screen.Comp7RewardsSelectionView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_Comp7RewardsSelectionView__getSelectedMetaTabId", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getDefaultTab", 
    "_getRewardType", 
    "_getTypesSortKey", 
    "_helper", 
    "_processReceivedRewards"
  ], 
  "bases": [
    "gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase"
  ]
}

### comp7.gui.impl.lobby.rewards_selection_screen.Comp7RewardsSelectionView._Comp7RewardsSelectionView__getSelectedMetaTabId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.Comp7RewardsSelectionView"
}

### comp7.gui.impl.lobby.rewards_selection_screen.Comp7RewardsSelectionView._getDefaultTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.Comp7RewardsSelectionView"
}

### comp7.gui.impl.lobby.rewards_selection_screen.Comp7RewardsSelectionView._getRewardType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reward)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.Comp7RewardsSelectionView"
}

### comp7.gui.impl.lobby.rewards_selection_screen.Comp7RewardsSelectionView._getTypesSortKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.Comp7RewardsSelectionView"
}

### comp7.gui.impl.lobby.rewards_selection_screen.Comp7RewardsSelectionView._helper

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.Comp7RewardsSelectionView"
}

### comp7.gui.impl.lobby.rewards_selection_screen.Comp7RewardsSelectionView._processReceivedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.Comp7RewardsSelectionView"
}

### comp7.gui.impl.lobby.rewards_selection_screen.Comp7RewardsSelectionWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_Comp7RewardsSelectionWindow__rewardTokens", 
    "tokenCondition"
  ], 
  "bases": [
    "gui.impl.pub.lobby_window.LobbyWindow"
  ]
}

### comp7.gui.impl.lobby.rewards_selection_screen.Comp7RewardsSelectionWindow.tokenCondition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.Comp7RewardsSelectionWindow"
}

### comp7.gui.impl.lobby.rewards_selection_screen.Comp7SelectableRewardManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_Comp7SelectableRewardManager__getTokenGiftCount", 
    "_FEATURE", 
    "_offersDataProvider", 
    "getBonusOfferToken", 
    "getGiftCount", 
    "getGiftCountPerToken", 
    "getTabTooltipData"
  ], 
  "bases": [
    "gui.selectable_reward.common.SelectableRewardManager"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_selection_screen.Comp7SelectableRewardManager._Comp7SelectableRewardManager__getTokenGiftCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, token, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.Comp7SelectableRewardManager"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_selection_screen.Comp7SelectableRewardManager.getBonusOfferToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.Comp7SelectableRewardManager"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Store and Purchases

### comp7.gui.impl.lobby.rewards_selection_screen.Comp7SelectableRewardManager.getGiftCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.Comp7SelectableRewardManager"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_selection_screen.Comp7SelectableRewardManager.getGiftCountPerToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.Comp7SelectableRewardManager"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_selection_screen.Comp7SelectableRewardManager.getTabTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, selectableBonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.Comp7SelectableRewardManager"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_selection_screen.Comp7SelectableRewardType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "NONE", 
    "WEEKLY_QUESTS", 
    "YEARLY", 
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

### comp7.gui.impl.lobby.rewards_selection_screen.Comp7SelectableRewardType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.Comp7SelectableRewardType"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_selection_screen.Enum

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Generic enumeration.

    Derive from this class to define new enumerations.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_convert", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_selection_screen.Enum._convert

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.Enum"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_selection_screen.Enum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.Enum"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_selection_screen.IGuiLoader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "entitiesFactory", 
    "fini", 
    "formatters", 
    "init", 
    "layoutManager", 
    "resourceManager", 
    "scale", 
    "systemLocale", 
    "tutorial", 
    "uiLogger", 
    "windowsManager"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_selection_screen.IGuiLoader.entitiesFactory

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_selection_screen.IGuiLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_selection_screen.IGuiLoader.formatters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_selection_screen.IGuiLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_selection_screen.IGuiLoader.layoutManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_selection_screen.IGuiLoader.resourceManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Progression and Economy, Resources and Configuration

### comp7.gui.impl.lobby.rewards_selection_screen.IGuiLoader.scale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_selection_screen.IGuiLoader.systemLocale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text, Platform and System Integration

### comp7.gui.impl.lobby.rewards_selection_screen.IGuiLoader.tutorial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_selection_screen.IGuiLoader.uiLogger

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Logging and Diagnostics, Progression and Economy

### comp7.gui.impl.lobby.rewards_selection_screen.IGuiLoader.windowsManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.IGuiLoader"
}

### comp7.gui.impl.lobby.rewards_selection_screen.LobbyWindow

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

### comp7.gui.impl.lobby.rewards_selection_screen.LobbyWindow._LobbyWindow__loadedWindowPredicate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, window)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.LobbyWindow"
}

### comp7.gui.impl.lobby.rewards_selection_screen.LobbyWindow._getParent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, parent, content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.LobbyWindow"
}

### comp7.gui.impl.lobby.rewards_selection_screen.LobbyWindow.getInstances

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.LobbyWindow"
}

### comp7.gui.impl.lobby.rewards_selection_screen.MetaRootViews

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "LEADERBOARD", 
    "PROGRESSION", 
    "RANKREWARDS", 
    "SHOP", 
    "WEEKLYQUESTS", 
    "YEARLYREWARDS", 
    "YEARLYSTATISTICS", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.IntEnum"
  ]
}

### comp7.gui.impl.lobby.rewards_selection_screen.MetaRootViews._member_type_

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
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.MetaRootViews"
}

### comp7.gui.impl.lobby.rewards_selection_screen.R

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

### comp7.gui.impl.lobby.rewards_selection_screen.RES_SUCCESS

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_selection_screen.RewardsSelectionScreenModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_initialize"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.common.selectable_reward_base_model.SelectableRewardBaseModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_selection_screen.RewardsSelectionScreenModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.RewardsSelectionScreenModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 59, 
  "attribute_names": [
    "_SelectableRewardBase__addItemToOrder", 
    "_SelectableRewardBase__cart", 
    "_SelectableRewardBase__checkTabLimit", 
    "_SelectableRewardBase__createReward", 
    "_SelectableRewardBase__fillRewards", 
    "_SelectableRewardBase__fillTabs", 
    "_SelectableRewardBase__getName", 
    "_SelectableRewardBase__getTotalCount", 
    "_SelectableRewardBase__getTotalTabCount", 
    "_SelectableRewardBase__prepareRewardsData", 
    "_SelectableRewardBase__processRewards", 
    "_SelectableRewardBase__processTabs", 
    "_SelectableRewardBase__selectTab", 
    "_SelectableRewardBase__selectableRewards", 
    "_SelectableRewardBase__selectedTab", 
    "_SelectableRewardBase__tabs", 
    "_SelectableRewardBase__updateReward", 
    "_SelectableRewardBase__updateRewardViewModel", 
    "_SelectableRewardBase__updateRewardsState", 
    "_SelectableRewardBase__updateTabViewModel", 
    "_SelectableRewardBase__updateTotalCount", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getCart", 
    "_getDefaultTab", 
    "_getItemsSortKey", 
    "_getReceivedRewards", 
    "_getRewardType", 
    "_getRewardsInCartCount", 
    "_getTabs", 
    "_getTypesSortKey", 
    "_helper", 
    "_initialize", 
    "_iterSelectableBonus", 
    "_makeOrder", 
    "_onCloseClick", 
    "_onLoading", 
    "_onOkClick", 
    "_onRewardAdd", 
    "_onRewardReduce", 
    "_onTabClick", 
    "_packer", 
    "_processReceivedRewards", 
    "_setCart", 
    "_setTabs", 
    "_sortCart", 
    "_sortContent", 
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

### comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._SelectableRewardBase__addItemToOrder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, order, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._SelectableRewardBase__checkTabLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._SelectableRewardBase__createReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewards, rewardName, gift, giftID, selectableReward)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._SelectableRewardBase__fillRewards

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._SelectableRewardBase__fillTabs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._SelectableRewardBase__getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._SelectableRewardBase__getTotalCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._SelectableRewardBase__getTotalTabCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tabName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._SelectableRewardBase__prepareRewardsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tabName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._SelectableRewardBase__processRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Progression and Economy

### comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._SelectableRewardBase__processTabs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Progression and Economy

### comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._SelectableRewardBase__selectTab

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._SelectableRewardBase__updateReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (rewards, rewardName, gift, giftID, selectableReward)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._SelectableRewardBase__updateRewardViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase"
}

### comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._SelectableRewardBase__updateRewardsState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._SelectableRewardBase__updateTabViewModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tabName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase"
}

### comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._SelectableRewardBase__updateTotalCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._getCart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._getDefaultTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._getItemsSortKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tabName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._getReceivedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._getRewardType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reward)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._getRewardsInCartCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewardName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._getTabs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._getTypesSortKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._helper

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._iterSelectableBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cart)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._makeOrder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._onCloseClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._onOkClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._onRewardAdd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._onRewardReduce

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._onTabClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._processReceivedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Progression and Economy

### comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._setCart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cart)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._setTabs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tabs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._sortCart

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._sortContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase.getTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase"
}

### comp7.gui.impl.lobby.rewards_selection_screen.WEEKLY_TAB_PARTIAL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

weekly:

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_selection_screen.WindowFlags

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

### comp7.gui.impl.lobby.rewards_selection_screen.YEARLY_TAB_PARTIAL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

yearly:

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### comp7.gui.impl.lobby.rewards_selection_screen.getComp7OfferWeeklyQuestsRewardTokenPrefix

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Progression and Economy, Store and Purchases

### comp7.gui.impl.lobby.rewards_selection_screen.offerRewardCategoryToken

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (token, category)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Store and Purchases

### comp7.gui.impl.lobby.rewards_selection_screen.showComp7SelectedRewardsScreen

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

## Relationships

- comp7.gui.impl.lobby.rewards_selection_screen.Comp7RewardsSelectionWindow - **INHERITS** -> gui.impl.pub.lobby_window.LobbyWindow (Runtime class __bases__)
- comp7.gui.impl.lobby.rewards_selection_screen.Comp7RewardsSelectionWindow - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_selection_screen.Comp7RewardsSelectionWindow.tokenCondition (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_selection_screen.Comp7SelectableRewardManager - **INHERITS** -> gui.selectable_reward.common.SelectableRewardManager (Runtime class __bases__)
- comp7.gui.impl.lobby.rewards_selection_screen.Comp7SelectableRewardManager - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_selection_screen.Comp7SelectableRewardManager.getBonusOfferToken (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_selection_screen.Comp7SelectableRewardManager - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_selection_screen.Comp7SelectableRewardManager.getGiftCount (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_selection_screen.Comp7SelectableRewardManager - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_selection_screen.Comp7SelectableRewardManager.getTabTooltipData (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_selection_screen.Comp7SelectableRewardManager - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_selection_screen.Comp7SelectableRewardManager.getGiftCountPerToken (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_selection_screen.Comp7SelectableRewardManager - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_selection_screen.Comp7SelectableRewardManager._Comp7SelectableRewardManager__getTokenGiftCount (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_selection_screen - **IMPORTS** -> typing (Runtime module namespace reference)
- comp7.gui.impl.lobby.rewards_selection_screen.RewardsSelectionScreenModel - **INHERITS** -> gui.impl.gen.view_models.views.lobby.common.selectable_reward_base_model.SelectableRewardBaseModel (Runtime class __bases__)
- comp7.gui.impl.lobby.rewards_selection_screen.RewardsSelectionScreenModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_selection_screen.RewardsSelectionScreenModel._initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_selection_screen - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- comp7.gui.impl.lobby.rewards_selection_screen.WindowFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- comp7.gui.impl.lobby.rewards_selection_screen.IGuiLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.rewards_selection_screen.IGuiLoader - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.rewards_selection_screen.IGuiLoader.entitiesFactory (Runtime property descriptor)
- comp7.gui.impl.lobby.rewards_selection_screen.IGuiLoader - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.rewards_selection_screen.IGuiLoader.scale (Runtime property descriptor)
- comp7.gui.impl.lobby.rewards_selection_screen.IGuiLoader - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.rewards_selection_screen.IGuiLoader.resourceManager (Runtime property descriptor)
- comp7.gui.impl.lobby.rewards_selection_screen.IGuiLoader - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.rewards_selection_screen.IGuiLoader.uiLogger (Runtime property descriptor)
- comp7.gui.impl.lobby.rewards_selection_screen.IGuiLoader - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.rewards_selection_screen.IGuiLoader.formatters (Runtime property descriptor)
- comp7.gui.impl.lobby.rewards_selection_screen.IGuiLoader - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_selection_screen.IGuiLoader.fini (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_selection_screen.IGuiLoader - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_selection_screen.IGuiLoader.init (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_selection_screen.IGuiLoader - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.rewards_selection_screen.IGuiLoader.layoutManager (Runtime property descriptor)
- comp7.gui.impl.lobby.rewards_selection_screen.IGuiLoader - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.rewards_selection_screen.IGuiLoader.windowsManager (Runtime property descriptor)
- comp7.gui.impl.lobby.rewards_selection_screen.IGuiLoader - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.rewards_selection_screen.IGuiLoader.systemLocale (Runtime property descriptor)
- comp7.gui.impl.lobby.rewards_selection_screen.IGuiLoader - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.rewards_selection_screen.IGuiLoader.tutorial (Runtime property descriptor)
- comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._SelectableRewardBase__prepareRewardsData (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._SelectableRewardBase__updateTabViewModel (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._SelectableRewardBase__fillTabs (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._processReceivedRewards (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._SelectableRewardBase__updateRewardsState (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._SelectableRewardBase__updateTotalCount (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._onRewardAdd (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._getDefaultTab (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._SelectableRewardBase__getTotalCount (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._setCart (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._makeOrder (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._onOkClick (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._getCart (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._getTypesSortKey (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._iterSelectableBonus (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._SelectableRewardBase__addItemToOrder (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._SelectableRewardBase__getTotalTabCount (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._SelectableRewardBase__getName (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._onRewardReduce (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._sortContent (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase.createToolTip (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase.createToolTipContent (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._onCloseClick (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase.getTooltipData (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._SelectableRewardBase__processTabs (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._SelectableRewardBase__checkTabLimit (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._SelectableRewardBase__selectTab (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._getTabs (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._getRewardType (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._SelectableRewardBase__updateReward (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase - **DECLARES_PROPERTY** -> comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase.viewModel (Runtime property descriptor)
- comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._finalize (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._SelectableRewardBase__createReward (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._getReceivedRewards (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._SelectableRewardBase__updateRewardViewModel (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._onTabClick (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._setTabs (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._SelectableRewardBase__fillRewards (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._helper (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._onLoading (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._getRewardsInCartCount (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._getItemsSortKey (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._sortCart (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_selection_screen.SelectableRewardBase._SelectableRewardBase__processRewards (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_selection_screen.Comp7RewardsSelectionView - **INHERITS** -> gui.impl.lobby.common.selectable_reward_base.SelectableRewardBase (Runtime class __bases__)
- comp7.gui.impl.lobby.rewards_selection_screen.Comp7RewardsSelectionView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_selection_screen.Comp7RewardsSelectionView._helper (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_selection_screen.Comp7RewardsSelectionView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_selection_screen.Comp7RewardsSelectionView._processReceivedRewards (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_selection_screen.Comp7RewardsSelectionView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_selection_screen.Comp7RewardsSelectionView._getDefaultTab (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_selection_screen.Comp7RewardsSelectionView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_selection_screen.Comp7RewardsSelectionView._getRewardType (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_selection_screen.Comp7RewardsSelectionView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_selection_screen.Comp7RewardsSelectionView._Comp7RewardsSelectionView__getSelectedMetaTabId (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_selection_screen.Comp7RewardsSelectionView - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_selection_screen.Comp7RewardsSelectionView._getTypesSortKey (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_selection_screen - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- comp7.gui.impl.lobby.rewards_selection_screen.Enum - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- comp7.gui.impl.lobby.rewards_selection_screen.Enum - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_selection_screen.Enum._member_type_ (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_selection_screen.Enum - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_selection_screen.Enum._convert (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_selection_screen.MetaRootViews - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- comp7.gui.impl.lobby.rewards_selection_screen.MetaRootViews - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_selection_screen.MetaRootViews._member_type_ (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_selection_screen.LobbyWindow - **INHERITS** -> frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- comp7.gui.impl.lobby.rewards_selection_screen.LobbyWindow - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_selection_screen.LobbyWindow._getParent (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_selection_screen.LobbyWindow - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_selection_screen.LobbyWindow._LobbyWindow__loadedWindowPredicate (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_selection_screen.LobbyWindow - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_selection_screen.LobbyWindow.getInstances (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_selection_screen.Comp7SelectableRewardType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- comp7.gui.impl.lobby.rewards_selection_screen.Comp7SelectableRewardType - **DECLARES_METHOD** -> comp7.gui.impl.lobby.rewards_selection_screen.Comp7SelectableRewardType._member_type_ (Runtime class dictionary)
- comp7.gui.impl.lobby.rewards_selection_screen - **IMPORTS** -> gui.SystemMessages (Runtime module namespace reference)