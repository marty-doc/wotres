# gui.impl.lobby.lootbox_system.base.info_page

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.lootbox_system.base.info_page
- **Objects:** 167
- **Updated:** 2026-12-02 11:12:26

## Objects

### gui.impl.lobby.lootbox_system.base.info_page

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/lootbox_system/base/info_page.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 39, 
  "attribute_names": [
    "BoxModel", 
    "Enum", 
    "ILootBoxSystemController", 
    "InfoPage", 
    "InfoPageModel", 
    "InfoPageWindow", 
    "LOOT_BOXES_SELECTED_BOX", 
    "R", 
    "SlotModel", 
    "ViewComponent", 
    "ViewID", 
    "Views", 
    "Waiting", 
    "WindowFlags", 
    "WindowImpl", 
    "_InfoPageSetting", 
    "absolute_import", 
    "createBackportTooltipDecorator", 
    "createTooltipContentDecorator", 
    "dependency", 
    "fillIntsArray", 
    "first", 
    "getInfoPageSettings", 
    "getServerUTCTime", 
    "isCountryForShowingExternalLootList", 
    "isShopVisible", 
    "openExternalLootList", 
    "packBonusModelAndTooltipData", 
    "playInfopageEnterSound", 
    "playInfopageExitSound", 
    "replaceNoneKwargsModel", 
    "showItemPreview", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.info_page.BoxModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_initialize", 
    "getCategory", 
    "getCount", 
    "getCountToGuaranteed", 
    "getGuaranteedLimit", 
    "getRerollCurrency", 
    "getRerollPrices", 
    "getRerollPricesType", 
    "getSlots", 
    "getSlotsType", 
    "setCategory", 
    "setCount", 
    "setCountToGuaranteed", 
    "setGuaranteedLimit", 
    "setRerollCurrency", 
    "setRerollPrices", 
    "setSlots"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.info_page.BoxModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.BoxModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.info_page.BoxModel.getCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.BoxModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.info_page.BoxModel.getCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.BoxModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.info_page.BoxModel.getCountToGuaranteed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.BoxModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.info_page.BoxModel.getGuaranteedLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.BoxModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.info_page.BoxModel.getRerollCurrency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.BoxModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration, Progression and Economy

### gui.impl.lobby.lootbox_system.base.info_page.BoxModel.getRerollPrices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.BoxModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.info_page.BoxModel.getRerollPricesType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.BoxModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.info_page.BoxModel.getSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.BoxModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.info_page.BoxModel.getSlotsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.BoxModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.info_page.BoxModel.setCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.BoxModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.info_page.BoxModel.setCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.BoxModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.info_page.BoxModel.setCountToGuaranteed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.BoxModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.info_page.BoxModel.setGuaranteedLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.BoxModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.info_page.BoxModel.setRerollCurrency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.BoxModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration, Progression and Economy

### gui.impl.lobby.lootbox_system.base.info_page.BoxModel.setRerollPrices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.BoxModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.info_page.BoxModel.setSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.BoxModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.info_page.Enum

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

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.info_page.Enum._convert

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.Enum"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.info_page.Enum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.Enum"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "eventNames", 
    "getActiveBoxes", 
    "getActiveEvents", 
    "getActiveTime", 
    "getBox", 
    "getBoxInfo", 
    "getBoxInfoByCategory", 
    "getBoxes", 
    "getBoxesCount", 
    "getBoxesCountToGuaranteed", 
    "getBoxesIDs", 
    "getBoxesInfo", 
    "getBoxesPriority", 
    "getPendingRerollRewards", 
    "getSetting", 
    "getStatistics", 
    "isActive", 
    "isAvailable", 
    "isEnabled", 
    "isEnoughMoneyForReroll", 
    "isLootBoxesAvailable", 
    "mainEntryPoint", 
    "onBoxesAvailabilityChanged", 
    "onBoxesConfigUpdated", 
    "onBoxesCountChanged", 
    "onBoxesInfoUpdated", 
    "onBoxesUpdated", 
    "onStatusChanged", 
    "resetStatistics", 
    "setSetting", 
    "useStats"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController.eventNames

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController.getActiveBoxes

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController.getActiveEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController.getActiveTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController.getBox

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName, category)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController.getBoxInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, boxID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController.getBoxInfoByCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, boxCategory)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController.getBoxes

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController.getBoxesCount

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController.getBoxesCountToGuaranteed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, category)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController.getBoxesIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, boxType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController.getBoxesInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController.getBoxesPriority

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController.getPendingRerollRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName, category)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration, Progression and Economy

### gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController.getSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName, setting)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController.getStatistics

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController.isActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController.isEnoughMoneyForReroll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, box)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController.isLootBoxesAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController.mainEntryPoint

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController.resetStatistics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, boxIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController"
}

**Additional Topics:** Statistics and Analytics, Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController.setSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName, setting, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController.useStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.info_page.InfoPage

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "_InfoPage__baseWindowID", 
    "_InfoPage__fillChosenCategory", 
    "_InfoPage__lootBoxes", 
    "_InfoPage__onBoxesCountChange", 
    "_InfoPage__onClose", 
    "_InfoPage__onStatusChange", 
    "_InfoPage__showExternalLootList", 
    "_InfoPage__showIntroPage", 
    "_InfoPage__showPreview", 
    "_InfoPage__showShop", 
    "_InfoPage__sortedSlotsIDs", 
    "_InfoPage__updateBoxes", 
    "_InfoPage__updateCategory", 
    "_InfoPage__updateState", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getBonusPacker", 
    "_getEvents", 
    "_onLoaded", 
    "_onLoading", 
    "_setLootBox", 
    "_setLootBoxSlot", 
    "createToolTip", 
    "createToolTipContent", 
    "getTooltipData", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.info_page.InfoPage._InfoPage__fillChosenCategory

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.InfoPage"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.info_page.InfoPage._InfoPage__onBoxesCountChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.InfoPage"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.info_page.InfoPage._InfoPage__onClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.InfoPage"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.info_page.InfoPage._InfoPage__onStatusChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.InfoPage"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.info_page.InfoPage._InfoPage__showExternalLootList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.InfoPage"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.info_page.InfoPage._InfoPage__showIntroPage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.InfoPage"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.info_page.InfoPage._InfoPage__showPreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.InfoPage"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.info_page.InfoPage._InfoPage__showShop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.InfoPage"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Store and Purchases

### gui.impl.lobby.lootbox_system.base.info_page.InfoPage._InfoPage__sortedSlotsIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotsInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.InfoPage"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.info_page.InfoPage._InfoPage__updateBoxes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.InfoPage"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.info_page.InfoPage._InfoPage__updateCategory

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.InfoPage"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.info_page.InfoPage._InfoPage__updateState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.InfoPage"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.info_page.InfoPage._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.InfoPage"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.info_page.InfoPage._getBonusPacker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.InfoPage"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.info_page.InfoPage._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.InfoPage"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.info_page.InfoPage._onLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.InfoPage"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.info_page.InfoPage._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.InfoPage"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.info_page.InfoPage._setLootBox

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, box)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.InfoPage"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.info_page.InfoPage._setLootBoxSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, probability, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.InfoPage"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.info_page.InfoPage.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.InfoPage"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.info_page.InfoPage.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.InfoPage"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.info_page.InfoPage.getTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.InfoPage"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.info_page.InfoPage.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.InfoPage"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.info_page.InfoPageModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "_initialize", 
    "getBoxes", 
    "getBoxesType", 
    "getChosenCategory", 
    "getEventExpireTime", 
    "getEventName", 
    "getHasLootListLink", 
    "getHasShopButton", 
    "getHasVideoButton", 
    "onChosenCategory", 
    "onClose", 
    "onPreview", 
    "onShowLootList", 
    "onShowShop", 
    "onShowVideo", 
    "setBoxes", 
    "setChosenCategory", 
    "setEventExpireTime", 
    "setEventName", 
    "setHasLootListLink", 
    "setHasShopButton", 
    "setHasVideoButton"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.info_page.InfoPageModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.InfoPageModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.info_page.InfoPageModel.getBoxes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.InfoPageModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.info_page.InfoPageModel.getBoxesType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.InfoPageModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.info_page.InfoPageModel.getChosenCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.InfoPageModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.info_page.InfoPageModel.getEventExpireTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.InfoPageModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.info_page.InfoPageModel.getEventName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.InfoPageModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.info_page.InfoPageModel.getHasLootListLink

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.InfoPageModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.info_page.InfoPageModel.getHasShopButton

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.InfoPageModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration, Store and Purchases

