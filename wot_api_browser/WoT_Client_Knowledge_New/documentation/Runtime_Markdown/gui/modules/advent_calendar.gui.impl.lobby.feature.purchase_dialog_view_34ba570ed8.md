# advent_calendar.gui.impl.lobby.feature.purchase_dialog_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/advent_calendar.gui.impl.lobby.feature.purchase_dialog_view
- **Objects:** 135
- **Updated:** 2026-12-02 10:57:21

## Objects

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

advent_calendar/scripts/client/advent_calendar/gui/impl/lobby/feature/purchase_dialog_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 28, 
  "attribute_names": [
    "AdventCalendarSimpleTooltip", 
    "BasePurchaseDialogView", 
    "CurrencyInfo", 
    "CurrencyProvider", 
    "DialogButtons", 
    "FullScreenDialogBaseView", 
    "IAdventCalendarController", 
    "IWalletController", 
    "PurchaseData", 
    "PurchaseDialogModel", 
    "PurchaseDialogView", 
    "R", 
    "TViewModel", 
    "ViewComponent", 
    "_logger", 
    "absolute_import", 
    "createBackportTooltipDecorator", 
    "dependency", 
    "logging", 
    "namedtuple", 
    "replaceNoneKwargsModel", 
    "typing"
  ]
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.AdventCalendarSimpleTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_onLoading"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.AdventCalendarSimpleTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, payload)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.AdventCalendarSimpleTooltip"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "_BasePurchaseDialogView__adventController", 
    "_BasePurchaseDialogView__onBalanceUpdated", 
    "_BasePurchaseDialogView__onSettingsChanged", 
    "_BasePurchaseDialogView__onWalletStatusChanged", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_fillModel", 
    "_finalize", 
    "_getAdditionalData", 
    "_getEvents", 
    "_onAccept", 
    "_onClose", 
    "_onLoading", 
    "_setCurrency", 
    "_updatePrice", 
    "_wallet", 
    "createToolTip", 
    "createToolTipContent", 
    "getTooltipData", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogBaseView", 
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView._BasePurchaseDialogView__onBalanceUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView._BasePurchaseDialogView__onSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView._BasePurchaseDialogView__onWalletStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView._fillModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView._getAdditionalData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView._onAccept

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView._onClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView._setCurrency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView._updatePrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView.getTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyInfo

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

CurrencyInfo(code, value, tooltipId)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "code", 
    "tooltipId", 
    "value"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyInfo._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyInfo"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyInfo._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new CurrencyInfo object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyInfo"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyInfo._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new CurrencyInfo object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyInfo"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyInfo.code

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyInfo"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyInfo.tooltipId

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyInfo"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyInfo.value

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyInfo"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyProvider

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_adventController", 
    "fini", 
    "getBalance", 
    "getCodes", 
    "getCurrencies", 
    "getCurrency", 
    "getMax", 
    "getMaxBalance", 
    "getPrimary", 
    "icon", 
    "init", 
    "isEnough", 
    "name"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyProvider.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyProvider"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyProvider.getBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, code)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyProvider"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyProvider.getCodes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyProvider"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyProvider.getCurrencies

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyProvider"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyProvider.getCurrency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, code)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyProvider"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyProvider.getMax

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyProvider"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyProvider.getMaxBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyProvider"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyProvider.getPrimary

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyProvider"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyProvider.icon

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyProvider"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyProvider.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyProvider"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyProvider.isEnough

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, price)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyProvider"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyProvider.name

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyProvider"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.DialogButtons

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ACCEPT_BUTTONS", 
    "ALL", 
    "CANCEL", 
    "PURCHASE", 
    "RESEARCH", 
    "SUBMIT"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.FullScreenDialogBaseView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "BLUEPRINTS_CONVERSION", 
    "_FullScreenDialogBaseView__event", 
    "_FullScreenDialogBaseView__result", 
    "_FullScreenDialogBaseView__scope", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getAdditionalData", 
    "_setResult", 
    "stopWaiting", 
    "wait"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.FullScreenDialogBaseView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.FullScreenDialogBaseView"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.FullScreenDialogBaseView._getAdditionalData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.FullScreenDialogBaseView"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.FullScreenDialogBaseView._setResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.FullScreenDialogBaseView"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.FullScreenDialogBaseView.stopWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.FullScreenDialogBaseView"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.FullScreenDialogBaseView.wait

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.FullScreenDialogBaseView"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 32, 
  "attribute_names": [
    "awaitDoorOpenQuestCompletion", 
    "completedAwardsQuests", 
    "config", 
    "getAdventCalendarGroupedQuestsRewards", 
    "getCurrentDayNumber", 
    "getCurrentTime", 
    "getDoorOpenQuestName", 
    "getDoorOpenTimeUI", 
    "getDoorOpenTokenName", 
    "getQuestByDayId", 
    "getRewardsLootBox", 
    "isActive", 
    "isAvailable", 
    "isAvailableAndActivePhase", 
    "isAvailableAndPostActivePhase", 
    "isDoorOpened", 
    "isEnabled", 
    "isFirstEventDay", 
    "isInActivePhase", 
    "isInPostActivePhase", 
    "lootBoxesTooltipConfig", 
    "onConfigChanged", 
    "onDoorOpened", 
    "onDoorsStateChanged", 
    "onLootBoxesConfigChanged", 
    "postEventEndDate", 
    "postEventStartDate", 
    "progressionQuestMayBeCompleted", 
    "progressionRewardQuestsOrdered", 
    "startDate"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController.awaitDoorOpenQuestCompletion

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dayID, currency)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController.completedAwardsQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController.config

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController.getAdventCalendarGroupedQuestsRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController.getCurrentDayNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController.getCurrentTime

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController.getDoorOpenQuestName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, day)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController.getDoorOpenTimeUI

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, doorId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController.getDoorOpenTokenName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, day)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController.getQuestByDayId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dayId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController.getRewardsLootBox

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController.isActive

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController.isAvailableAndActivePhase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController.isAvailableAndPostActivePhase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController.isDoorOpened

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, dayID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController.isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController.isFirstEventDay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController.isInActivePhase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController.isInPostActivePhase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController.lootBoxesTooltipConfig

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController.postEventEndDate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController.postEventStartDate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController.progressionQuestMayBeCompleted

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController.progressionRewardQuestsOrdered

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController"
}

