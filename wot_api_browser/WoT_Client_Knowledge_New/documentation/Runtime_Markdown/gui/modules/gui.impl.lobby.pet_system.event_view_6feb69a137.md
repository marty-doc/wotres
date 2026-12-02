# gui.impl.lobby.pet_system.event_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.pet_system.event_view
- **Objects:** 182
- **Updated:** 2026-12-02 11:12:59

## Objects

### gui.impl.lobby.pet_system.event_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/pet_system/event_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "BigWorld", 
    "CreditsBonus", 
    "EventView", 
    "EventViewModel", 
    "EventViewWindow", 
    "GoodiesBonus", 
    "ILobbyContext", 
    "IPetSystemController", 
    "ISystemMessages", 
    "ItemsBonus", 
    "PetEvent", 
    "R", 
    "SCH_CLIENT_MSG_TYPE", 
    "ViewComponent", 
    "WindowFlags", 
    "WindowImpl", 
    "WindowStatus", 
    "backport", 
    "dependency", 
    "getDefaultBonusPacker", 
    "getNonQuestBonuses", 
    "packBonusModelAndTooltipData", 
    "pet_constants", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.impl.lobby.pet_system.event_view.CreditsBonus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "getIcon", 
    "getIconLabel", 
    "getList", 
    "getTooltipIcon", 
    "hasIconFormat", 
    "wrapToItemsPack"
  ], 
  "bases": [
    "gui.server_events.bonuses.IntegralBonus"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration, Progression and Economy

### gui.impl.lobby.pet_system.event_view.CreditsBonus.getIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.event_view.CreditsBonus"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration, Progression and Economy

### gui.impl.lobby.pet_system.event_view.CreditsBonus.getIconLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.event_view.CreditsBonus"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration, Progression and Economy

### gui.impl.lobby.pet_system.event_view.CreditsBonus.getList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.event_view.CreditsBonus"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration, Progression and Economy

### gui.impl.lobby.pet_system.event_view.CreditsBonus.getTooltipIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.event_view.CreditsBonus"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration, Progression and Economy

### gui.impl.lobby.pet_system.event_view.CreditsBonus.hasIconFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.event_view.CreditsBonus"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration, Progression and Economy

### gui.impl.lobby.pet_system.event_view.CreditsBonus.wrapToItemsPack

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.event_view.CreditsBonus"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration, Progression and Economy

### gui.impl.lobby.pet_system.event_view.EventView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "LAYOUT_ID", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.pet_system.event_view.PetEvent"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.impl.lobby.pet_system.event_view.EventView._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.event_view.EventView"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.impl.lobby.pet_system.event_view.EventView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.event_view.EventView"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.impl.lobby.pet_system.event_view.EventViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_initialize", 
    "getEventId", 
    "getEventType", 
    "getRewards", 
    "getRewardsType", 
    "onClose", 
    "setEventId", 
    "setEventType", 
    "setRewards"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.impl.lobby.pet_system.event_view.EventViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.event_view.EventViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.impl.lobby.pet_system.event_view.EventViewModel.getEventId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.event_view.EventViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.impl.lobby.pet_system.event_view.EventViewModel.getEventType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.event_view.EventViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.impl.lobby.pet_system.event_view.EventViewModel.getRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.event_view.EventViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.impl.lobby.pet_system.event_view.EventViewModel.getRewardsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.event_view.EventViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.impl.lobby.pet_system.event_view.EventViewModel.setEventId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.event_view.EventViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.impl.lobby.pet_system.event_view.EventViewModel.setEventType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.event_view.EventViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.impl.lobby.pet_system.event_view.EventViewModel.setRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.event_view.EventViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.impl.lobby.pet_system.event_view.EventViewWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_onFocus", 
    "show"
  ], 
  "bases": [
    "gui.impl.pub.window_impl.WindowImpl"
  ]
}

### gui.impl.lobby.pet_system.event_view.EventViewWindow._onFocus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, focused)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.event_view.EventViewWindow"
}

### gui.impl.lobby.pet_system.event_view.EventViewWindow.show

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.event_view.EventViewWindow"
}