### gui.impl.lobby.lootbox_system.base.info_page.InfoPageModel.getHasVideoButton

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.InfoPageModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.info_page.InfoPageModel.setBoxes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.InfoPageModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.info_page.InfoPageModel.setChosenCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.InfoPageModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.info_page.InfoPageModel.setEventExpireTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.InfoPageModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.info_page.InfoPageModel.setEventName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.InfoPageModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.info_page.InfoPageModel.setHasLootListLink

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.InfoPageModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.info_page.InfoPageModel.setHasShopButton

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.InfoPageModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration, Store and Purchases

### gui.impl.lobby.lootbox_system.base.info_page.InfoPageModel.setHasVideoButton

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.InfoPageModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.info_page.InfoPageWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.pub.window_impl.WindowImpl"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.info_page.LOOT_BOXES_SELECTED_BOX

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

lootBoxesSelectedBox

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.info_page.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Platform and System Integration, Resources and Configuration

### gui.impl.lobby.lootbox_system.base.info_page.SlotModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "bonuses", 
    "getBonusesType", 
    "getProbability", 
    "setProbability"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.info_page.SlotModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.SlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.info_page.SlotModel.bonuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.SlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.info_page.SlotModel.getBonusesType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.SlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.info_page.SlotModel.getProbability

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.SlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.info_page.SlotModel.setProbability

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.SlotModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.info_page.ViewComponent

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

### gui.impl.lobby.lootbox_system.base.info_page.ViewComponent._ViewComponent__constructChildFromFactory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resId, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.ViewComponent"
}

### gui.impl.lobby.lootbox_system.base.info_page.ViewComponent._ViewComponent__onChildEnabledChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.ViewComponent"
}

### gui.impl.lobby.lootbox_system.base.info_page.ViewComponent._constructChild

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.ViewComponent"
}

### gui.impl.lobby.lootbox_system.base.info_page.ViewComponent._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.ViewComponent"
}

### gui.impl.lobby.lootbox_system.base.info_page.ViewComponent._getChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.ViewComponent"
}

### gui.impl.lobby.lootbox_system.base.info_page.ViewComponent._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.ViewComponent"
}

### gui.impl.lobby.lootbox_system.base.info_page.ViewComponent._getRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.ViewComponent"
}

### gui.impl.lobby.lootbox_system.base.info_page.ViewComponent._initChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.ViewComponent"
}

### gui.impl.lobby.lootbox_system.base.info_page.ViewComponent._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.ViewComponent"
}

### gui.impl.lobby.lootbox_system.base.info_page.ViewComponent._prepareChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.ViewComponent"
}

### gui.impl.lobby.lootbox_system.base.info_page.ViewComponent._prepareChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.ViewComponent"
}

### gui.impl.lobby.lootbox_system.base.info_page.ViewComponent._registerChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.ViewComponent"
}

### gui.impl.lobby.lootbox_system.base.info_page.ViewComponent._removeChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.ViewComponent"
}

### gui.impl.lobby.lootbox_system.base.info_page.ViewComponent._setChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.ViewComponent"
}

### gui.impl.lobby.lootbox_system.base.info_page.ViewComponent._unregisterChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, destroy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.ViewComponent"
}

### gui.impl.lobby.lootbox_system.base.info_page.ViewComponent.dependencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.ViewComponent"
}

### gui.impl.lobby.lootbox_system.base.info_page.ViewComponent.dependents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.ViewComponent"
}

### gui.impl.lobby.lootbox_system.base.info_page.ViewComponent.getChildByPosId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.ViewComponent"
}

### gui.impl.lobby.lootbox_system.base.info_page.ViewComponent.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.ViewComponent"
}

### gui.impl.lobby.lootbox_system.base.info_page.ViewComponent.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.ViewComponent"
}

### gui.impl.lobby.lootbox_system.base.info_page.ViewComponent.setEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.ViewComponent"
}