**Additional Topics:** Progression and Economy

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController.startDate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IWalletController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "componentsStatuses", 
    "isAvailable", 
    "isNotAvailable", 
    "isSyncing", 
    "onWalletStatusChanged", 
    "status"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IWalletController.componentsStatuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IWalletController"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IWalletController.isAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IWalletController"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IWalletController.isNotAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IWalletController"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IWalletController.isSyncing

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IWalletController"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IWalletController.status

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IWalletController"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseData

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

PurchaseData(dayId, resourceStr)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "dayId", 
    "resourceStr"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Resources and Configuration

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseData"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new PurchaseData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseData"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new PurchaseData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseData"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseData.dayId

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseData"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseData.resourceStr

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseData"
}

**Additional Topics:** Resources and Configuration

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_initialize", 
    "getBalanceCurrencyValue", 
    "getCurrencyTooltipId", 
    "getCurrentResource", 
    "getDayId", 
    "getIsWalletAvailable", 
    "getNotEnoughResource", 
    "getPrice", 
    "onAccept", 
    "onCancel", 
    "setBalanceCurrencyValue", 
    "setCurrencyTooltipId", 
    "setCurrentResource", 
    "setDayId", 
    "setIsWalletAvailable", 
    "setNotEnoughResource", 
    "setPrice"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel.getBalanceCurrencyValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel.getCurrencyTooltipId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel.getCurrentResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel.getDayId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel.getIsWalletAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel.getNotEnoughResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel.getPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel.setBalanceCurrencyValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel.setCurrencyTooltipId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel.setCurrentResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel.setDayId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel.setIsWalletAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel.setNotEnoughResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel.setPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_fillModel", 
    "_getEvents", 
    "_updatePrice", 
    "viewModel"
  ], 
  "bases": [
    "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView"
  ]
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogView._fillModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogView"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogView._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogView"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogView._updatePrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogView"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogView"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.R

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

