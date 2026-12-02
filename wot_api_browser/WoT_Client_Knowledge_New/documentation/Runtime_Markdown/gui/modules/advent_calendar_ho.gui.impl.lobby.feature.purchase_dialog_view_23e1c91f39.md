# advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view
- **Objects:** 149
- **Updated:** 2026-12-02 10:57:23

## Objects

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

advent_calendar_ho/scripts/client/advent_calendar_ho/gui/impl/lobby/feature/purchase_dialog_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "BasePurchaseDialogView", 
    "DialogButtons", 
    "HOCurrency", 
    "IHolidayOpsController", 
    "PurchaseDialogModel", 
    "PurchaseDialogView", 
    "R", 
    "Resource", 
    "ResourceBalancePanel", 
    "ResourceModel", 
    "ResourceTooltip", 
    "ViewComponent", 
    "_logger", 
    "absolute_import", 
    "dependency", 
    "first", 
    "logging", 
    "replaceNoneKwargsModel", 
    "showLootBoxEntry", 
    "typing"
  ]
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView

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

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView._BasePurchaseDialogView__onBalanceUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView"
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView._BasePurchaseDialogView__onSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView"
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView._BasePurchaseDialogView__onWalletStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView"
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView._fillModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView"
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView"
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView._getAdditionalData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView"
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView"
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView._onAccept

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView"
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView._onClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView"
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView"
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView._setCurrency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView"
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView._updatePrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView"
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView"
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView"
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView.getTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView"
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView"
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.DialogButtons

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

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.HOCurrency

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "ALL", 
    "AMBER", 
    "CRYSTAL", 
    "EMERALD", 
    "IRON"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 69, 
  "attribute_names": [
    "checkForNewToys", 
    "checkForNewToysByType", 
    "checkForNewToysInSlot", 
    "chooseXPBonus", 
    "convertResources", 
    "currencies", 
    "customizationObjects", 
    "getAllCollectedToysId", 
    "getEnvironmentState", 
    "getFirstNonReceivedMarketPlaceCollectionData", 
    "getFriendsResourcesFinishVisited", 
    "getHangToyEffectEnabled", 
    "getHangarEdgeColor", 
    "getHangarNameMask", 
    "getInstalledToyInSlot", 
    "getIsPiggyOpenAnimationTriggered", 
    "getIsResourcesFinishVisited", 
    "getLastViewedTab", 
    "getLevel", 
    "getNumberOfSlotsByType", 
    "getPiggyTokensCount", 
    "getResourceTypeFrom", 
    "getResourceTypeTo", 
    "getSlotDescrs", 
    "getTokenCount", 
    "getToyDescr", 
    "getToysBySlot", 
    "hangToy", 
    "isDogObtainTokenReceived", 
    "isEnabled", 
    "isFinished", 
    "isMaxAtmosphereLevel", 
    "isRestoringSlots", 
    "isSackOwnerTokenReceived", 
    "isSacksMarkerShown", 
    "isSuspended", 
    "isTokenReceived", 
    "onBoughtToy", 
    "onCustomizationObjectLevelUp", 
    "onDataUpdated", 
    "onLevelsUpdated", 
    "onSacksMarkerShow", 
    "onServerSettingsChanged", 
    "onStateChanged", 
    "onStateInitialized", 
    "onUpdateSlots", 
    "onWidgetLevelUpAnimationEnd", 
    "prepareNotifications", 
    "requester", 
    "resourceCollecting", 
    "sacksHelper", 
    "sendSeenToys", 
    "serverSettings", 
    "setCustomizationObjectLevelUp", 
    "setFriendsResourcesFinishVisited", 
    "setHangToyEffectEnabled", 
    "setIsPiggyOpenAnimationTriggered", 
    "setIsResourcesFinishVisited", 
    "setIsSacksMarker", 
    "setLastViewedTab", 
    "setPiggyTokensCount", 
    "setResourceTypeFrom", 
    "setResourceTypeTo", 
    "setSomethingVisited", 
    "setWidgetLevelUpAnimationEnd", 
    "showStateMessage", 
    "surpriseBannerHelper"
  ], 
  "bases": [
    "skeletons.gui.game_control.IFestivityController"
  ]
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.checkForNewToys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.checkForNewToysByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, objectType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.checkForNewToysInSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slot)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.chooseXPBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, choiceID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.convertResources

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.currencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.customizationObjects

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.getAllCollectedToysId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.getEnvironmentState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.getFriendsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.getHangToyEffectEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.getHangarEdgeColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.getHangarNameMask

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.getInstalledToyInSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.getIsPiggyOpenAnimationTriggered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.getIsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.getLastViewedTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, menuName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.getLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.getNumberOfSlotsByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.getPiggyTokensCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.getResourceTypeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.getResourceTypeTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.getSlotDescrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.getTokenCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.getToyDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (toyID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.getToysBySlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.hangToy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.isDogObtainTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.isFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.isMaxAtmosphereLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.isRestoringSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.isSackOwnerTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.isSacksMarkerShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.isSuspended

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.isTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.prepareNotifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokens)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.requester

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.resourceCollecting

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.sacksHelper

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.sendSeenToys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.setCustomizationObjectLevelUp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.setFriendsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.setHangToyEffectEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.setIsPiggyOpenAnimationTriggered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isTriggered)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.setIsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisited)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.setIsSacksMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.setLastViewedTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, menuName, tabName, isReset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.setPiggyTokensCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, amount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.setResourceTypeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resource)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.setResourceTypeTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resource)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.setSomethingVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.setWidgetLevelUpAnimationEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.showStateMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.surpriseBannerHelper

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController"
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_initialize", 
    "getBalancePluginPath", 
    "getDayId", 
    "getIsWalletAvailable", 
    "getResourcesType", 
    "onAccept", 
    "onCancel", 
    "onSwitchToBoxes", 
    "resources", 
    "setBalancePluginPath", 
    "setDayId", 
    "setIsWalletAvailable"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel"
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel.getBalancePluginPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel"
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel.getDayId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel"
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel.getIsWalletAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel"
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel.getResourcesType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel"
}