### gui.impl.lobby.pet_system.event_view.GoodiesBonus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "GOODIES", 
    "_GoodiesBonus__getCommonAwardsVOs", 
    "_GoodiesBonus__itemTooltip", 
    "_GoodiesBonus__makeBoosterVO", 
    "_getGoodies", 
    "_getWrappedBonusList", 
    "format", 
    "formattedList", 
    "getBoosters", 
    "getDemountKits", 
    "getDiscounts", 
    "getList", 
    "getMentoringLicenses", 
    "getRecertificationForms", 
    "getWrappedLootBoxesBonusList", 
    "goodiesCache", 
    "hasIconFormat", 
    "wrapToItemsPack"
  ], 
  "bases": [
    "gui.server_events.bonuses.SimpleBonus"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration, Store and Purchases

### gui.impl.lobby.pet_system.event_view.GoodiesBonus._GoodiesBonus__getCommonAwardsVOs

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.event_view.GoodiesBonus"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration, Store and Purchases

### gui.impl.lobby.pet_system.event_view.GoodiesBonus._GoodiesBonus__itemTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (booster)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.event_view.GoodiesBonus"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration, Store and Purchases

### gui.impl.lobby.pet_system.event_view.GoodiesBonus._GoodiesBonus__makeBoosterVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (booster)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.event_view.GoodiesBonus"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration, Store and Purchases

### gui.impl.lobby.pet_system.event_view.GoodiesBonus._getGoodies

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, goodieGetter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.event_view.GoodiesBonus"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration, Store and Purchases

### gui.impl.lobby.pet_system.event_view.GoodiesBonus._getWrappedBonusList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.event_view.GoodiesBonus"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration, Store and Purchases

### gui.impl.lobby.pet_system.event_view.GoodiesBonus.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.event_view.GoodiesBonus"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration, Store and Purchases

### gui.impl.lobby.pet_system.event_view.GoodiesBonus.formattedList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.event_view.GoodiesBonus"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration, Store and Purchases

### gui.impl.lobby.pet_system.event_view.GoodiesBonus.getBoosters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.event_view.GoodiesBonus"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration, Store and Purchases

### gui.impl.lobby.pet_system.event_view.GoodiesBonus.getDemountKits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.event_view.GoodiesBonus"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration, Store and Purchases

### gui.impl.lobby.pet_system.event_view.GoodiesBonus.getDiscounts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.event_view.GoodiesBonus"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration, Store and Purchases

### gui.impl.lobby.pet_system.event_view.GoodiesBonus.getList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.event_view.GoodiesBonus"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration, Store and Purchases

### gui.impl.lobby.pet_system.event_view.GoodiesBonus.getMentoringLicenses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.event_view.GoodiesBonus"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration, Store and Purchases

### gui.impl.lobby.pet_system.event_view.GoodiesBonus.getRecertificationForms

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.event_view.GoodiesBonus"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration, Store and Purchases

### gui.impl.lobby.pet_system.event_view.GoodiesBonus.getWrappedLootBoxesBonusList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.event_view.GoodiesBonus"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration, Store and Purchases

### gui.impl.lobby.pet_system.event_view.GoodiesBonus.hasIconFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.event_view.GoodiesBonus"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration, Store and Purchases

### gui.impl.lobby.pet_system.event_view.GoodiesBonus.wrapToItemsPack

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.event_view.GoodiesBonus"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration, Store and Purchases

### gui.impl.lobby.pet_system.event_view.ILobbyContext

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

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text, Platform and System Integration

### gui.impl.lobby.pet_system.event_view.ILobbyContext.addFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.event_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text, Platform and System Integration

### gui.impl.lobby.pet_system.event_view.ILobbyContext.addHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.event_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text, Platform and System Integration

### gui.impl.lobby.pet_system.event_view.ILobbyContext.addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.event_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text, Platform and System Integration

### gui.impl.lobby.pet_system.event_view.ILobbyContext.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.event_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text, Platform and System Integration

### gui.impl.lobby.pet_system.event_view.ILobbyContext.collectUiStats

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.event_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text, Platform and System Integration

### gui.impl.lobby.pet_system.event_view.ILobbyContext.deleteFightButtonConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.event_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text, Platform and System Integration

### gui.impl.lobby.pet_system.event_view.ILobbyContext.deleteHeaderNavigationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.event_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text, Platform and System Integration

### gui.impl.lobby.pet_system.event_view.ILobbyContext.deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, confirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.event_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text, Platform and System Integration

### gui.impl.lobby.pet_system.event_view.ILobbyContext.getArenaUniqueIDByClientID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clientArenaID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.event_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.pet_system.event_view.ILobbyContext.getBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.event_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Localization and Text

### gui.impl.lobby.pet_system.event_view.ILobbyContext.getClanAbbrev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, clanInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.event_view.ILobbyContext"
}

**Additional Topics:** Clans and Team Play, Equipment and Consumables, Events and Handlers, Localization and Text

### gui.impl.lobby.pet_system.event_view.ILobbyContext.getClientIDByArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.event_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Client-Server Communication, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.pet_system.event_view.ILobbyContext.getCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.event_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text, Platform and System Integration

### gui.impl.lobby.pet_system.event_view.ILobbyContext.getGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.event_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text, Platform and System Integration

### gui.impl.lobby.pet_system.event_view.ILobbyContext.getPeripheryName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.event_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text, Platform and System Integration

### gui.impl.lobby.pet_system.event_view.ILobbyContext.getPlayerFullName

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.event_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text, Platform and System Integration

### gui.impl.lobby.pet_system.event_view.ILobbyContext.getRegionCode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dbID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.event_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text, Platform and System Integration

### gui.impl.lobby.pet_system.event_view.ILobbyContext.getServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.event_view.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Localization and Text

### gui.impl.lobby.pet_system.event_view.ILobbyContext.isAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.event_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text, Platform and System Integration

### gui.impl.lobby.pet_system.event_view.ILobbyContext.isAnotherPeriphery

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, peripheryID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.event_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text, Platform and System Integration

### gui.impl.lobby.pet_system.event_view.ILobbyContext.isFightButtonPressPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.event_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text, Platform and System Integration

### gui.impl.lobby.pet_system.event_view.ILobbyContext.isHeaderNavigationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.event_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text, Platform and System Integration

### gui.impl.lobby.pet_system.event_view.ILobbyContext.isPeripheryAvailable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.event_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text, Platform and System Integration

### gui.impl.lobby.pet_system.event_view.ILobbyContext.isPlatoonCreationPossible

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.event_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text, Platform and System Integration

### gui.impl.lobby.pet_system.event_view.ILobbyContext.needLogUXEvents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.event_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text, Platform and System Integration

### gui.impl.lobby.pet_system.event_view.ILobbyContext.onAccountBecomePlayer

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.event_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text, Platform and System Integration

### gui.impl.lobby.pet_system.event_view.ILobbyContext.onAccountShowGUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.event_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text, Platform and System Integration

### gui.impl.lobby.pet_system.event_view.ILobbyContext.setAccountComplete

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isComplete)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.event_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text, Platform and System Integration

