# gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter
- **Objects:** 350
- **Updated:** 2026-12-02 11:12:00

## Objects

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/easy_tank_equip/easy_tank_equip_presenter.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 67, 
  "attribute_names": [
    "AsyncReturn", 
    "BackportTooltipWindow", 
    "BaseCard", 
    "BigWorld", 
    "CACHE_SYNC_REASON", 
    "CardInfo", 
    "CloseConfirmatorsHelper", 
    "ConsumablesCard", 
    "ConsumablesDataProvider", 
    "CrewCard", 
    "CrewDataProvider", 
    "Currency", 
    "EasyTankEquipApplyProcessor", 
    "EasyTankEquipBottomContent", 
    "EasyTankEquipLogger", 
    "EasyTankEquipParamContext", 
    "EasyTankEquipParamsPresenter", 
    "EasyTankEquipPresenter", 
    "EasyTankEquipViewModel", 
    "GUI_ITEM_TYPE", 
    "GUI_ITEM_TYPE_TO_PROPOSAL_MAP", 
    "IAppLoader", 
    "IEasyTankEquipController", 
    "IItemsCache", 
    "LOGGING_ITEMS_MAP", 
    "NamedTuple", 
    "OptDevicesCard", 
    "OptDevicesDataProvider", 
    "OrderedDict", 
    "PROVIDERS_PRIORITIES_MAP", 
    "ProposalModel", 
    "ProposalType", 
    "R", 
    "ShellsCard", 
    "ShellsDataProvider", 
    "StylesCard", 
    "StylesDataProvider", 
    "TYPE_CHECKING", 
    "TooltipConstants", 
    "Type", 
    "ViewComponent", 
    "ZERO_MONEY", 
    "_EasyTankEquipCloseConfirmatorsHelper", 
    "_logger", 
    "adisp_async", 
    "adisp_process", 
    "args2params", 
    "await_callback", 
    "createTooltipData", 
    "decorators", 
    "dependency", 
    "factory", 
    "g_currentVehicle", 
    "g_easyTankEquipCopyVehicle", 
    "logging", 
    "pushMessagesFromResult", 
    "shared_events", 
    "showHangar", 
    "weakref", 
    "wg_async", 
    "wg_await"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.AsyncReturn

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "value"
  ], 
  "bases": [
    "exceptions.StopIteration"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.BackportTooltipWindow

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

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.BaseCard

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_BaseCard__fillPresetsModels", 
    "_BaseCard__fillProposalModel", 
    "_getEvents", 
    "_getPreset", 
    "_onPresetsUpdated", 
    "_onPricesUpdated", 
    "_onSelect", 
    "_onSwitchPreset", 
    "finalize", 
    "initialize", 
    "updateModel", 
    "viewModel"
  ], 
  "bases": [
    "frameworks.wulf.view.submodel_presenter.SubModelPresenter"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.BaseCard._BaseCard__fillPresetsModels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.BaseCard"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.BaseCard._BaseCard__fillProposalModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.BaseCard"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.BaseCard._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.BaseCard"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.BaseCard._getPreset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.BaseCard"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.BaseCard._onPresetsUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.BaseCard"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.BaseCard._onPricesUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, balance)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.BaseCard"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.BaseCard._onSelect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.BaseCard"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.BaseCard._onSwitchPreset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.BaseCard"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.BaseCard.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.BaseCard"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.BaseCard.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.BaseCard"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.BaseCard.updateModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.BaseCard"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.BaseCard.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.BaseCard"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CACHE_SYNC_REASON

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "CLIENT_UPDATE", 
    "DOSSIER_RESYNC", 
    "INVENTORY_RESYNC", 
    "SHOP_RESYNC", 
    "SHOW_GUI", 
    "STATS_RESYNC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CardInfo

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

CardInfo(card, model)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_field_types", 
    "_fields", 
    "_make", 
    "_replace", 
    "card", 
    "model"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CardInfo._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CardInfo"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CardInfo._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new CardInfo object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CardInfo"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CardInfo._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new CardInfo object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CardInfo"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CardInfo.card

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CardInfo"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CardInfo.model

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CardInfo"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CloseConfirmatorsHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_CloseConfirmatorsHelper__closeConfirmator", 
    "_CloseConfirmatorsHelper__confirmEvent", 
    "_CloseConfirmatorsHelper__confirmHeaderNavigation", 
    "_CloseConfirmatorsHelper__confirmPlatoonCreation", 
    "_addPlatoonCreationConfirmator", 
    "_deletePlatoonCreationConfirmator", 
    "_lobbyContext", 
    "getRestrictedEvents", 
    "getRestrictedGuiImplViews", 
    "getRestrictedSfViews", 
    "start", 
    "stop"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CloseConfirmatorsHelper._CloseConfirmatorsHelper__confirmEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CloseConfirmatorsHelper"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CloseConfirmatorsHelper._CloseConfirmatorsHelper__confirmHeaderNavigation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CloseConfirmatorsHelper"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CloseConfirmatorsHelper._CloseConfirmatorsHelper__confirmPlatoonCreation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CloseConfirmatorsHelper"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CloseConfirmatorsHelper._addPlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CloseConfirmatorsHelper"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CloseConfirmatorsHelper._deletePlatoonCreationConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CloseConfirmatorsHelper"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CloseConfirmatorsHelper.getRestrictedEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CloseConfirmatorsHelper"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CloseConfirmatorsHelper.getRestrictedGuiImplViews

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CloseConfirmatorsHelper"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CloseConfirmatorsHelper.getRestrictedSfViews

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CloseConfirmatorsHelper"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CloseConfirmatorsHelper.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, closeConfirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CloseConfirmatorsHelper"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CloseConfirmatorsHelper.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CloseConfirmatorsHelper"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesCard

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getPreset"
  ], 
  "bases": [
    "gui.impl.lobby.easy_tank_equip.cards.base_card.BaseCard"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesCard._getPreset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesCard"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "DEFAULT_CONFIG", 
    "PRESETS_ORDER", 
    "REPLACE_CONSUMABLES_MAP", 
    "_ConsumablesDataProvider__addBuiltInConsumables", 
    "_ConsumablesDataProvider__cutPresetItems", 
    "_ConsumablesDataProvider__getConsumable", 
    "_ConsumablesDataProvider__getConsumablesPresetInfo", 
    "_ConsumablesDataProvider__getConsumablesPresetItems", 
    "_ConsumablesDataProvider__getConsumablesPresetsConfig", 
    "_ConsumablesDataProvider__getPresetsInfo", 
    "_ConsumablesDataProvider__getSlotInfo", 
    "_ConsumablesDataProvider__isConsumablesPresetInstalled", 
    "_ConsumablesDataProvider__itemsCache", 
    "_ConsumablesDataProvider__removeDuplicatePresets", 
    "_ConsumablesDataProvider__replaceConsumables", 
    "_ConsumablesDataProvider__setConsumablesPresets", 
    "_ConsumablesDataProvider__sortPresets", 
    "_getPresetDataForApplying", 
    "finalize", 
    "getCurrentPresetItemsIds", 
    "getPresets", 
    "initialize", 
    "revertChangesFromSelectedPreset", 
    "saveAccountSettings", 
    "setValuesFromCurrentPreset", 
    "swapSlots", 
    "updatePresets"
  ], 
  "bases": [
    "gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.BaseDataProvider"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider._ConsumablesDataProvider__addBuiltInConsumables

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider._ConsumablesDataProvider__cutPresetItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider._ConsumablesDataProvider__getConsumable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTags)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider._ConsumablesDataProvider__getConsumablesPresetInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, presetType, consumables)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider._ConsumablesDataProvider__getConsumablesPresetItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumables)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider._ConsumablesDataProvider__getConsumablesPresetsConfig

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider._ConsumablesDataProvider__getPresetsInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider._ConsumablesDataProvider__getSlotInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider._ConsumablesDataProvider__isConsumablesPresetInstalled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, consumables)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider._ConsumablesDataProvider__removeDuplicatePresets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider._ConsumablesDataProvider__replaceConsumables

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider._ConsumablesDataProvider__setConsumablesPresets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, presetConfig)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider._ConsumablesDataProvider__sortPresets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider._getPresetDataForApplying

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider.getCurrentPresetItemsIds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider.getPresets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider.revertChangesFromSelectedPreset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider.saveAccountSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider.setValuesFromCurrentPreset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider.swapSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, firstSlot, secondSlot)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider.updatePresets

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewCard

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getPreset", 
    "_onPricesUpdated"
  ], 
  "bases": [
    "gui.impl.lobby.easy_tank_equip.cards.base_card.BaseCard"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewCard._getPreset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewCard"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewCard._onPricesUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, balance)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewCard"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "EXPERIENCED_PRESET_NUMBER", 
    "NEW_CREW_PRESET_NUMBER", 
    "NEW_TANKMAN_INV_ID", 
    "PRESET_INDEXES", 
    "_CrewDataProvider__getExperiencedTankmen", 
    "_CrewDataProvider__getFilterByTankmanRoleCriteria", 
    "_CrewDataProvider__getFreeBerthsCount", 
    "_CrewDataProvider__getInitialFilterCriteria", 
    "_CrewDataProvider__getInventoryTankmen", 
    "_CrewDataProvider__getPresetInfo", 
    "_CrewDataProvider__getSortedTankmen", 
    "_CrewDataProvider__getSortedTankmenByRoles", 
    "_CrewDataProvider__getSortedTankmenForTTC", 
    "_CrewDataProvider__getTankmanCandidateForRole", 
    "_CrewDataProvider__hasNotSuitableTankmen", 
    "_CrewDataProvider__isEnoughBunksForPreset", 
    "_CrewDataProvider__isExperiencedPresetNeeded", 
    "_CrewDataProvider__isExperiencedTankmenPresetInstalled", 
    "_CrewDataProvider__itemsCache", 
    "_CrewDataProvider__itemsFactory", 
    "_CrewDataProvider__setTankmenForApplying", 
    "_CrewDataProvider__setTankmenPresets", 
    "_getPresetDataForApplying", 
    "finalize", 
    "getCurrentPresetItemsIds", 
    "getPresets", 
    "initialize", 
    "revertChangesFromSelectedPreset", 
    "setValuesFromCurrentPreset", 
    "swapSlots", 
    "updatePresets"
  ], 
  "bases": [
    "gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.BaseDataProvider"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider._CrewDataProvider__getExperiencedTankmen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider._CrewDataProvider__getFilterByTankmanRoleCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tankmanRole)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider._CrewDataProvider__getFreeBerthsCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider._CrewDataProvider__getInitialFilterCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider._CrewDataProvider__getInventoryTankmen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider._CrewDataProvider__getPresetInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, installed, presetType, presetIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider._CrewDataProvider__getSortedTankmen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, presetIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider._CrewDataProvider__getSortedTankmenByRoles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider._CrewDataProvider__getSortedTankmenForTTC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, presetIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider._CrewDataProvider__getTankmanCandidateForRole

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider._CrewDataProvider__hasNotSuitableTankmen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider._CrewDataProvider__isEnoughBunksForPreset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, presetIndex)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider._CrewDataProvider__isExperiencedPresetNeeded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider._CrewDataProvider__isExperiencedTankmenPresetInstalled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider._CrewDataProvider__setTankmenForApplying

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider._CrewDataProvider__setTankmenPresets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider._getPresetDataForApplying

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider.getCurrentPresetItemsIds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider.getPresets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider.revertChangesFromSelectedPreset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider.setValuesFromCurrentPreset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider.swapSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, firstSlot, secondSlot)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider.updatePresets

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.Currency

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

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.Currency.convertExternal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.Currency"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.Currency.currencyExternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.Currency"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.Currency.currencyInternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.Currency"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipApplyProcessor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_EasyTankEquipApplyProcessor__getApplyingConsumables", 
    "_EasyTankEquipApplyProcessor__getApplyingOptDevices", 
    "_EasyTankEquipApplyProcessor__getApplyingShells", 
    "_EasyTankEquipApplyProcessor__getApplyingStyle", 
    "_EasyTankEquipApplyProcessor__getEasyTankEquipData", 
    "_EasyTankEquipApplyProcessor__getOptDevicesForDemountKit", 
    "_EasyTankEquipApplyProcessor__getOptDevicesFreeDemount", 
    "_EasyTankEquipApplyProcessor__successHandlerForDemountedOptDevices", 
    "_EasyTankEquipApplyProcessor__successHandlerForEqs", 
    "_EasyTankEquipApplyProcessor__successHandlerForOptDevices", 
    "_EasyTankEquipApplyProcessor__successHandlerForShells", 
    "_EasyTankEquipApplyProcessor__successHandlerForStyle", 
    "_errorHandler", 
    "_request", 
    "_successHandler"
  ], 
  "bases": [
    "gui.shared.gui_items.processors.Processor"
  ]
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipApplyProcessor._EasyTankEquipApplyProcessor__getApplyingConsumables

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipApplyProcessor"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipApplyProcessor._EasyTankEquipApplyProcessor__getApplyingOptDevices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipApplyProcessor"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipApplyProcessor._EasyTankEquipApplyProcessor__getApplyingShells

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipApplyProcessor"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Platform and System Integration, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipApplyProcessor._EasyTankEquipApplyProcessor__getApplyingStyle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipApplyProcessor"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Platform and System Integration, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipApplyProcessor._EasyTankEquipApplyProcessor__getEasyTankEquipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipApplyProcessor"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipApplyProcessor._EasyTankEquipApplyProcessor__getOptDevicesForDemountKit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipApplyProcessor"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipApplyProcessor._EasyTankEquipApplyProcessor__getOptDevicesFreeDemount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipApplyProcessor"
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipApplyProcessor._EasyTankEquipApplyProcessor__successHandlerForDemountedOptDevices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, demountedOptDevices)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipApplyProcessor"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipApplyProcessor._EasyTankEquipApplyProcessor__successHandlerForEqs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eqs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipApplyProcessor"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipApplyProcessor._EasyTankEquipApplyProcessor__successHandlerForOptDevices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, optDevices)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipApplyProcessor"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipApplyProcessor._EasyTankEquipApplyProcessor__successHandlerForShells

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shells)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipApplyProcessor"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipApplyProcessor._EasyTankEquipApplyProcessor__successHandlerForStyle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipApplyProcessor"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, Platform and System Integration

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipApplyProcessor._errorHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipApplyProcessor"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipApplyProcessor._request

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, callback)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipApplyProcessor"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Missions and Objectives, Platform and System Integration

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipApplyProcessor._successHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipApplyProcessor"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Platform and System Integration, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipBottomContent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_EasyTankEquipBottomContent__getSelectedPresets", 
    "finalize", 
    "getTotalPrice", 
    "initialize", 
    "update", 
    "updatePrices"
  ], 
  "bases": [
    "frameworks.wulf.view.submodel_presenter.SubModelPresenter"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipBottomContent._EasyTankEquipBottomContent__getSelectedPresets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipBottomContent"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipBottomContent.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipBottomContent"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipBottomContent.getTotalPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipBottomContent"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipBottomContent.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipBottomContent"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipBottomContent.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipBottomContent"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipBottomContent.updatePrices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipBottomContent"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipLogger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "IDS_KEY", 
    "PRESET_NUMBER_KEY", 
    "STATUS_KEY", 
    "createCardInfo", 
    "onCancel", 
    "onSwapSlots", 
    "onSwitchPreset", 
    "onViewClose", 
    "onViewOpen"
  ], 
  "bases": [
    "uilogging.base.logger.MetricsLogger"
  ]
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipLogger.createCardInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, status, presetNumber, ids)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipLogger"
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipLogger.onCancel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipLogger"
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipLogger.onSwapSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proposalType, isDndUsed, firstSlotNumber, secondSlotNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipLogger"
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipLogger.onSwitchPreset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, proposalType, fromPresetNumber, toPresetNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipLogger"
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipLogger.onViewClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isApplyBtnClicked, info)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipLogger"
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipLogger.onViewOpen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, info)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipLogger"
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipParamContext

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "buildItem", 
    "getBonusExtractor", 
    "getComparator"
  ], 
  "bases": [
    "gui.shared.tooltips.contexts.HangarParamContext"
  ]
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipParamContext.buildItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipParamContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipParamContext.getBonusExtractor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, bonuses, paramName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipParamContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipParamContext.getComparator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipParamContext"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipParamsPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getAdvancedParamTooltip", 
    "_getChangedVehicle", 
    "_getComparator", 
    "_getTooltipID", 
    "_getVehicle", 
    "_isAdditionalValueEnabled", 
    "_isExtraParamEnabled", 
    "_onCacheResync", 
    "_onIgrTypeChanged"
  ], 
  "bases": [
    "gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipParamsPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipParamsPresenter"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipParamsPresenter._getAdvancedParamTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipParamsPresenter"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipParamsPresenter._getChangedVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipParamsPresenter"
}