### gui.impl.lobby.lootbox_system.base.info_page.ViewID

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "AUTOOPEN", 
    "INFO", 
    "INTRO", 
    "MAIN", 
    "SHOP", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.info_page.ViewID._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.ViewID"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.info_page.Views

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 1, 
  "attribute_names": [
    {
      "name": "_ViewsResolver__loaders", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "gui.lootbox_system.base.common._ViewsResolver"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.info_page.Waiting

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_Waiting__appLoader", 
    "_Waiting__getWaiting", 
    "cancelCallback", 
    "close", 
    "getSuspendedWaiting", 
    "getWaiting", 
    "getWaitingView", 
    "hide", 
    "isOpened", 
    "isResumeLocked", 
    "isSuspended", 
    "isVisible", 
    "resume", 
    "rollback", 
    "show", 
    "snapshort", 
    "suspend"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.info_page.Waiting._Waiting__getWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.Waiting"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.info_page.Waiting.cancelCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.Waiting"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.info_page.Waiting.close

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.Waiting"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.info_page.Waiting.getSuspendedWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.Waiting"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.info_page.Waiting.getWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.Waiting"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.info_page.Waiting.getWaitingView

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, overlapsUI)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.Waiting"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.info_page.Waiting.hide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, message)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.Waiting"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.info_page.Waiting.isOpened

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, msg)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.Waiting"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.info_page.Waiting.isResumeLocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.Waiting"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.info_page.Waiting.isSuspended

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.Waiting"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.info_page.Waiting.isVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.Waiting"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.info_page.Waiting.resume

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.Waiting"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.info_page.Waiting.rollback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.Waiting"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.info_page.Waiting.show

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.Waiting"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.info_page.Waiting.snapshort

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.Waiting"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.info_page.Waiting.suspend

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.Waiting"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.info_page.WindowFlags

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

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.info_page.WindowImpl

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

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.info_page.WindowImpl._onClosed

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.WindowImpl"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.info_page.WindowImpl._onDecoratorReady

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.WindowImpl"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Python API and Object Model

### gui.impl.lobby.lootbox_system.base.info_page.WindowImpl._onDecoratorReleased

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.WindowImpl"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Python API and Object Model

### gui.impl.lobby.lootbox_system.base.info_page.WindowImpl._onMinimize

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.WindowImpl"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.info_page.WindowImpl.area

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.WindowImpl"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.info_page.WindowImpl.cascade

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.WindowImpl"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.info_page.WindowImpl.center

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.WindowImpl"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.info_page.WindowImpl.move

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.WindowImpl"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.info_page.WindowImpl.windowModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page.WindowImpl"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.info_page._InfoPageSetting

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "VIDEO", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "__builtin__.str", 
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.info_page._InfoPageSetting._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

str(object='') -> string

Return a nice string representation of the object.
If the argument is a string, the return value is the same object.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.lootbox_system.base.info_page._InfoPageSetting"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.info_page.createBackportTooltipDecorator

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Python API and Object Model

### gui.impl.lobby.lootbox_system.base.info_page.createTooltipContentDecorator

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Python API and Object Model

### gui.impl.lobby.lootbox_system.base.info_page.fillIntsArray

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (numbers, array)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.info_page.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.info_page.getInfoPageSettings

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (eventName, setting)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Resources and Configuration, XML and Game Configuration