### gui.impl.lobby.pet_system.event_view.ILobbyContext.setCredentials

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, login, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.event_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text, Platform and System Integration

### gui.impl.lobby.pet_system.event_view.ILobbyContext.setServerSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, serverSettings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.event_view.ILobbyContext"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Localization and Text

### gui.impl.lobby.pet_system.event_view.ILobbyContext.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.event_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text, Platform and System Integration

### gui.impl.lobby.pet_system.event_view.ILobbyContext.updateBattlesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battlesCount, epicBattlesCount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.event_view.ILobbyContext"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Events and Handlers, Localization and Text

### gui.impl.lobby.pet_system.event_view.ILobbyContext.updateGuiCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.event_view.ILobbyContext"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Localization and Text, Platform and System Integration

### gui.impl.lobby.pet_system.event_view.IPetSystemController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 47, 
  "attribute_names": [
    "addPetDev", 
    "addSynergyDev", 
    "buyPet", 
    "canInteractInHangar", 
    "changePet", 
    "checkBonusCapsForPetBonus", 
    "commandSender", 
    "getActiveEvent", 
    "getActivePet", 
    "getAvailableBonuses", 
    "getAvailableNames", 
    "getBonusConfig", 
    "getGeneralConfig", 
    "getPetEventConfig", 
    "getPetIDInHangar", 
    "getPetSynergyConfig", 
    "getPetsConfig", 
    "getPetsPromoConfig", 
    "getStateBehavior", 
    "getUnlockedAndPromoPets", 
    "getUnlockedPets", 
    "haveActivePromotion", 
    "isEnabled", 
    "isFirstClickEnable", 
    "isInEventFullscreen", 
    "isInStorage", 
    "isPetInHangarPromoting", 
    "onStorageEntered", 
    "onStorageExited", 
    "onUpdateActivePet", 
    "onUpdateAppliedBonus", 
    "onUpdateCanInteractInHangar", 
    "onUpdateEventData", 
    "onUpdatePrefab", 
    "onUpdateSynergy", 
    "onUpdateUnlockedPetsIDs", 
    "petInHangar", 
    "petProxy", 
    "requester", 
    "selectActivePet", 
    "selectPetName", 
    "selectPetStateBehavior", 
    "sendFirstClick", 
    "showEventView", 
    "storageProxy"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.impl.lobby.pet_system.event_view.IPetSystemController.addPetDev

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, petID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.event_view.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.impl.lobby.pet_system.event_view.IPetSystemController.addSynergyDev

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.event_view.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.impl.lobby.pet_system.event_view.IPetSystemController.buyPet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, petID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.event_view.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.impl.lobby.pet_system.event_view.IPetSystemController.canInteractInHangar

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.event_view.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.pet_system.event_view.IPetSystemController.changePet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, petID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.event_view.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.impl.lobby.pet_system.event_view.IPetSystemController.checkBonusCapsForPetBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.event_view.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.impl.lobby.pet_system.event_view.IPetSystemController.commandSender

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.event_view.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.impl.lobby.pet_system.event_view.IPetSystemController.getActiveEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.event_view.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.impl.lobby.pet_system.event_view.IPetSystemController.getActivePet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.event_view.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.impl.lobby.pet_system.event_view.IPetSystemController.getAvailableBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.event_view.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.impl.lobby.pet_system.event_view.IPetSystemController.getAvailableNames

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.event_view.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.impl.lobby.pet_system.event_view.IPetSystemController.getBonusConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.event_view.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.impl.lobby.pet_system.event_view.IPetSystemController.getGeneralConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.event_view.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.impl.lobby.pet_system.event_view.IPetSystemController.getPetEventConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.event_view.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.impl.lobby.pet_system.event_view.IPetSystemController.getPetIDInHangar

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.event_view.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.pet_system.event_view.IPetSystemController.getPetSynergyConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.event_view.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.impl.lobby.pet_system.event_view.IPetSystemController.getPetsConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.event_view.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.impl.lobby.pet_system.event_view.IPetSystemController.getPetsPromoConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.event_view.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.impl.lobby.pet_system.event_view.IPetSystemController.getStateBehavior

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.event_view.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.impl.lobby.pet_system.event_view.IPetSystemController.getUnlockedAndPromoPets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.event_view.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.impl.lobby.pet_system.event_view.IPetSystemController.getUnlockedPets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.event_view.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.impl.lobby.pet_system.event_view.IPetSystemController.haveActivePromotion

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.event_view.IPetSystemController"
}

**Additional Topics:** Animation, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.pet_system.event_view.IPetSystemController.isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.event_view.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.impl.lobby.pet_system.event_view.IPetSystemController.isFirstClickEnable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.event_view.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.impl.lobby.pet_system.event_view.IPetSystemController.isInEventFullscreen

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.event_view.IPetSystemController"
}

### gui.impl.lobby.pet_system.event_view.IPetSystemController.isInStorage

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.event_view.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.impl.lobby.pet_system.event_view.IPetSystemController.isPetInHangarPromoting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.event_view.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.pet_system.event_view.IPetSystemController.onStorageEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.event_view.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.impl.lobby.pet_system.event_view.IPetSystemController.onStorageExited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.event_view.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.impl.lobby.pet_system.event_view.IPetSystemController.petInHangar

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.event_view.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Hangar and Garage

### gui.impl.lobby.pet_system.event_view.IPetSystemController.petProxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.event_view.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.impl.lobby.pet_system.event_view.IPetSystemController.requester

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.event_view.IPetSystemController"
}