**Additional Topics:** Vehicles, Equipment and Consumables

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipParamsPresenter._getComparator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipParamsPresenter"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipParamsPresenter._getTooltipID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipParamsPresenter"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipParamsPresenter._getVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipParamsPresenter"
}

**Additional Topics:** Vehicles, Equipment and Consumables

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipParamsPresenter._isAdditionalValueEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipParamsPresenter"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipParamsPresenter._isExtraParamEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipParamsPresenter"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipParamsPresenter._onCacheResync

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipParamsPresenter"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipParamsPresenter._onIgrTypeChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipParamsPresenter"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 51, 
  "attribute_names": [
    "_EasyTankEquipPresenter__appLoader", 
    "_EasyTankEquipPresenter__apply", 
    "_EasyTankEquipPresenter__applyCrew", 
    "_EasyTankEquipPresenter__applyEasyTankEquipPresets", 
    "_EasyTankEquipPresenter__clear", 
    "_EasyTankEquipPresenter__clearProposal", 
    "_EasyTankEquipPresenter__closeConfirmator", 
    "_EasyTankEquipPresenter__createSpecialTooltip", 
    "_EasyTankEquipPresenter__easyTankEquipCtrl", 
    "_EasyTankEquipPresenter__finalizeBottomContent", 
    "_EasyTankEquipPresenter__finalizeCards", 
    "_EasyTankEquipPresenter__finalizeProviders", 
    "_EasyTankEquipPresenter__getCardsLogInfo", 
    "_EasyTankEquipPresenter__getCrewPresetDataForApplying", 
    "_EasyTankEquipPresenter__getPresetsDataForApplying", 
    "_EasyTankEquipPresenter__initializeBottomContent", 
    "_EasyTankEquipPresenter__initializeCards", 
    "_EasyTankEquipPresenter__initializeProviders", 
    "_EasyTankEquipPresenter__itemsCache", 
    "_EasyTankEquipPresenter__onClose", 
    "_EasyTankEquipPresenter__onDealPanelCancelled", 
    "_EasyTankEquipPresenter__onDealPanelConfirmed", 
    "_EasyTankEquipPresenter__onExit", 
    "_EasyTankEquipPresenter__onInventoryUpdate", 
    "_EasyTankEquipPresenter__onItemsCacheSyncCompleted", 
    "_EasyTankEquipPresenter__onMoneyUpdated", 
    "_EasyTankEquipPresenter__onSelectProposal", 
    "_EasyTankEquipPresenter__onSettingsChange", 
    "_EasyTankEquipPresenter__onSwapSlots", 
    "_EasyTankEquipPresenter__onSwitchPreset", 
    "_EasyTankEquipPresenter__saveAccountSettings", 
    "_EasyTankEquipPresenter__update", 
    "_EasyTankEquipPresenter__updateCardsBalances", 
    "_EasyTankEquipPresenter__updateDealPanelPrices", 
    "_EasyTankEquipPresenter__updateTTC", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getCallbacks", 
    "_getEvents", 
    "copyVehicle", 
    "createToolTip", 
    "onEntered", 
    "onExit", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter._EasyTankEquipPresenter__apply

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter._EasyTankEquipPresenter__applyCrew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, crew)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter._EasyTankEquipPresenter__applyEasyTankEquipPresets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter._EasyTankEquipPresenter__clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter._EasyTankEquipPresenter__clearProposal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter._EasyTankEquipPresenter__closeConfirmator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter._EasyTankEquipPresenter__createSpecialTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tooltipId, specialArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter._EasyTankEquipPresenter__finalizeBottomContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter._EasyTankEquipPresenter__finalizeCards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter._EasyTankEquipPresenter__finalizeProviders

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter._EasyTankEquipPresenter__getCardsLogInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter._EasyTankEquipPresenter__getCrewPresetDataForApplying

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter._EasyTankEquipPresenter__getPresetsDataForApplying

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter._EasyTankEquipPresenter__initializeBottomContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter._EasyTankEquipPresenter__initializeCards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter._EasyTankEquipPresenter__initializeProviders

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter._EasyTankEquipPresenter__onClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter._EasyTankEquipPresenter__onDealPanelCancelled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter._EasyTankEquipPresenter__onDealPanelConfirmed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter._EasyTankEquipPresenter__onExit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter._EasyTankEquipPresenter__onInventoryUpdate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter._EasyTankEquipPresenter__onItemsCacheSyncCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reason, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter._EasyTankEquipPresenter__onMoneyUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter._EasyTankEquipPresenter__onSelectProposal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter._EasyTankEquipPresenter__onSettingsChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter._EasyTankEquipPresenter__onSwapSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter._EasyTankEquipPresenter__onSwitchPreset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter._EasyTankEquipPresenter__saveAccountSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter._EasyTankEquipPresenter__update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter._EasyTankEquipPresenter__updateCardsBalances

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter._EasyTankEquipPresenter__updateDealPanelPrices

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter._EasyTankEquipPresenter__updateTTC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter._getCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter.copyVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter"
}