**Additional Topics:** Resources and Configuration

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel.resources

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel"
}

**Additional Topics:** Resources and Configuration

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel.setBalancePluginPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel"
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel.setDayId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel"
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel.setIsWalletAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel"
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_BALANCE_PANEL_RESOURCE", 
    "_PurchaseDialogView__hoController", 
    "_PurchaseDialogView__onOpenBoxes", 
    "_PurchaseDialogView__onSwitchResource", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_fillModel", 
    "_getChildComponents", 
    "_getEvents", 
    "_updatePrice", 
    "createToolTipContent", 
    "viewModel"
  ], 
  "bases": [
    "advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView"
  ]
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogView._PurchaseDialogView__onOpenBoxes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogView"
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogView._PurchaseDialogView__onSwitchResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogView"
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogView._fillModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogView"
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogView._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogView"
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogView._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogView"
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogView._updatePrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogView"
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogView.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogView"
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogView"
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.R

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

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.Resource

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "AMBER", 
    "ANYRESOURCE", 
    "CRYSTAL", 
    "EMERALD", 
    "IRON", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.Resource._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.Resource"
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceBalancePanel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_ResourceBalancePanel__getCollectState", 
    "_ResourceBalancePanel__hoController", 
    "_ResourceBalancePanel__onBalanceUpdated", 
    "_ResourceBalancePanel__onCollectResources", 
    "_ResourceBalancePanel__onGoToResources", 
    "_ResourceBalancePanel__onWalletChanged", 
    "_ResourceBalancePanel__updateCollecting", 
    "_ResourceBalancePanel__updateResources", 
    "_ResourceBalancePanel__wallet", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getEvents", 
    "_onLoading", 
    "createPopOverContent", 
    "createToolTipContent", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_component.ViewComponent"
  ]
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceBalancePanel._ResourceBalancePanel__getCollectState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceBalancePanel"
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceBalancePanel._ResourceBalancePanel__onBalanceUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceBalancePanel"
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceBalancePanel._ResourceBalancePanel__onCollectResources

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceBalancePanel"
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceBalancePanel._ResourceBalancePanel__onGoToResources

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceBalancePanel"
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceBalancePanel._ResourceBalancePanel__onWalletChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceBalancePanel"
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceBalancePanel._ResourceBalancePanel__updateCollecting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceBalancePanel"
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceBalancePanel._ResourceBalancePanel__updateResources

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceBalancePanel"
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceBalancePanel._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceBalancePanel"
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceBalancePanel._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceBalancePanel"
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceBalancePanel._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceBalancePanel"
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceBalancePanel.createPopOverContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceBalancePanel"
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceBalancePanel.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceBalancePanel"
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceBalancePanel.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceBalancePanel"
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "getTooltipContentId", 
    "getType", 
    "setTooltipContentId", 
    "setType"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceModel"
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceModel.getTooltipContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceModel"
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceModel.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceModel"
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceModel.setTooltipContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceModel"
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceModel.setType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceModel"
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceTooltip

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
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.pub.view_impl.ViewImpl"
  ]
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resourceType, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceTooltip"
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceTooltip"
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent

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

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent._ViewComponent__constructChildFromFactory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resId, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent"
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent._ViewComponent__onChildEnabledChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent"
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent._constructChild

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent"
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent"
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent._getChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent"
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent._getChildComponents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent"
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent._getRoot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent"
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent._initChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent"
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent"
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent._prepareChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent"
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent._prepareChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent"
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent._registerChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent"
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent._removeChildren

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent"
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent._setChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId, child)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent"
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent._unregisterChild

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, uid, destroy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent"
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent.dependencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent"
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent.dependents

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent"
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent.getChildByPosId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, posId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent"
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent"
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent.prepare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent"
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent.setEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent"
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view._logger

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

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.replaceNoneKwargsModel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.showLootBoxEntry

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.Resource - **INHERITS** -> enum.Enum (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.Resource - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.Resource._member_type_ (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView - **INHERITS** -> gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogBaseView (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView.getTooltipData (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView._finalize (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView._BasePurchaseDialogView__onWalletStatusChanged (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView - **DECLARES_PROPERTY** -> advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView.viewModel (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView._onClose (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView._getEvents (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView._fillModel (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView._BasePurchaseDialogView__onSettingsChanged (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView._setCurrency (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView._onLoading (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView.createToolTip (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView._onAccept (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView._BasePurchaseDialogView__onBalanceUpdated (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView.createToolTipContent (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView._getAdditionalData (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView._updatePrice (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.HOCurrency - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent.setEnabled (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent._ViewComponent__constructChildFromFactory (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent._finalize (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent._initChildren (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent._prepareChild (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent - **DECLARES_PROPERTY** -> advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent.dependencies (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent.getChildByPosId (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent._setChild (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent._registerChild (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent._constructChild (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent.prepare (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent._onLoading (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent._prepareChildren (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent._removeChildren (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent._getChildComponents (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent._unregisterChild (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent._getRoot (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent - **DECLARES_PROPERTY** -> advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent.dependents (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent._getChild (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent.isEnabled (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ViewComponent._ViewComponent__onChildEnabledChanged (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel.setIsWalletAvailable (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel.getBalancePluginPath (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel._initialize (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel.getResourcesType (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel.getIsWalletAvailable (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel.getDayId (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel.setBalancePluginPath (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel - **DECLARES_PROPERTY** -> advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel.resources (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogModel.setDayId (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view - **IMPORTS** -> logging (Runtime module namespace reference)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceModel - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceModel._initialize (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceModel - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceModel.getType (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceModel - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceModel.getTooltipContentId (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceModel - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceModel.setTooltipContentId (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceModel - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceModel.setType (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceTooltip - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceTooltip._onLoading (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceTooltip - **DECLARES_PROPERTY** -> advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceTooltip.viewModel (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController - **INHERITS** -> skeletons.gui.game_control.IFestivityController (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.setLastViewedTab (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.setWidgetLevelUpAnimationEnd (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController - **DECLARES_PROPERTY** -> advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.customizationObjects (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.isSacksMarkerShown (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.sendSeenToys (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.isEnabled (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.isSuspended (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.setCustomizationObjectLevelUp (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.getSlotDescrs (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.getHangToyEffectEnabled (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController - **DECLARES_PROPERTY** -> advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.resourceCollecting (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.setPiggyTokensCount (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.isRestoringSlots (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.showStateMessage (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.getHangarEdgeColor (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController - **DECLARES_PROPERTY** -> advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.sacksHelper (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.setFriendsResourcesFinishVisited (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.checkForNewToys (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.getAllCollectedToysId (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.getToyDescr (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.getNumberOfSlotsByType (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.setIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.setResourceTypeFrom (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.setIsResourcesFinishVisited (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.chooseXPBonus (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.getInstalledToyInSlot (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.getResourceTypeFrom (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.setSomethingVisited (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.isMaxAtmosphereLevel (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.getTokenCount (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.setHangToyEffectEnabled (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.getEnvironmentState (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.getResourceTypeTo (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController - **DECLARES_PROPERTY** -> advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.surpriseBannerHelper (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController - **DECLARES_PROPERTY** -> advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.serverSettings (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.getHangarNameMask (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.getLevel (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.setIsSacksMarker (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.isFinished (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.getIsResourcesFinishVisited (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController - **DECLARES_PROPERTY** -> advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.currencies (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.getToysBySlot (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.isSackOwnerTokenReceived (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.checkForNewToysByType (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.prepareNotifications (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.isTokenReceived (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.isDogObtainTokenReceived (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController - **DECLARES_PROPERTY** -> advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.requester (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.convertResources (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.getLastViewedTab (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.hangToy (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.getPiggyTokensCount (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.getFriendsResourcesFinishVisited (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.getIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.setResourceTypeTo (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.IHolidayOpsController.checkForNewToysInSlot (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceBalancePanel - **INHERITS** -> gui.impl.pub.view_component.ViewComponent (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceBalancePanel - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceBalancePanel._ResourceBalancePanel__onWalletChanged (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceBalancePanel - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceBalancePanel._finalize (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceBalancePanel - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceBalancePanel._ResourceBalancePanel__onGoToResources (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceBalancePanel - **DECLARES_PROPERTY** -> advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceBalancePanel.viewModel (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceBalancePanel - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceBalancePanel._ResourceBalancePanel__getCollectState (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceBalancePanel - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceBalancePanel._ResourceBalancePanel__onCollectResources (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceBalancePanel - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceBalancePanel._ResourceBalancePanel__updateResources (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceBalancePanel - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceBalancePanel.createPopOverContent (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceBalancePanel - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceBalancePanel._ResourceBalancePanel__updateCollecting (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceBalancePanel - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceBalancePanel._onLoading (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceBalancePanel - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceBalancePanel._ResourceBalancePanel__onBalanceUpdated (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceBalancePanel - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceBalancePanel.createToolTipContent (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceBalancePanel - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.ResourceBalancePanel._getEvents (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view - **IMPORTS** -> typing (Runtime module namespace reference)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogView - **INHERITS** -> advent_calendar.gui.impl.lobby.feature.purchase_dialog_view.BasePurchaseDialogView (Runtime class __bases__)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogView - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogView._PurchaseDialogView__onSwitchResource (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogView - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogView._PurchaseDialogView__onOpenBoxes (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogView - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogView._getChildComponents (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogView - **DECLARES_PROPERTY** -> advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogView.viewModel (Runtime property descriptor)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogView - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogView.createToolTipContent (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogView - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogView._fillModel (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogView - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogView._getEvents (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogView - **DECLARES_METHOD** -> advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.PurchaseDialogView._updatePrice (Runtime class dictionary)
- advent_calendar_ho.gui.impl.lobby.feature.purchase_dialog_view.DialogButtons - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)