**Additional Topics:** Client-Server Communication, Entities and Components, Equipment and Consumables, Events and Handlers

### gui.impl.lobby.pet_system.event_view.IPetSystemController.selectActivePet

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, petID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.event_view.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.impl.lobby.pet_system.event_view.IPetSystemController.selectPetName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, petID, nameID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.event_view.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.impl.lobby.pet_system.event_view.IPetSystemController.selectPetStateBehavior

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stateBehavior)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.event_view.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.impl.lobby.pet_system.event_view.IPetSystemController.sendFirstClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.event_view.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.impl.lobby.pet_system.event_view.IPetSystemController.showEventView

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.event_view.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.impl.lobby.pet_system.event_view.IPetSystemController.storageProxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.event_view.IPetSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.impl.lobby.pet_system.event_view.ISystemMessages

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "destroy", 
    "init", 
    "proto", 
    "pushI18nMessage", 
    "pushMessage"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.impl.lobby.pet_system.event_view.ISystemMessages.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.event_view.ISystemMessages"
}

**Additional Topics:** Damage and Destruction, Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.impl.lobby.pet_system.event_view.ISystemMessages.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.event_view.ISystemMessages"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.impl.lobby.pet_system.event_view.ISystemMessages.proto

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.event_view.ISystemMessages"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.impl.lobby.pet_system.event_view.ISystemMessages.pushI18nMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, key, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.event_view.ISystemMessages"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.impl.lobby.pet_system.event_view.ISystemMessages.pushMessage

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.event_view.ISystemMessages"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.impl.lobby.pet_system.event_view.ItemsBonus

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_ItemsBonus__getCommonAwardsVOs", 
    "_getWrappedBonusList", 
    "format", 
    "getItems", 
    "getLightViewModelData", 
    "getList", 
    "hasIconFormat", 
    "makeItemTooltip", 
    "wrapToItemsPack"
  ], 
  "bases": [
    "gui.server_events.bonuses.SimpleBonus"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.impl.lobby.pet_system.event_view.ItemsBonus._ItemsBonus__getCommonAwardsVOs

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.event_view.ItemsBonus"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.impl.lobby.pet_system.event_view.ItemsBonus._getWrappedBonusList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.event_view.ItemsBonus"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.impl.lobby.pet_system.event_view.ItemsBonus.format

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.event_view.ItemsBonus"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.impl.lobby.pet_system.event_view.ItemsBonus.getItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.event_view.ItemsBonus"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.impl.lobby.pet_system.event_view.ItemsBonus.getLightViewModelData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.event_view.ItemsBonus"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.impl.lobby.pet_system.event_view.ItemsBonus.getList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.event_view.ItemsBonus"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.impl.lobby.pet_system.event_view.ItemsBonus.hasIconFormat

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.event_view.ItemsBonus"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.impl.lobby.pet_system.event_view.ItemsBonus.makeItemTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.event_view.ItemsBonus"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.impl.lobby.pet_system.event_view.ItemsBonus.wrapToItemsPack

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.event_view.ItemsBonus"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.impl.lobby.pet_system.event_view.PetEvent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 25, 
  "attribute_names": [
    "LAYOUT_ID", 
    "_PetEvent__getRewards", 
    "_PetEvent__lobbyContext", 
    "_PetEvent__petController", 
    "_PetEvent__pushCreditsNotification", 
    "_PetEvent__pushGoodieNotification", 
    "_PetEvent__pushItemNotification", 
    "_PetEvent__systemMessages", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_getEvents", 
    "_onClose", 
    "_onLoading", 
    "_onServerSettingsChanged", 
    "_pushRewardNotification", 
    "_updateData", 
    "_updateRewards", 
    "createToolTip", 
    "getTooltipData"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.impl.lobby.pet_system.event_view.PetEvent._PetEvent__getRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (rewardsData)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.event_view.PetEvent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration, Progression and Economy

### gui.impl.lobby.pet_system.event_view.PetEvent._PetEvent__pushCreditsNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.event_view.PetEvent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration, Progression and Economy

### gui.impl.lobby.pet_system.event_view.PetEvent._PetEvent__pushGoodieNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.event_view.PetEvent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration, Social Features and Communication

### gui.impl.lobby.pet_system.event_view.PetEvent._PetEvent__pushItemNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.event_view.PetEvent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration, Social Features and Communication

### gui.impl.lobby.pet_system.event_view.PetEvent._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.event_view.PetEvent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.impl.lobby.pet_system.event_view.PetEvent._onClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.event_view.PetEvent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.impl.lobby.pet_system.event_view.PetEvent._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.event_view.PetEvent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.impl.lobby.pet_system.event_view.PetEvent._onServerSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.event_view.PetEvent"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.impl.lobby.pet_system.event_view.PetEvent._pushRewardNotification

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rewards)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.event_view.PetEvent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration, Progression and Economy

### gui.impl.lobby.pet_system.event_view.PetEvent._updateData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.event_view.PetEvent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.impl.lobby.pet_system.event_view.PetEvent._updateRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.event_view.PetEvent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration, Progression and Economy

### gui.impl.lobby.pet_system.event_view.PetEvent.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.event_view.PetEvent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.impl.lobby.pet_system.event_view.PetEvent.getTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.event_view.PetEvent"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.impl.lobby.pet_system.event_view.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.impl.lobby.pet_system.event_view.SCH_CLIENT_MSG_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 47, 
  "attribute_names": [
    "ACHIEVEMENTS20_EARNING_SM_TYPE", 
    "ACHIEVEMENTS20_SM_TYPE", 
    "ACTION_NOTIFY_TYPE", 
    "AOGAS_NOTIFY_TYPE", 
    "BATTLE_MATTERS_BATTLE_AWARD", 
    "BATTLE_MATTERS_TOKEN_AWARD", 
    "BLUEPRINTS_CONVERT_SALE", 
    "COLLECTOR20_REWARD_RECEIVED", 
    "COMP7_LIGHT_PROGRESSION_NOTIFICATIONS", 
    "FREE_XP_RESERVE_SWITCH", 
    "FUN_RANDOM_NOTIFICATIONS", 
    "FUN_RANDOM_PROGRESSION", 
    "GF_SM_TYPE", 
    "GRINCH_CONGRATULATIONS_MESSAGE", 
    "GRINCH_EVENT_PROGRESSION", 
    "GRINCH_EVENT_STATE", 
    "HO_COLLECTING_MESSAGE", 
    "HO_COLLECTION_REWARD_MESSAGE", 
    "HO_CURRENCY_FINANCIAL_OPERATION_MESSAGE", 
    "HO_EVENT_BUTTON_MESSAGE", 
    "HO_GUEST_QUEST_COMPLETED_MESSAGE", 
    "HO_RESOURCES_CONVERTED_MESSAGE", 
    "HO_SACK_BOUGHT_MESSAGE", 
    "INTEGRATED_AUCTION_LOST_RATE", 
    "KOREA_PARENTAL_CONTROL_TYPE", 
    "MAPBOX_EVENT_ENDED", 
    "MAPBOX_EVENT_STARTED", 
    "MAPBOX_PROGRESSION_REWARD", 
    "MAPBOX_SURVEY_AVAILABLE", 
    "MASTERY_PURCHASED_MESSAGE", 
    "PERSONAL_RESERVES_FIRST_LOGIN", 
    "PERSONAL_RESERVES_SOON_EXPIRATION", 
    "PET_SYSTEM_EVENT_CREDITS_AWARD", 
    "PET_SYSYEM_EVENT_ITEMS_AWARD", 
    "PREMIUM_ACCOUNT_EXPIRY_MSG", 
    "SACK_BUNDLE_REWARDS_MESSAGE", 
    "SYS_MSG_TYPE", 
    "TECH_TREE_ACTION_DISCOUNT", 
    "WINBACK_BATTLERESULTS_REWARD", 
    "WINBACK_SELECTABLE_REWARD", 
    "WOTPLUS_FEATURE_DISABLED", 
    "WOTPLUS_SUBSCRIPTION_UNLOCKED", 
    "WOTPLUS_SWITCH"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.impl.lobby.pet_system.event_view.ViewComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "_ViewComponent__constructChildFromFactory", 
    "_ViewComponent__onChildEnabledChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_constructChild", 
    "_finalize", 
    "_getChild", 
    "_getChildComponents", 
    "_getRoot", 
    "_initChildren", 
    "_onLoading", 
    "_prepareChild", 
    "_prepareChildren", 
    "_registerChild", 
    "_removeChildren", 
    "_setChild", 
    "_unregisterChild", 
    "dependencies", 
    "dependents", 
    "getChildByPosId", 
    "isEnabled", 
    "prepare", 
    "setEnabled"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### gui.impl.lobby.pet_system.event_view.ViewComponent._ViewComponent__constructChildFromFactory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resId, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.event_view.ViewComponent"
}

### gui.impl.lobby.pet_system.event_view.ViewComponent._ViewComponent__onChildEnabledChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.event_view.ViewComponent"
}