**Additional Topics:** Vehicles, Equipment and Consumables

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter.onEntered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter.onExit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipViewModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_initialize", 
    "consumablesProposal", 
    "crewProposal", 
    "dealPanel", 
    "getConsumablesProposalType", 
    "getCrewProposalType", 
    "getDealPanelType", 
    "getOptDevicesProposalType", 
    "getShellsProposalType", 
    "getStyleProposalType", 
    "onClose", 
    "onSelectProposal", 
    "onSwapSlots", 
    "onSwitchPreset", 
    "optDevicesProposal", 
    "shellsProposal", 
    "styleProposal"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipViewModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipViewModel.consumablesProposal

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipViewModel"
}

**Additional Topics:** Equipment and Consumables, Battle Modes and Scenarios, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipViewModel.crewProposal

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipViewModel.dealPanel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipViewModel"
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipViewModel.getConsumablesProposalType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipViewModel"
}

**Additional Topics:** Equipment and Consumables, Battle Modes and Scenarios, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipViewModel.getCrewProposalType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipViewModel.getDealPanelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipViewModel"
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipViewModel.getOptDevicesProposalType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipViewModel"
}

**Additional Topics:** Equipment and Consumables, Battle Modes and Scenarios, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipViewModel.getShellsProposalType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipViewModel"
}