**Additional Topics:** XML and Game Configuration

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.TViewModel

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent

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

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent._ViewComponent__constructChildFromFactory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resId, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent._ViewComponent__onChildEnabledChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent._constructChild

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent._getChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent._getRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent._initChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent._prepareChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent._prepareChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent._registerChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent._removeChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent._setChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent._unregisterChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, destroy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent.dependencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent.dependents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent.getChildByPosId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent.setEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view._logger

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
      "type": "logging.RootLogger"
    }, 
    {
      "name": "level", 
      "type": "__builtin__.int"
    }
  ], 
  "class": "BWLogging.BWLogger"
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.createBackportTooltipDecorator

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.replaceNoneKwargsModel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController.startDate (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController.isAvailableAndPostActivePhase (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController.lootBoxesTooltipConfig (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController.getDoorOpenTokenName (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController.isActive (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController.getAdventCalendarGroupedQuestsRewards (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController.isInPostActivePhase (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController.postEventStartDate (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController.getQuestByDayId (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController.isAvailableAndActivePhase (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController.getCurrentDayNumber (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController.getDoorOpenTimeUI (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController.isEnabled (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController.isDoorOpened (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController.postEventEndDate (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController.getCurrentTime (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController.progressionQuestMayBeCompleted (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController.getDoorOpenQuestName (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController.completedAwardsQuests (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController.awaitDoorOpenQuestCompletion (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController.getRewardsLootBox (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController.isAvailable (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController.isInActivePhase (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController.config (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController.progressionRewardQuestsOrdered (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IAdventCalendarController.isFirstEventDay (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.DialogButtons - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.FullScreenDialogBaseView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.FullScreenDialogBaseView - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.FullScreenDialogBaseView._finalize (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.FullScreenDialogBaseView - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.FullScreenDialogBaseView.stopWaiting (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.FullScreenDialogBaseView - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.FullScreenDialogBaseView._getAdditionalData (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.FullScreenDialogBaseView - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.FullScreenDialogBaseView._setResult (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.FullScreenDialogBaseView - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.FullScreenDialogBaseView.wait (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView - **INHERITS** -> gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogBaseView (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView.getTooltipData (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView._finalize (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView._BasePurchaseDialogView__onWalletStatusChanged (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView.viewModel (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView._onClose (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView._getEvents (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView._fillModel (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView._BasePurchaseDialogView__onSettingsChanged (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView._setCurrency (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView._onLoading (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView.createToolTip (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView._onAccept (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView._BasePurchaseDialogView__onBalanceUpdated (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView.createToolTipContent (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView._getAdditionalData (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView._updatePrice (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.AdventCalendarSimpleTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.AdventCalendarSimpleTooltip - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.AdventCalendarSimpleTooltip._onLoading (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent.setEnabled (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent._finalize (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent._initChildren (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent._prepareChild (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent.dependencies (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent.getChildByPosId (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent._setChild (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent._registerChild (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent._constructChild (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent.prepare (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent._onLoading (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent._prepareChildren (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent._removeChildren (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent._getChildComponents (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent._unregisterChild (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent._getRoot (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent.dependents (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent._getChild (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent.isEnabled (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view - **IMPORTS** -> logging (Runtime module namespace reference)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseData - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseData._make (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseData - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseData.resourceStr (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseData - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseData._replace (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseData - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseData._asdict (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseData - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseData.dayId (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyProvider - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyProvider - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyProvider.isEnough (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyProvider - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyProvider.name (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyProvider - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyProvider.getMaxBalance (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyProvider - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyProvider.getBalance (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyProvider - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyProvider.getCodes (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyProvider - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyProvider.getCurrency (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyProvider - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyProvider.fini (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyProvider - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyProvider.init (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyProvider - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyProvider.getPrimary (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyProvider - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyProvider.getMax (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyProvider - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyProvider.getCurrencies (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyProvider - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyProvider.icon (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel.setCurrentResource (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel.getDayId (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel.setCurrencyTooltipId (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel.setNotEnoughResource (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel.setIsWalletAvailable (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel.getCurrencyTooltipId (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel.setPrice (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel._initialize (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel.getBalanceCurrencyValue (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel.getIsWalletAvailable (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel.getCurrentResource (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel.setBalanceCurrencyValue (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel.setDayId (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel.getPrice (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel.getNotEnoughResource (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyInfo - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyInfo - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyInfo.code (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyInfo - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyInfo._make (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyInfo - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyInfo.value (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyInfo - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyInfo._replace (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyInfo - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyInfo._asdict (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyInfo - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.CurrencyInfo.tooltipId (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view - **IMPORTS** -> typing (Runtime module namespace reference)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogView - **INHERITS** -> advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogView - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogView._getEvents (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogView - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogView._fillModel (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogView - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogView.viewModel (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogView - **DECLARES_METHOD** -> advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogView._updatePrice (Runtime class dictionary)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IWalletController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IWalletController - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IWalletController.status (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IWalletController - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IWalletController.componentsStatuses (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IWalletController - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IWalletController.isAvailable (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IWalletController - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IWalletController.isNotAvailable (Runtime property descriptor)
- advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IWalletController - **DECLARES_PROPERTY** -> advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.IWalletController.isSyncing (Runtime property descriptor)