### gui.impl.lobby.pet_system.event_view.ViewComponent._constructChild

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.event_view.ViewComponent"
}

### gui.impl.lobby.pet_system.event_view.ViewComponent._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.event_view.ViewComponent"
}

### gui.impl.lobby.pet_system.event_view.ViewComponent._getChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.event_view.ViewComponent"
}

### gui.impl.lobby.pet_system.event_view.ViewComponent._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.event_view.ViewComponent"
}

### gui.impl.lobby.pet_system.event_view.ViewComponent._getRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.event_view.ViewComponent"
}

### gui.impl.lobby.pet_system.event_view.ViewComponent._initChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.event_view.ViewComponent"
}

### gui.impl.lobby.pet_system.event_view.ViewComponent._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.event_view.ViewComponent"
}

### gui.impl.lobby.pet_system.event_view.ViewComponent._prepareChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.event_view.ViewComponent"
}

### gui.impl.lobby.pet_system.event_view.ViewComponent._prepareChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.event_view.ViewComponent"
}

### gui.impl.lobby.pet_system.event_view.ViewComponent._registerChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.event_view.ViewComponent"
}

### gui.impl.lobby.pet_system.event_view.ViewComponent._removeChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.event_view.ViewComponent"
}

### gui.impl.lobby.pet_system.event_view.ViewComponent._setChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.event_view.ViewComponent"
}

### gui.impl.lobby.pet_system.event_view.ViewComponent._unregisterChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, destroy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.event_view.ViewComponent"
}

### gui.impl.lobby.pet_system.event_view.ViewComponent.dependencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.event_view.ViewComponent"
}

### gui.impl.lobby.pet_system.event_view.ViewComponent.dependents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.event_view.ViewComponent"
}

### gui.impl.lobby.pet_system.event_view.ViewComponent.getChildByPosId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.event_view.ViewComponent"
}

### gui.impl.lobby.pet_system.event_view.ViewComponent.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.event_view.ViewComponent"
}

### gui.impl.lobby.pet_system.event_view.ViewComponent.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.event_view.ViewComponent"
}

### gui.impl.lobby.pet_system.event_view.ViewComponent.setEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.event_view.ViewComponent"
}