**Additional Topics:** Ballistics and Shells, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipViewModel.getStyleProposalType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipViewModel.optDevicesProposal

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipViewModel"
}

**Additional Topics:** Equipment and Consumables, Battle Modes and Scenarios, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipViewModel.shellsProposal

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipViewModel"
}

**Additional Topics:** Ballistics and Shells, Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipViewModel.styleProposal

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipViewModel"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.GUI_ITEM_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 55, 
  "attribute_names": [
    "ACCOUNT_DOSSIER", 
    "ACHIEVEMENT", 
    "ARTEFACTS", 
    "ATTACHMENT", 
    "ATTACHMENT_TYPES", 
    "BADGE", 
    "BATTLE_ABILITY", 
    "BATTLE_BOOSTER", 
    "CAMOUFLAGE", 
    "CHASSIS", 
    "COMMON", 
    "COMMON_C11NS", 
    "COMMON_C11N_COMPATIBLE_WITH_3D_STYLES", 
    "CREW_BOOKS", 
    "CREW_SKINS", 
    "CUSTOMIZATION", 
    "CUSTOMIZATIONS", 
    "CUSTOMIZATIONS_WITHOUT_STYLE", 
    "DECAL", 
    "DEMOUNT_KIT", 
    "EMBLEM", 
    "ENGINE", 
    "EQUIPMENT", 
    "FUEL_TANK", 
    "GUI", 
    "GUN", 
    "INSCRIPTION", 
    "INSIGNIA", 
    "LOOT_BOX", 
    "MENTORING_LICENSE", 
    "MODIFICATION", 
    "MODULE_MECHANIC", 
    "OPTIONALDEVICE", 
    "OUTFIT", 
    "PAINT", 
    "PERSONAL_NUMBER", 
    "PROJECTION_DECAL", 
    "RADIO", 
    "RECERTIFICATION_FORM", 
    "SEQUENCE", 
    "SHELL", 
    "SKILL", 
    "STAT_TRACKER", 
    "STYLE", 
    "TANKMAN", 
    "TANKMAN_DOSSIER", 
    "TURRET", 
    "VEHICLE", 
    "VEHICLE_COMPONENTS", 
    "VEHICLE_DOSSIER", 
    "VEHICLE_MECHANIC", 
    "VEHICLE_MODULES", 
    "VEH_POST_PROGRESSION"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "attachCursor", 
    "changeSpace", 
    "createBattle", 
    "createLobby", 
    "destroyBattle", 
    "destroyLobby", 
    "detachCursor", 
    "fini", 
    "getApp", 
    "getAppStateID", 
    "getDefBattleApp", 
    "getDefLobbyApp", 
    "getSpaceID", 
    "getWaitingWorker", 
    "handleKey", 
    "init", 
    "onGUIInitialized", 
    "onGUISpaceBeforeEnter", 
    "onGUISpaceEntered", 
    "onGUISpaceLeft", 
    "showLobby", 
    "switchAccountEntity", 
    "syncCursor"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader.attachCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader.changeSpace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, space)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader.createBattle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader.createLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader.destroyBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Damage and Destruction, Equipment and Consumables

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader.destroyLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader"
}

**Additional Topics:** Crew and Skills, Damage and Destruction, Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader.detachCursor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader.getApp

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader.getAppStateID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader.getDefBattleApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader"
}

**Additional Topics:** Battle Logic, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader.getDefLobbyApp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader.getSpaceID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader"
}

**Additional Topics:** BigWorld Engine, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader.getWaitingWorker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader.handleKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appNS, isDown, key, mods)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, appFactory)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader.showLobby

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader.switchAccountEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader"
}

**Additional Topics:** BigWorld Engine, Crew and Skills, Entities and Components, Equipment and Consumables

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader.syncCursor

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader"
}

**Additional Topics:** Client-Server Communication, Crew and Skills, Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IEasyTankEquipController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "config", 
    "getLoadoutByVehicleID", 
    "onUpdated"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IEasyTankEquipController.config

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IEasyTankEquipController"
}

**Additional Topics:** Entities and Components, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IEasyTankEquipController.getLoadoutByVehicleID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IEasyTankEquipController"
}

**Additional Topics:** Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IItemsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "compatVehiclesCache", 
    "fini", 
    "init", 
    "items", 
    "onDisconnected", 
    "onPMSyncCompleted", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "skeletons.gui.shared.utils.requesters.IRequester"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IItemsCache"
}