### gui.impl.lobby.lootbox_system.base.info_page.getServerUTCTime

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.info_page.isCountryForShowingExternalLootList

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.info_page.isShopVisible

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (eventName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Store and Purchases

### gui.impl.lobby.lootbox_system.base.info_page.openExternalLootList

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.info_page.packBonusModelAndTooltipData

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.info_page.playInfopageEnterSound

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (eventName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.info_page.playInfopageExitSound

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (eventName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Sound and Audio, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.info_page.replaceNoneKwargsModel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Platform and System Integration

### gui.impl.lobby.lootbox_system.base.info_page.showItemPreview

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration

## Relationships

- gui.impl.lobby.lootbox_system.base.info_page.InfoPageModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.info_page.InfoPageModel - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.info_page.InfoPageModel.setHasLootListLink (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.InfoPageModel - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.info_page.InfoPageModel.getHasShopButton (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.InfoPageModel - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.info_page.InfoPageModel.getEventExpireTime (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.InfoPageModel - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.info_page.InfoPageModel.getHasLootListLink (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.InfoPageModel - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.info_page.InfoPageModel.setEventName (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.InfoPageModel - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.info_page.InfoPageModel.getBoxesType (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.InfoPageModel - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.info_page.InfoPageModel.getEventName (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.InfoPageModel - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.info_page.InfoPageModel.setEventExpireTime (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.InfoPageModel - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.info_page.InfoPageModel.setHasVideoButton (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.InfoPageModel - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.info_page.InfoPageModel.setChosenCategory (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.InfoPageModel - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.info_page.InfoPageModel._initialize (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.InfoPageModel - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.info_page.InfoPageModel.getHasVideoButton (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.InfoPageModel - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.info_page.InfoPageModel.setHasShopButton (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.InfoPageModel - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.info_page.InfoPageModel.getChosenCategory (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.InfoPageModel - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.info_page.InfoPageModel.getBoxes (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.InfoPageModel - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.info_page.InfoPageModel.setBoxes (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.InfoPage - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.info_page.InfoPage - **DECLARES_PROPERTY** -> gui.impl.lobby.lootbox_system.base.info_page.InfoPage.viewModel (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.info_page.InfoPage - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.info_page.InfoPage._finalize (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.InfoPage - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.info_page.InfoPage._InfoPage__onBoxesCountChange (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.InfoPage - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.info_page.InfoPage._getBonusPacker (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.InfoPage - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.info_page.InfoPage._InfoPage__onStatusChange (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.InfoPage - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.info_page.InfoPage.getTooltipData (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.InfoPage - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.info_page.InfoPage._InfoPage__showPreview (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.InfoPage - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.info_page.InfoPage._getEvents (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.InfoPage - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.info_page.InfoPage._InfoPage__fillChosenCategory (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.InfoPage - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.info_page.InfoPage._InfoPage__onClose (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.InfoPage - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.info_page.InfoPage._setLootBox (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.InfoPage - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.info_page.InfoPage._InfoPage__updateCategory (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.InfoPage - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.info_page.InfoPage._InfoPage__updateState (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.InfoPage - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.info_page.InfoPage._onLoading (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.InfoPage - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.info_page.InfoPage.createToolTip (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.InfoPage - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.info_page.InfoPage.createToolTipContent (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.InfoPage - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.info_page.InfoPage._setLootBoxSlot (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.InfoPage - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.info_page.InfoPage._InfoPage__updateBoxes (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.InfoPage - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.info_page.InfoPage._InfoPage__showShop (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.InfoPage - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.info_page.InfoPage._InfoPage__showExternalLootList (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.InfoPage - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.info_page.InfoPage._InfoPage__sortedSlotsIDs (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.InfoPage - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.info_page.InfoPage._InfoPage__showIntroPage (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.InfoPage - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.info_page.InfoPage._onLoaded (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.WindowFlags - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.info_page.Waiting - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.info_page.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.info_page.Waiting.cancelCallback (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.info_page.Waiting.isOpened (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.info_page.Waiting.rollback (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.info_page.Waiting.show (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.info_page.Waiting.isResumeLocked (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.info_page.Waiting.snapshort (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.info_page.Waiting.close (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.info_page.Waiting.hide (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.info_page.Waiting.getSuspendedWaiting (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.info_page.Waiting.resume (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.info_page.Waiting.isSuspended (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.info_page.Waiting.isVisible (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.info_page.Waiting.suspend (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.info_page.Waiting.getWaiting (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.info_page.Waiting.getWaitingView (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.Waiting - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.info_page.Waiting._Waiting__getWaiting (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.WindowImpl - **INHERITS** -> frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.info_page.WindowImpl - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.info_page.WindowImpl._onClosed (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.WindowImpl - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.info_page.WindowImpl._onMinimize (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.WindowImpl - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.info_page.WindowImpl.center (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.WindowImpl - **DECLARES_PROPERTY** -> gui.impl.lobby.lootbox_system.base.info_page.WindowImpl.area (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.info_page.WindowImpl - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.info_page.WindowImpl.move (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.WindowImpl - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.info_page.WindowImpl.cascade (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.WindowImpl - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.info_page.WindowImpl._onDecoratorReleased (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.WindowImpl - **DECLARES_PROPERTY** -> gui.impl.lobby.lootbox_system.base.info_page.WindowImpl.windowModel (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.info_page.WindowImpl - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.info_page.WindowImpl._onDecoratorReady (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.ViewComponent - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.info_page.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.info_page.ViewComponent.setEnabled (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.info_page.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.info_page.ViewComponent._finalize (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.info_page.ViewComponent._initChildren (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.info_page.ViewComponent._prepareChild (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.ViewComponent - **DECLARES_PROPERTY** -> gui.impl.lobby.lootbox_system.base.info_page.ViewComponent.dependencies (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.info_page.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.info_page.ViewComponent.getChildByPosId (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.info_page.ViewComponent._setChild (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.info_page.ViewComponent._registerChild (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.info_page.ViewComponent._constructChild (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.info_page.ViewComponent.prepare (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.info_page.ViewComponent._onLoading (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.info_page.ViewComponent._prepareChildren (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.info_page.ViewComponent._removeChildren (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.info_page.ViewComponent._getChildComponents (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.info_page.ViewComponent._unregisterChild (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.info_page.ViewComponent._getRoot (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.ViewComponent - **DECLARES_PROPERTY** -> gui.impl.lobby.lootbox_system.base.info_page.ViewComponent.dependents (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.info_page.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.info_page.ViewComponent._getChild (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.info_page.ViewComponent.isEnabled (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.info_page.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController.useStats (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController.getActiveEvents (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController - **DECLARES_PROPERTY** -> gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController.eventNames (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController - **DECLARES_PROPERTY** -> gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController.isLootBoxesAvailable (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController.getBoxesInfo (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController.setSetting (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController.getBoxesIDs (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController.getBoxesCountToGuaranteed (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController.getPendingRerollRewards (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController.getBoxInfo (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController.getSetting (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController.getBoxes (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController.getBoxesCount (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController.getActiveTime (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController.getStatistics (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController.isEnoughMoneyForReroll (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController.getActiveBoxes (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController.isActive (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController - **DECLARES_PROPERTY** -> gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController.mainEntryPoint (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController.getBoxInfoByCategory (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController.getBox (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController.isAvailable (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController.resetStatistics (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController.isEnabled (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.info_page.ILootBoxSystemController.getBoxesPriority (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.BoxModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.info_page.BoxModel - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.info_page.BoxModel.setCategory (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.BoxModel - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.info_page.BoxModel.setRerollPrices (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.BoxModel - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.info_page.BoxModel.setCount (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.BoxModel - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.info_page.BoxModel.getRerollPricesType (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.BoxModel - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.info_page.BoxModel.getCountToGuaranteed (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.BoxModel - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.info_page.BoxModel.setRerollCurrency (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.BoxModel - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.info_page.BoxModel.getGuaranteedLimit (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.BoxModel - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.info_page.BoxModel.getSlotsType (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.BoxModel - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.info_page.BoxModel.getCount (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.BoxModel - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.info_page.BoxModel.getSlots (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.BoxModel - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.info_page.BoxModel.getCategory (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.BoxModel - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.info_page.BoxModel._initialize (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.BoxModel - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.info_page.BoxModel.setCountToGuaranteed (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.BoxModel - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.info_page.BoxModel.setSlots (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.BoxModel - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.info_page.BoxModel.setGuaranteedLimit (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.BoxModel - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.info_page.BoxModel.getRerollPrices (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.BoxModel - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.info_page.BoxModel.getRerollCurrency (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page - **EXPOSES_RUNTIME_INSTANCE** -> gui.lootbox_system.base.common._ViewsResolver (Instance found in module global namespace)
- gui.impl.lobby.lootbox_system.base.info_page._InfoPageSetting - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.info_page._InfoPageSetting - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.info_page._InfoPageSetting - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.info_page._InfoPageSetting._member_type_ (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.Enum - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.info_page.Enum - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.info_page.Enum._member_type_ (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.Enum - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.info_page.Enum._convert (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.lootbox_system.base.info_page.InfoPageWindow - **INHERITS** -> gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.info_page - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.lobby.lootbox_system.base.info_page.ViewID - **INHERITS** -> __builtin__.str (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.info_page.ViewID - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.info_page.ViewID - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.info_page.ViewID._member_type_ (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.SlotModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.lootbox_system.base.info_page.SlotModel - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.info_page.SlotModel.setProbability (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.SlotModel - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.info_page.SlotModel._initialize (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.SlotModel - **DECLARES_PROPERTY** -> gui.impl.lobby.lootbox_system.base.info_page.SlotModel.bonuses (Runtime property descriptor)
- gui.impl.lobby.lootbox_system.base.info_page.SlotModel - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.info_page.SlotModel.getBonusesType (Runtime class dictionary)
- gui.impl.lobby.lootbox_system.base.info_page.SlotModel - **DECLARES_METHOD** -> gui.impl.lobby.lootbox_system.base.info_page.SlotModel.getProbability (Runtime class dictionary)