### gui.impl.lobby.pet_system.event_view.WindowFlags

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

### gui.impl.lobby.pet_system.event_view.WindowImpl

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_onClosed", 
    "_onDecoratorReady", 
    "_onDecoratorReleased", 
    "_onMinimize", 
    "area", 
    "cascade", 
    "center", 
    "gui", 
    "move", 
    "windowModel"
  ], 
  "bases": [
    "frameworks.wulf.windows_system.window.Window"
  ]
}

### gui.impl.lobby.pet_system.event_view.WindowImpl._onClosed

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.event_view.WindowImpl"
}

### gui.impl.lobby.pet_system.event_view.WindowImpl._onDecoratorReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.event_view.WindowImpl"
}

### gui.impl.lobby.pet_system.event_view.WindowImpl._onDecoratorReleased

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.event_view.WindowImpl"
}

### gui.impl.lobby.pet_system.event_view.WindowImpl._onMinimize

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.event_view.WindowImpl"
}

### gui.impl.lobby.pet_system.event_view.WindowImpl.area

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.event_view.WindowImpl"
}

### gui.impl.lobby.pet_system.event_view.WindowImpl.cascade

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.event_view.WindowImpl"
}

### gui.impl.lobby.pet_system.event_view.WindowImpl.center

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.event_view.WindowImpl"
}

### gui.impl.lobby.pet_system.event_view.WindowImpl.move

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.pet_system.event_view.WindowImpl"
}

### gui.impl.lobby.pet_system.event_view.WindowImpl.windowModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.pet_system.event_view.WindowImpl"
}

### gui.impl.lobby.pet_system.event_view.WindowStatus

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

**Additional Topics:** Platform and System Integration

### gui.impl.lobby.pet_system.event_view.getDefaultBonusPacker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.impl.lobby.pet_system.event_view.getNonQuestBonuses

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Missions and Objectives, Platform and System Integration

### gui.impl.lobby.pet_system.event_view.packBonusModelAndTooltipData

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Platform and System Integration

## Relationships