**Additional Topics:** Vehicles, Equipment and Consumables

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IItemsCache"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IItemsCache"
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.NamedTuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (typename, fields)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesCard

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getPreset"
  ], 
  "bases": [
    "gui.impl.lobby.easy_tank_equip.cards.base_card.BaseCard"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesCard._getPreset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesCard"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "_OptDevicesDataProvider__easyTankEquipController", 
    "_OptDevicesDataProvider__getAdvancedOptDevices", 
    "_OptDevicesDataProvider__getDemountNotPossiblePresetInfo", 
    "_OptDevicesDataProvider__getInstalledPresetInfo", 
    "_OptDevicesDataProvider__getOptDeviceIndex", 
    "_OptDevicesDataProvider__getOptDevices", 
    "_OptDevicesDataProvider__getOptDevicesForDemount", 
    "_OptDevicesDataProvider__getOptDevicesPresetInfo", 
    "_OptDevicesDataProvider__getOptDevicesPresetItems", 
    "_OptDevicesDataProvider__getPresetsInfo", 
    "_OptDevicesDataProvider__getSlotInfo", 
    "_OptDevicesDataProvider__getStandardOptDevices", 
    "_OptDevicesDataProvider__installOptDevices", 
    "_OptDevicesDataProvider__isAdvancedPresetNeeded", 
    "_OptDevicesDataProvider__isOptDevicesPresetInstalled", 
    "_OptDevicesDataProvider__isStandardPresetNeeded", 
    "_OptDevicesDataProvider__itemsCache", 
    "_OptDevicesDataProvider__setOptDevicesPresets", 
    "_getPresetDataForApplying", 
    "finalize", 
    "getCurrentPresetItemsIds", 
    "getPresets", 
    "initialize", 
    "isCurrentPresetDisableReasonChanged", 
    "revertChangesFromSelectedPreset", 
    "setValuesFromCurrentPreset", 
    "swapSlots", 
    "updatePresets"
  ], 
  "bases": [
    "gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.BaseDataProvider"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider._OptDevicesDataProvider__getInstalledPresetInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, presetType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider._OptDevicesDataProvider__getOptDevicesPresetItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, optDevices)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider._OptDevicesDataProvider__getPresetsInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider._OptDevicesDataProvider__getSlotInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, optDevice)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider.isCurrentPresetDisableReasonChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider.updatePresets

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OrderedDict

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "clear", 
    "copy", 
    "fromkeys", 
    "items", 
    "iteritems", 
    "iterkeys", 
    "itervalues", 
    "keys", 
    "move_to_end", 
    "pop", 
    "popitem", 
    "setdefault", 
    "update", 
    "values"
  ], 
  "bases": [
    "__builtin__.dict", 
    "_abcoll.MutableMapping"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OrderedDict.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OrderedDict.copy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OrderedDict.fromkeys

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OrderedDict.items

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OrderedDict.iteritems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OrderedDict.iterkeys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OrderedDict.itervalues

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OrderedDict.keys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OrderedDict.move_to_end

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OrderedDict.pop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OrderedDict.popitem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OrderedDict.setdefault

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OrderedDict.update

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwds)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OrderedDict.values

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.PROVIDERS_PRIORITIES_MAP

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    {
      "name": "_OrderedDict__hardroot", 
      "type": "BWAutoImport._Link"
    }, 
    {
      "name": "_OrderedDict__root", 
      "type": "__builtin__.weakproxy"
    }, 
    {
      "name": "_OrderedDict__map", 
      "type": "__builtin__.dict"
    }
  ], 
  "class": "BWAutoImport.OrderedDict"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ProposalModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg", 
    "_initialize", 
    "getDisableReason", 
    "getPresetIndex", 
    "getPresets", 
    "getPresetsType", 
    "getSelected", 
    "setDisableReason", 
    "setPresetIndex", 
    "setPresets", 
    "setSelected"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel", 
    "typing.Generic"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ProposalModel._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ProposalModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ProposalModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ProposalModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ProposalModel.getDisableReason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ProposalModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ProposalModel.getPresetIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ProposalModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ProposalModel.getPresets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ProposalModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ProposalModel.getPresetsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ProposalModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ProposalModel.getSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ProposalModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ProposalModel.setDisableReason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ProposalModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ProposalModel.setPresetIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ProposalModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ProposalModel.setPresets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ProposalModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ProposalModel.setSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ProposalModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ProposalType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "CONSUMABLES", 
    "CREW", 
    "NONE", 
    "OPT_DEVICES", 
    "SHELLS", 
    "STYLES", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ProposalType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ProposalType"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsCard

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getPreset"
  ], 
  "bases": [
    "gui.impl.lobby.easy_tank_equip.cards.base_card.BaseCard"
  ]
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsCard._getPreset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsCard"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_ShellsDataProvider__easyTankEquipCtrl", 
    "_ShellsDataProvider__getAdvancedShells", 
    "_ShellsDataProvider__getMechanics", 
    "_ShellsDataProvider__getPresetsInfo", 
    "_ShellsDataProvider__getShellsPresetInfo", 
    "_ShellsDataProvider__getShellsPresetItems", 
    "_ShellsDataProvider__getSlotInfo", 
    "_ShellsDataProvider__isShellsPresetInstalled", 
    "_ShellsDataProvider__setShellsPresets", 
    "_ShellsDataProvider__sortPresetByAnother", 
    "_getPresetDataForApplying", 
    "finalize", 
    "getCurrentPresetItemsIds", 
    "getPresets", 
    "initialize", 
    "revertChangesFromSelectedPreset", 
    "saveAccountSettings", 
    "setValuesFromCurrentPreset", 
    "swapSlots", 
    "updatePresets"
  ], 
  "bases": [
    "gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.BaseDataProvider"
  ]
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider._ShellsDataProvider__getAdvancedShells

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shells, clipSize)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider._ShellsDataProvider__getMechanics

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shell)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider._ShellsDataProvider__getPresetsInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider._ShellsDataProvider__getShellsPresetInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, presetType, shells)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider._ShellsDataProvider__getShellsPresetItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shells)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider._ShellsDataProvider__getSlotInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shell)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider._ShellsDataProvider__isShellsPresetInstalled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, shells)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider._ShellsDataProvider__setShellsPresets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider._ShellsDataProvider__sortPresetByAnother

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (shells, sampleShells)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider._getPresetDataForApplying

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider.getCurrentPresetItemsIds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider.getPresets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider.revertChangesFromSelectedPreset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider.saveAccountSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Resources and Configuration, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider.setValuesFromCurrentPreset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider.swapSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, firstSlot, secondSlot)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider.updatePresets

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesCard

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_getPreset"
  ], 
  "bases": [
    "gui.impl.lobby.easy_tank_equip.cards.base_card.BaseCard"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesCard._getPreset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesCard"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesDataProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "PRESETS_COUNT", 
    "_StylesDataProvider__applyCamouflageTTC", 
    "_StylesDataProvider__c11nService", 
    "_StylesDataProvider__eventsCache", 
    "_StylesDataProvider__getAvailableStyles", 
    "_StylesDataProvider__getPresetsInfo", 
    "_StylesDataProvider__getRandomStyles", 
    "_StylesDataProvider__getStyleRequestData", 
    "_StylesDataProvider__getStylesPresetInfo", 
    "_StylesDataProvider__isStyleInstalled", 
    "_StylesDataProvider__setStylesPresets", 
    "_getPresetDataForApplying", 
    "finalize", 
    "getCurrentPresetItemsIds", 
    "getPresets", 
    "initialize", 
    "revertChangesFromSelectedPreset", 
    "setValuesFromCurrentPreset", 
    "swapSlots", 
    "updatePresets"
  ], 
  "bases": [
    "gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.BaseDataProvider"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesDataProvider._StylesDataProvider__applyCamouflageTTC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesDataProvider"
}

**Additional Topics:** Vehicle Customization

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesDataProvider._StylesDataProvider__getAvailableStyles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesDataProvider"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesDataProvider._StylesDataProvider__getPresetsInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesDataProvider"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesDataProvider._StylesDataProvider__getRandomStyles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (styles, count)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesDataProvider"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesDataProvider._StylesDataProvider__getStyleRequestData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, vehicleCD, style, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesDataProvider"
}

**Additional Topics:** Client-Server Communication, Vehicle Customization, Equipment and Consumables, Missions and Objectives

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesDataProvider._StylesDataProvider__getStylesPresetInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesDataProvider"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesDataProvider._StylesDataProvider__isStyleInstalled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesDataProvider"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesDataProvider._StylesDataProvider__setStylesPresets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesDataProvider"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesDataProvider._getPresetDataForApplying

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesDataProvider"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesDataProvider.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesDataProvider"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesDataProvider.getCurrentPresetItemsIds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesDataProvider"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesDataProvider.getPresets

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesDataProvider"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesDataProvider.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesDataProvider"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesDataProvider.revertChangesFromSelectedPreset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesDataProvider"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesDataProvider.setValuesFromCurrentPreset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesDataProvider"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesDataProvider.swapSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, firstSlot, secondSlot)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesDataProvider"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesDataProvider.updatePresets

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesDataProvider"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.TooltipConstants

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "HANGAR_MODULE", 
    "PRICE_DISCOUNT", 
    "TANKMAN", 
    "TECH_MAIN_SHELL", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.TooltipConstants._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.TooltipConstants"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.Type

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "typing.Generic"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.Type._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.Type"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent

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

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent._ViewComponent__constructChildFromFactory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resId, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent"
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent._ViewComponent__onChildEnabledChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent"
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent._constructChild

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent"
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent"
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent._getChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent"
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent"
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent._getRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent"
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent._initChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent"
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent"
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent._prepareChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent"
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent._prepareChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent"
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent._registerChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent"
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent._removeChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent"
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent._setChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent"
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent._unregisterChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, destroy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent"
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent.dependencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent"
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent.dependents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent"
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent.getChildByPosId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent"
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent"
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent"
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent.setEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent"
}

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter._EasyTankEquipCloseConfirmatorsHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "start", 
    "stop"
  ], 
  "bases": [
    "gui.shared.close_confiramtor_helper.CloseConfirmatorsHelper"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter._EasyTankEquipCloseConfirmatorsHelper.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, closeConfirmator)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter._EasyTankEquipCloseConfirmatorsHelper"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter._EasyTankEquipCloseConfirmatorsHelper.stop

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter._EasyTankEquipCloseConfirmatorsHelper"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter._logger

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    {
      "name": "disabled", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "manager", 
      "type": "logging.Manager"
    }, 
    {
      "name": "propagate", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "name", 
      "type": "__builtin__.str"
    }, 
    {
      "name": "filters", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "handlers", 
      "type": "__builtin__.list"
    }, 
    {
      "name": "parent", 
      "type": "BWLogging.BWLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.adisp_async

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.adisp_process

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Platform and System Integration, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.args2params

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*types)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.await_callback

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Events and Handlers, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.createTooltipData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tooltip=, isSpecial=False, specialAlias=, specialArgs=, isWulfTooltip=False)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.g_currentVehicle

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    {
      "name": "_CachedVehicle__onVehicleChangedCallback", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "onChanged", 
      "type": "Event.Event"
    }, 
    {
      "name": "_CachedVehicle__changeCallbackID", 
      "type": "__builtin__.NoneType"
    }, 
    {
      "name": "_eManager", 
      "type": "Event.EventManager"
    }, 
    {
      "name": "_CurrentVehicle__vehInvID", 
      "type": "__builtin__.int"
    }, 
    {
      "name": "onChangeStarted", 
      "type": "Event.Event"
    }
  ], 
  "class": "CurrentVehicle._CurrentVehicle"
}

**Additional Topics:** Vehicles, Equipment and Consumables

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.pushMessagesFromResult

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (resultMsg)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.showHangar

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.wg_async

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables, Vehicles

### gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.wg_await

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Vehicles

## Relationships

- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.BackportTooltipWindow - **INHERITS** -> gui.impl.pub.window_impl.WindowImpl (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipParamContext - **INHERITS** -> gui.shared.tooltips.contexts.HangarParamContext (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipParamContext - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipParamContext.buildItem (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipParamContext - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipParamContext.getComparator (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipParamContext - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipParamContext.getBonusExtractor (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OrderedDict - **INHERITS** -> __builtin__.dict (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OrderedDict - **INHERITS** -> _abcoll.MutableMapping (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OrderedDict.keys (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OrderedDict.iteritems (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OrderedDict.update (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OrderedDict.pop (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OrderedDict.move_to_end (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OrderedDict.popitem (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OrderedDict.copy (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OrderedDict.iterkeys (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OrderedDict.fromkeys (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OrderedDict.setdefault (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OrderedDict.items (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OrderedDict.clear (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OrderedDict.values (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OrderedDict - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OrderedDict.itervalues (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IEasyTankEquipController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IEasyTankEquipController - **DECLARES_PROPERTY** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IEasyTankEquipController.config (Runtime property descriptor)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IEasyTankEquipController - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IEasyTankEquipController.getLoadoutByVehicleID (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesCard - **INHERITS** -> gui.impl.lobby.easy_tank_equip.cards.base_card.BaseCard (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesCard - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesCard._getPreset (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter._EasyTankEquipCloseConfirmatorsHelper - **INHERITS** -> gui.shared.close_confiramtor_helper.CloseConfirmatorsHelper (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter._EasyTankEquipCloseConfirmatorsHelper - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter._EasyTankEquipCloseConfirmatorsHelper.start (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter._EasyTankEquipCloseConfirmatorsHelper - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter._EasyTankEquipCloseConfirmatorsHelper.stop (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.BaseCard - **INHERITS** -> frameworks.wulf.view.submodel_presenter.SubModelPresenter (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.BaseCard - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.BaseCard._BaseCard__fillProposalModel (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.BaseCard - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.BaseCard._onSwitchPreset (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.BaseCard - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.BaseCard.finalize (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.BaseCard - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.BaseCard._onPresetsUpdated (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.BaseCard - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.BaseCard._onSelect (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.BaseCard - **DECLARES_PROPERTY** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.BaseCard.viewModel (Runtime property descriptor)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.BaseCard - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.BaseCard._getPreset (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.BaseCard - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.BaseCard._BaseCard__fillPresetsModels (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.BaseCard - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.BaseCard._getEvents (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.BaseCard - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.BaseCard.initialize (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.BaseCard - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.BaseCard.updateModel (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.BaseCard - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.BaseCard._onPricesUpdated (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipLogger - **INHERITS** -> uilogging.base.logger.MetricsLogger (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipLogger - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipLogger.onViewClose (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipLogger - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipLogger.onSwapSlots (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipLogger - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipLogger.onSwitchPreset (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipLogger - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipLogger.onViewOpen (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipLogger - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipLogger.createCardInfo (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipLogger - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipLogger.onCancel (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesCard - **INHERITS** -> gui.impl.lobby.easy_tank_equip.cards.base_card.BaseCard (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesCard - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesCard._getPreset (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider - **INHERITS** -> gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.BaseDataProvider (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider._getPresetDataForApplying (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider._CrewDataProvider__getInitialFilterCriteria (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider.getCurrentPresetItemsIds (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider.swapSlots (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider.setValuesFromCurrentPreset (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider._CrewDataProvider__getSortedTankmen (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider._CrewDataProvider__setTankmenForApplying (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider._CrewDataProvider__getExperiencedTankmen (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider._CrewDataProvider__getSortedTankmenByRoles (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider._CrewDataProvider__hasNotSuitableTankmen (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider.finalize (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider.revertChangesFromSelectedPreset (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider.updatePresets (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider.initialize (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider.getPresets (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider._CrewDataProvider__setTankmenPresets (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider._CrewDataProvider__isExperiencedPresetNeeded (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider._CrewDataProvider__getPresetInfo (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider._CrewDataProvider__getTankmanCandidateForRole (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider._CrewDataProvider__isEnoughBunksForPreset (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider._CrewDataProvider__getFilterByTankmanRoleCriteria (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider._CrewDataProvider__getSortedTankmenForTTC (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider._CrewDataProvider__getFreeBerthsCount (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider._CrewDataProvider__isExperiencedTankmenPresetInstalled (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewDataProvider._CrewDataProvider__getInventoryTankmen (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent.setEnabled (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent._finalize (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent._initChildren (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent._prepareChild (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent - **DECLARES_PROPERTY** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent.dependencies (Runtime property descriptor)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent.getChildByPosId (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent._setChild (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent._registerChild (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent._constructChild (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent.prepare (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent._onLoading (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent._prepareChildren (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent._removeChildren (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent._getChildComponents (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent._unregisterChild (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent._getRoot (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent - **DECLARES_PROPERTY** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent.dependents (Runtime property descriptor)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent._getChild (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent.isEnabled (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.Type - **INHERITS** -> typing.Generic (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.Type - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.Type._gorg (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsCard - **INHERITS** -> gui.impl.lobby.easy_tank_equip.cards.base_card.BaseCard (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsCard - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsCard._getPreset (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter._EasyTankEquipPresenter__applyEasyTankEquipPresets (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter._getCallbacks (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter._EasyTankEquipPresenter__getCardsLogInfo (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter._EasyTankEquipPresenter__getPresetsDataForApplying (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter - **DECLARES_PROPERTY** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter.viewModel (Runtime property descriptor)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter._EasyTankEquipPresenter__clearProposal (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter._EasyTankEquipPresenter__updateDealPanelPrices (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter - **DECLARES_PROPERTY** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter.copyVehicle (Runtime property descriptor)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter._EasyTankEquipPresenter__onSwapSlots (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter._EasyTankEquipPresenter__onSettingsChange (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter._EasyTankEquipPresenter__onSelectProposal (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter._EasyTankEquipPresenter__onSwitchPreset (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter._EasyTankEquipPresenter__apply (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter.createToolTip (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter._EasyTankEquipPresenter__onClose (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter._EasyTankEquipPresenter__onDealPanelConfirmed (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter._EasyTankEquipPresenter__onMoneyUpdated (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter._EasyTankEquipPresenter__finalizeBottomContent (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter._EasyTankEquipPresenter__initializeBottomContent (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter._finalize (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter._EasyTankEquipPresenter__initializeCards (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter._EasyTankEquipPresenter__onItemsCacheSyncCompleted (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter._EasyTankEquipPresenter__closeConfirmator (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter._getEvents (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter._EasyTankEquipPresenter__initializeProviders (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter._EasyTankEquipPresenter__onDealPanelCancelled (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter._EasyTankEquipPresenter__update (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter._EasyTankEquipPresenter__applyCrew (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter.onExit (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter.onEntered (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter._EasyTankEquipPresenter__createSpecialTooltip (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter._EasyTankEquipPresenter__updateTTC (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter._EasyTankEquipPresenter__getCrewPresetDataForApplying (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter._EasyTankEquipPresenter__saveAccountSettings (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter._EasyTankEquipPresenter__updateCardsBalances (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter._EasyTankEquipPresenter__finalizeProviders (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter._EasyTankEquipPresenter__clear (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter._EasyTankEquipPresenter__finalizeCards (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter._EasyTankEquipPresenter__onInventoryUpdate (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipPresenter._EasyTankEquipPresenter__onExit (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesDataProvider - **INHERITS** -> gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.BaseDataProvider (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesDataProvider.finalize (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesDataProvider.revertChangesFromSelectedPreset (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesDataProvider.updatePresets (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesDataProvider.initialize (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesDataProvider._StylesDataProvider__setStylesPresets (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesDataProvider._StylesDataProvider__applyCamouflageTTC (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesDataProvider.getPresets (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesDataProvider._StylesDataProvider__getPresetsInfo (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesDataProvider._StylesDataProvider__getStyleRequestData (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesDataProvider.getCurrentPresetItemsIds (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesDataProvider._StylesDataProvider__isStyleInstalled (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesDataProvider.swapSlots (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesDataProvider.setValuesFromCurrentPreset (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesDataProvider._getPresetDataForApplying (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesDataProvider._StylesDataProvider__getRandomStyles (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesDataProvider._StylesDataProvider__getAvailableStyles (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesDataProvider._StylesDataProvider__getStylesPresetInfo (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter - **IMPORTS** -> gui.shared.gui_items.items_actions.factory (Runtime module namespace reference)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ProposalType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ProposalType - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ProposalType._member_type_ (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CloseConfirmatorsHelper - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CloseConfirmatorsHelper - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CloseConfirmatorsHelper._addPlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CloseConfirmatorsHelper - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CloseConfirmatorsHelper._deletePlatoonCreationConfirmator (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CloseConfirmatorsHelper - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CloseConfirmatorsHelper.getRestrictedEvents (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CloseConfirmatorsHelper - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CloseConfirmatorsHelper._CloseConfirmatorsHelper__confirmHeaderNavigation (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CloseConfirmatorsHelper - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CloseConfirmatorsHelper._CloseConfirmatorsHelper__confirmEvent (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CloseConfirmatorsHelper - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CloseConfirmatorsHelper.stop (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CloseConfirmatorsHelper - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CloseConfirmatorsHelper.getRestrictedGuiImplViews (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CloseConfirmatorsHelper - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CloseConfirmatorsHelper.start (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CloseConfirmatorsHelper - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CloseConfirmatorsHelper._CloseConfirmatorsHelper__confirmPlatoonCreation (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CloseConfirmatorsHelper - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CloseConfirmatorsHelper.getRestrictedSfViews (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter - **EXPOSES_RUNTIME_INSTANCE** -> BWAutoImport.OrderedDict (Instance found in module global namespace)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter - **IMPORTS** -> gui.shared.utils.decorators (Runtime module namespace reference)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter - **IMPORTS** -> BigWorld (Runtime module namespace reference)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider - **INHERITS** -> gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.BaseDataProvider (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider._ConsumablesDataProvider__getPresetsInfo (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider.finalize (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider.revertChangesFromSelectedPreset (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider._ConsumablesDataProvider__getConsumable (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider._ConsumablesDataProvider__setConsumablesPresets (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider.updatePresets (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider._ConsumablesDataProvider__getConsumablesPresetsConfig (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider.saveAccountSettings (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider._ConsumablesDataProvider__removeDuplicatePresets (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider.initialize (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider._ConsumablesDataProvider__getConsumablesPresetItems (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider.getPresets (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider._ConsumablesDataProvider__isConsumablesPresetInstalled (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider._ConsumablesDataProvider__addBuiltInConsumables (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider.getCurrentPresetItemsIds (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider.swapSlots (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider.setValuesFromCurrentPreset (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider._ConsumablesDataProvider__getSlotInfo (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider._ConsumablesDataProvider__cutPresetItems (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider._getPresetDataForApplying (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider._ConsumablesDataProvider__getConsumablesPresetInfo (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider._ConsumablesDataProvider__replaceConsumables (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ConsumablesDataProvider._ConsumablesDataProvider__sortPresets (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesCard - **INHERITS** -> gui.impl.lobby.easy_tank_equip.cards.base_card.BaseCard (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesCard - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.StylesCard._getPreset (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.AsyncReturn - **INHERITS** -> exceptions.StopIteration (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider - **INHERITS** -> gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.BaseDataProvider (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider._ShellsDataProvider__getAdvancedShells (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider.finalize (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider.revertChangesFromSelectedPreset (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider._ShellsDataProvider__getPresetsInfo (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider.updatePresets (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider.saveAccountSettings (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider.initialize (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider.getPresets (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider.swapSlots (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider.getCurrentPresetItemsIds (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider._ShellsDataProvider__getSlotInfo (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider._ShellsDataProvider__isShellsPresetInstalled (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider.setValuesFromCurrentPreset (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider._ShellsDataProvider__getShellsPresetItems (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider._ShellsDataProvider__sortPresetByAnother (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider._getPresetDataForApplying (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider._ShellsDataProvider__setShellsPresets (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider._ShellsDataProvider__getMechanics (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ShellsDataProvider._ShellsDataProvider__getShellsPresetInfo (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipParamsPresenter - **INHERITS** -> gui.impl.lobby.hangar.sub_views.vehicle_params_view._VehicleParamsPresenterBase (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipParamsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipParamsPresenter._onIgrTypeChanged (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipParamsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipParamsPresenter._finalize (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipParamsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipParamsPresenter._getTooltipID (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipParamsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipParamsPresenter._isAdditionalValueEnabled (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipParamsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipParamsPresenter._getVehicle (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipParamsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipParamsPresenter._getComparator (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipParamsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipParamsPresenter._onCacheResync (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipParamsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipParamsPresenter._getAdvancedParamTooltip (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipParamsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipParamsPresenter._isExtraParamEnabled (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipParamsPresenter - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipParamsPresenter._getChangedVehicle (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CACHE_SYNC_REASON - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipBottomContent - **INHERITS** -> frameworks.wulf.view.submodel_presenter.SubModelPresenter (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipBottomContent - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipBottomContent.finalize (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipBottomContent - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipBottomContent.getTotalPrice (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipBottomContent - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipBottomContent.updatePrices (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipBottomContent - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipBottomContent.update (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipBottomContent - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipBottomContent._EasyTankEquipBottomContent__getSelectedPresets (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipBottomContent - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipBottomContent.initialize (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IItemsCache.waitForSync (Runtime property descriptor)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IItemsCache.items (Runtime property descriptor)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IItemsCache - **DECLARES_PROPERTY** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IItemsCache.update (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IItemsCache.fini (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IItemsCache.init (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IItemsCache - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewCard - **INHERITS** -> gui.impl.lobby.easy_tank_equip.cards.base_card.BaseCard (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewCard - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewCard._getPreset (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewCard - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CrewCard._onPricesUpdated (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipViewModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipViewModel - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipViewModel.getDealPanelType (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipViewModel - **DECLARES_PROPERTY** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipViewModel.consumablesProposal (Runtime property descriptor)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipViewModel - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipViewModel.getOptDevicesProposalType (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipViewModel - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipViewModel.getStyleProposalType (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipViewModel - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipViewModel._initialize (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipViewModel - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipViewModel.getConsumablesProposalType (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipViewModel - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipViewModel.getShellsProposalType (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipViewModel - **DECLARES_PROPERTY** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipViewModel.shellsProposal (Runtime property descriptor)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipViewModel - **DECLARES_PROPERTY** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipViewModel.dealPanel (Runtime property descriptor)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipViewModel - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipViewModel.getCrewProposalType (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipViewModel - **DECLARES_PROPERTY** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipViewModel.styleProposal (Runtime property descriptor)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipViewModel - **DECLARES_PROPERTY** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipViewModel.optDevicesProposal (Runtime property descriptor)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipViewModel - **DECLARES_PROPERTY** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipViewModel.crewProposal (Runtime property descriptor)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter - **IMPORTS** -> logging (Runtime module namespace reference)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.TooltipConstants - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.TooltipConstants - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.TooltipConstants._initialize (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter - **IMPORTS** -> gui.shared.event_dispatcher (Runtime module namespace reference)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipApplyProcessor - **INHERITS** -> gui.shared.gui_items.processors.Processor (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipApplyProcessor - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipApplyProcessor._successHandler (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipApplyProcessor - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipApplyProcessor._EasyTankEquipApplyProcessor__getOptDevicesForDemountKit (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipApplyProcessor - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipApplyProcessor._EasyTankEquipApplyProcessor__getEasyTankEquipData (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipApplyProcessor - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipApplyProcessor._request (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipApplyProcessor - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipApplyProcessor._EasyTankEquipApplyProcessor__getOptDevicesFreeDemount (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipApplyProcessor - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipApplyProcessor._EasyTankEquipApplyProcessor__getApplyingOptDevices (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipApplyProcessor - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipApplyProcessor._errorHandler (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipApplyProcessor - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipApplyProcessor._EasyTankEquipApplyProcessor__getApplyingConsumables (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipApplyProcessor - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipApplyProcessor._EasyTankEquipApplyProcessor__successHandlerForOptDevices (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipApplyProcessor - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipApplyProcessor._EasyTankEquipApplyProcessor__successHandlerForEqs (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipApplyProcessor - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipApplyProcessor._EasyTankEquipApplyProcessor__getApplyingStyle (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipApplyProcessor - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipApplyProcessor._EasyTankEquipApplyProcessor__successHandlerForShells (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipApplyProcessor - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipApplyProcessor._EasyTankEquipApplyProcessor__successHandlerForDemountedOptDevices (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipApplyProcessor - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipApplyProcessor._EasyTankEquipApplyProcessor__getApplyingShells (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipApplyProcessor - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.EasyTankEquipApplyProcessor._EasyTankEquipApplyProcessor__successHandlerForStyle (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter - **IMPORTS** -> weakref (Runtime module namespace reference)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.Currency - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.Currency - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.Currency.currencyExternalName (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.Currency - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.Currency.currencyInternalName (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.Currency - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.Currency.convertExternal (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CardInfo - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CardInfo - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CardInfo._make (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CardInfo - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CardInfo._replace (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CardInfo - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CardInfo._asdict (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CardInfo - **DECLARES_PROPERTY** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CardInfo.model (Runtime property descriptor)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CardInfo - **DECLARES_PROPERTY** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.CardInfo.card (Runtime property descriptor)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader.changeSpace (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader.getWaitingWorker (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader.createBattle (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader.switchAccountEntity (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader.attachCursor (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader.getAppStateID (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader.fini (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader.createLobby (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader.detachCursor (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader.showLobby (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader.getSpaceID (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader.getDefLobbyApp (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader.syncCursor (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader.destroyLobby (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader.getDefBattleApp (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader.init (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader.getApp (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader.handleKey (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.IAppLoader.destroyBattle (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ProposalModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ProposalModel - **INHERITS** -> typing.Generic (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ProposalModel - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ProposalModel.setDisableReason (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ProposalModel - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ProposalModel.getPresetsType (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ProposalModel - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ProposalModel.setSelected (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ProposalModel - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ProposalModel.getDisableReason (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ProposalModel - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ProposalModel.setPresetIndex (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ProposalModel - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ProposalModel.getSelected (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ProposalModel - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ProposalModel.getPresets (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ProposalModel - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ProposalModel.setPresets (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ProposalModel - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ProposalModel._initialize (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ProposalModel - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ProposalModel.getPresetIndex (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ProposalModel - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.ProposalModel._gorg (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider - **INHERITS** -> gui.impl.lobby.easy_tank_equip.data_providers.base_data_provider.BaseDataProvider (Runtime class __bases__)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider.finalize (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider._OptDevicesDataProvider__getOptDevicesPresetItems (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider.isCurrentPresetDisableReasonChanged (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider.updatePresets (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider._OptDevicesDataProvider__getSlotInfo (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider._OptDevicesDataProvider__getPresetsInfo (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider._OptDevicesDataProvider__getInstalledPresetInfo (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider._OptDevicesDataProvider__isAdvancedPresetNeeded (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider._OptDevicesDataProvider__isStandardPresetNeeded (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider.getPresets (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider._OptDevicesDataProvider__getOptDeviceIndex (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider.getCurrentPresetItemsIds (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider._OptDevicesDataProvider__getOptDevicesPresetInfo (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider._OptDevicesDataProvider__isOptDevicesPresetInstalled (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider.swapSlots (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider.setValuesFromCurrentPreset (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider._OptDevicesDataProvider__getDemountNotPossiblePresetInfo (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider.initialize (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider._getPresetDataForApplying (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider.revertChangesFromSelectedPreset (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider._OptDevicesDataProvider__setOptDevicesPresets (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider._OptDevicesDataProvider__getAdvancedOptDevices (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider._OptDevicesDataProvider__getOptDevices (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider._OptDevicesDataProvider__installOptDevices (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider._OptDevicesDataProvider__getStandardOptDevices (Runtime class dictionary)
- gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider - **DECLARES_METHOD** -> gui.impl.lobby.easy_tank_equip.easy_tank_equip_presenter.OptDevicesDataProvider._OptDevicesDataProvider__getOptDevicesForDemount (Runtime class dictionary)