- gui.impl.lobby.pet_system.event_view.GoodiesBonus - **INHERITS** -> gui.server_events.bonuses.SimpleBonus (Runtime class __bases__)
- gui.impl.lobby.pet_system.event_view.GoodiesBonus - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.event_view.GoodiesBonus.getWrappedLootBoxesBonusList (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.GoodiesBonus - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.event_view.GoodiesBonus.format (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.GoodiesBonus - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.event_view.GoodiesBonus.wrapToItemsPack (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.GoodiesBonus - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.event_view.GoodiesBonus.hasIconFormat (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.GoodiesBonus - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.event_view.GoodiesBonus.formattedList (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.GoodiesBonus - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.event_view.GoodiesBonus.getRecertificationForms (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.GoodiesBonus - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.event_view.GoodiesBonus.getMentoringLicenses (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.GoodiesBonus - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.event_view.GoodiesBonus._GoodiesBonus__itemTooltip (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.GoodiesBonus - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.event_view.GoodiesBonus._GoodiesBonus__makeBoosterVO (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.GoodiesBonus - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.event_view.GoodiesBonus.getBoosters (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.GoodiesBonus - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.event_view.GoodiesBonus.getDemountKits (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.GoodiesBonus - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.event_view.GoodiesBonus.getList (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.GoodiesBonus - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.event_view.GoodiesBonus._getWrappedBonusList (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.GoodiesBonus - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.event_view.GoodiesBonus.getDiscounts (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.GoodiesBonus - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.event_view.GoodiesBonus._GoodiesBonus__getCommonAwardsVOs (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.GoodiesBonus - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.event_view.GoodiesBonus._getGoodies (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.IPetSystemController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.pet_system.event_view.IPetSystemController - **DECLARES_PROPERTY** -> gui.impl.lobby.pet_system.event_view.IPetSystemController.storageProxy (Runtime property descriptor)
- gui.impl.lobby.pet_system.event_view.IPetSystemController - **DECLARES_PROPERTY** -> gui.impl.lobby.pet_system.event_view.IPetSystemController.petProxy (Runtime property descriptor)
- gui.impl.lobby.pet_system.event_view.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.event_view.IPetSystemController.getPetsPromoConfig (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.event_view.IPetSystemController.selectPetStateBehavior (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.IPetSystemController - **DECLARES_PROPERTY** -> gui.impl.lobby.pet_system.event_view.IPetSystemController.commandSender (Runtime property descriptor)
- gui.impl.lobby.pet_system.event_view.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.event_view.IPetSystemController.getStateBehavior (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.event_view.IPetSystemController.getAvailableBonuses (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.event_view.IPetSystemController.getActiveEvent (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.event_view.IPetSystemController.sendFirstClick (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.event_view.IPetSystemController.getUnlockedPets (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.IPetSystemController - **DECLARES_PROPERTY** -> gui.impl.lobby.pet_system.event_view.IPetSystemController.isEnabled (Runtime property descriptor)
- gui.impl.lobby.pet_system.event_view.IPetSystemController - **DECLARES_PROPERTY** -> gui.impl.lobby.pet_system.event_view.IPetSystemController.isInEventFullscreen (Runtime property descriptor)
- gui.impl.lobby.pet_system.event_view.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.event_view.IPetSystemController.haveActivePromotion (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.event_view.IPetSystemController.addPetDev (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.event_view.IPetSystemController.isFirstClickEnable (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.event_view.IPetSystemController.onStorageExited (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.event_view.IPetSystemController.onStorageEntered (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.event_view.IPetSystemController.getPetsConfig (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.event_view.IPetSystemController.getAvailableNames (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.event_view.IPetSystemController.showEventView (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.IPetSystemController - **DECLARES_PROPERTY** -> gui.impl.lobby.pet_system.event_view.IPetSystemController.canInteractInHangar (Runtime property descriptor)
- gui.impl.lobby.pet_system.event_view.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.event_view.IPetSystemController.getGeneralConfig (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.event_view.IPetSystemController.checkBonusCapsForPetBonus (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.event_view.IPetSystemController.buyPet (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.event_view.IPetSystemController.getPetIDInHangar (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.event_view.IPetSystemController.getBonusConfig (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.IPetSystemController - **DECLARES_PROPERTY** -> gui.impl.lobby.pet_system.event_view.IPetSystemController.requester (Runtime property descriptor)
- gui.impl.lobby.pet_system.event_view.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.event_view.IPetSystemController.getPetSynergyConfig (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.event_view.IPetSystemController.getActivePet (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.IPetSystemController - **DECLARES_PROPERTY** -> gui.impl.lobby.pet_system.event_view.IPetSystemController.petInHangar (Runtime property descriptor)
- gui.impl.lobby.pet_system.event_view.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.event_view.IPetSystemController.selectPetName (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.event_view.IPetSystemController.getUnlockedAndPromoPets (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.event_view.IPetSystemController.addSynergyDev (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.event_view.IPetSystemController.selectActivePet (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.event_view.IPetSystemController.getPetEventConfig (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.event_view.IPetSystemController.isPetInHangarPromoting (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.IPetSystemController - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.event_view.IPetSystemController.changePet (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.IPetSystemController - **DECLARES_PROPERTY** -> gui.impl.lobby.pet_system.event_view.IPetSystemController.isInStorage (Runtime property descriptor)
- gui.impl.lobby.pet_system.event_view - **IMPORTS** -> pet_system_common.pet_constants (Runtime module namespace reference)
- gui.impl.lobby.pet_system.event_view.CreditsBonus - **INHERITS** -> gui.server_events.bonuses.IntegralBonus (Runtime class __bases__)
- gui.impl.lobby.pet_system.event_view.CreditsBonus - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.event_view.CreditsBonus.getList (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.CreditsBonus - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.event_view.CreditsBonus.getIcon (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.CreditsBonus - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.event_view.CreditsBonus.wrapToItemsPack (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.CreditsBonus - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.event_view.CreditsBonus.getIconLabel (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.CreditsBonus - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.event_view.CreditsBonus.getTooltipIcon (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.CreditsBonus - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.event_view.CreditsBonus.hasIconFormat (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.WindowFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.pet_system.event_view.WindowImpl - **INHERITS** -> frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- gui.impl.lobby.pet_system.event_view.WindowImpl - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.event_view.WindowImpl._onClosed (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.WindowImpl - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.event_view.WindowImpl._onMinimize (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.WindowImpl - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.event_view.WindowImpl.center (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.WindowImpl - **DECLARES_PROPERTY** -> gui.impl.lobby.pet_system.event_view.WindowImpl.area (Runtime property descriptor)
- gui.impl.lobby.pet_system.event_view.WindowImpl - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.event_view.WindowImpl.move (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.WindowImpl - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.event_view.WindowImpl.cascade (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.WindowImpl - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.event_view.WindowImpl._onDecoratorReleased (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.WindowImpl - **DECLARES_PROPERTY** -> gui.impl.lobby.pet_system.event_view.WindowImpl.windowModel (Runtime property descriptor)
- gui.impl.lobby.pet_system.event_view.WindowImpl - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.event_view.WindowImpl._onDecoratorReady (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.ISystemMessages - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.pet_system.event_view.ISystemMessages - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.event_view.ISystemMessages.init (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.ISystemMessages - **DECLARES_PROPERTY** -> gui.impl.lobby.pet_system.event_view.ISystemMessages.proto (Runtime property descriptor)
- gui.impl.lobby.pet_system.event_view.ISystemMessages - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.event_view.ISystemMessages.destroy (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.ISystemMessages - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.event_view.ISystemMessages.pushMessage (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.ISystemMessages - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.event_view.ISystemMessages.pushI18nMessage (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.SCH_CLIENT_MSG_TYPE - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.pet_system.event_view.ViewComponent - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.pet_system.event_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.event_view.ViewComponent.setEnabled (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.event_view.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.event_view.ViewComponent._finalize (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.event_view.ViewComponent._initChildren (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.event_view.ViewComponent._prepareChild (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.ViewComponent - **DECLARES_PROPERTY** -> gui.impl.lobby.pet_system.event_view.ViewComponent.dependencies (Runtime property descriptor)
- gui.impl.lobby.pet_system.event_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.event_view.ViewComponent.getChildByPosId (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.event_view.ViewComponent._setChild (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.event_view.ViewComponent._registerChild (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.event_view.ViewComponent._constructChild (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.event_view.ViewComponent.prepare (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.event_view.ViewComponent._onLoading (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.event_view.ViewComponent._prepareChildren (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.event_view.ViewComponent._removeChildren (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.event_view.ViewComponent._getChildComponents (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.event_view.ViewComponent._unregisterChild (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.event_view.ViewComponent._getRoot (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.ViewComponent - **DECLARES_PROPERTY** -> gui.impl.lobby.pet_system.event_view.ViewComponent.dependents (Runtime property descriptor)
- gui.impl.lobby.pet_system.event_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.event_view.ViewComponent._getChild (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.event_view.ViewComponent.isEnabled (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.event_view.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.EventViewModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.pet_system.event_view.EventViewModel - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.event_view.EventViewModel.getEventType (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.EventViewModel - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.event_view.EventViewModel.getEventId (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.EventViewModel - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.event_view.EventViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.EventViewModel - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.event_view.EventViewModel.setEventType (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.EventViewModel - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.event_view.EventViewModel.setEventId (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.EventViewModel - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.event_view.EventViewModel.setRewards (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.EventViewModel - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.event_view.EventViewModel.getRewards (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.EventViewModel - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.event_view.EventViewModel.getRewardsType (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.EventViewWindow - **INHERITS** -> gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- gui.impl.lobby.pet_system.event_view.EventViewWindow - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.event_view.EventViewWindow.show (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.EventViewWindow - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.event_view.EventViewWindow._onFocus (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.WindowStatus - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.pet_system.event_view.EventView - **INHERITS** -> gui.impl.lobby.pet_system.event_view.PetEvent (Runtime class __bases__)
- gui.impl.lobby.pet_system.event_view.EventView - **DECLARES_PROPERTY** -> gui.impl.lobby.pet_system.event_view.EventView.viewModel (Runtime property descriptor)
- gui.impl.lobby.pet_system.event_view.EventView - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.event_view.EventView._getEvents (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.ItemsBonus - **INHERITS** -> gui.server_events.bonuses.SimpleBonus (Runtime class __bases__)
- gui.impl.lobby.pet_system.event_view.ItemsBonus - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.event_view.ItemsBonus.format (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.ItemsBonus - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.event_view.ItemsBonus._ItemsBonus__getCommonAwardsVOs (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.ItemsBonus - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.event_view.ItemsBonus.wrapToItemsPack (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.ItemsBonus - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.event_view.ItemsBonus.getList (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.ItemsBonus - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.event_view.ItemsBonus._getWrappedBonusList (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.ItemsBonus - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.event_view.ItemsBonus.hasIconFormat (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.ItemsBonus - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.event_view.ItemsBonus.getItems (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.ItemsBonus - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.event_view.ItemsBonus.getLightViewModelData (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.ItemsBonus - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.event_view.ItemsBonus.makeItemTooltip (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.PetEvent - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.pet_system.event_view.PetEvent - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.event_view.PetEvent._PetEvent__getRewards (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.PetEvent - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.event_view.PetEvent.getTooltipData (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.PetEvent - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.event_view.PetEvent._onClose (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.PetEvent - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.event_view.PetEvent._getEvents (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.PetEvent - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.event_view.PetEvent._PetEvent__pushGoodieNotification (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.PetEvent - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.event_view.PetEvent._PetEvent__pushItemNotification (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.PetEvent - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.event_view.PetEvent._PetEvent__pushCreditsNotification (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.PetEvent - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.event_view.PetEvent._onLoading (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.PetEvent - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.event_view.PetEvent._updateRewards (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.PetEvent - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.event_view.PetEvent.createToolTip (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.PetEvent - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.event_view.PetEvent._onServerSettingsChanged (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.PetEvent - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.event_view.PetEvent._updateData (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.PetEvent - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.event_view.PetEvent._pushRewardNotification (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.pet_system.event_view - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.pet_system.event_view - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.pet_system.event_view - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.impl.lobby.pet_system.event_view.ILobbyContext - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.pet_system.event_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.event_view.ILobbyContext.getCredentials (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.event_view.ILobbyContext.updateGuiCtx (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.event_view.ILobbyContext.getPlayerFullName (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.event_view.ILobbyContext.addHeaderNavigationConfirmator (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.event_view.ILobbyContext.getRegionCode (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.event_view.ILobbyContext.getServerSettings (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.ILobbyContext - **DECLARES_PROPERTY** -> gui.impl.lobby.pet_system.event_view.ILobbyContext.needLogUXEvents (Runtime property descriptor)
- gui.impl.lobby.pet_system.event_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.event_view.ILobbyContext.getClientIDByArenaUniqueID (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.event_view.ILobbyContext.addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.event_view.ILobbyContext.onAccountBecomePlayer (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.event_view.ILobbyContext.deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.event_view.ILobbyContext.deleteFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.event_view.ILobbyContext.isPeripheryAvailable (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.event_view.ILobbyContext.isAnotherPeriphery (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.event_view.ILobbyContext.onAccountShowGUI (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.event_view.ILobbyContext.isAccountComplete (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.event_view.ILobbyContext.addFightButtonConfirmator (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.event_view.ILobbyContext.getPeripheryName (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.event_view.ILobbyContext.setCredentials (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.event_view.ILobbyContext.isPlatoonCreationPossible (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.event_view.ILobbyContext.update (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.event_view.ILobbyContext.getClanAbbrev (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.event_view.ILobbyContext.isHeaderNavigationPossible (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.event_view.ILobbyContext.setServerSettings (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.event_view.ILobbyContext.setAccountComplete (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.event_view.ILobbyContext.updateBattlesCount (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.event_view.ILobbyContext.getBattlesCount (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.event_view.ILobbyContext.getArenaUniqueIDByClientID (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.event_view.ILobbyContext.clear (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.event_view.ILobbyContext.getGuiCtx (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.event_view.ILobbyContext.isFightButtonPressPossible (Runtime class dictionary)
- gui.impl.lobby.pet_system.event_view.ILobbyContext - **DECLARES_PROPERTY** -> gui.impl.lobby.pet_system.event_view.ILobbyContext.collectUiStats (Runtime property descriptor)
- gui.impl.lobby.pet_system.event_view.ILobbyContext - **DECLARES_METHOD** -> gui.impl.lobby.pet_system.event_view.ILobbyContext.deleteHeaderNavigationConfirmator (Runtime class dictionary)