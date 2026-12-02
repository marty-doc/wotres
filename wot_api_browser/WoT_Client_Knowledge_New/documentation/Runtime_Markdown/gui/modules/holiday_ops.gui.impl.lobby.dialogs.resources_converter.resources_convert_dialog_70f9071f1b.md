# holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog
- **Objects:** 113
- **Updated:** 2026-12-02 11:19:14

## Objects

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

holiday_ops/scripts/client/holiday_ops/gui/impl/lobby/dialogs/resources_converter/resources_convert_dialog.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "DialogButtons", 
    "FullScreenDialogBaseView", 
    "HoResourceModel", 
    "IHolidayOpsController", 
    "IWalletController", 
    "NyMarketLackTheResTooltip", 
    "R", 
    "RESOURCES_ORDER", 
    "ResourceTooltip", 
    "ResourcesConvertDialogModel", 
    "ResourcesConvertDialogView", 
    "ViewSettings", 
    "absolute_import", 
    "dependency"
  ]
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.DialogButtons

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

**Additional Topics:** Resources and Configuration, Equipment and Consumables

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.FullScreenDialogBaseView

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

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.FullScreenDialogBaseView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.FullScreenDialogBaseView"
}

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.FullScreenDialogBaseView._getAdditionalData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.FullScreenDialogBaseView"
}

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.FullScreenDialogBaseView._setResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.FullScreenDialogBaseView"
}

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.FullScreenDialogBaseView.stopWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.FullScreenDialogBaseView"
}

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.FullScreenDialogBaseView.wait

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.FullScreenDialogBaseView"
}

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.HoResourceModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "getType", 
    "getValue", 
    "setType", 
    "setValue"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.HoResourceModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.HoResourceModel"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.HoResourceModel.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.HoResourceModel"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.HoResourceModel.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.HoResourceModel"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.HoResourceModel.setType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.HoResourceModel"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.HoResourceModel.setValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.HoResourceModel"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController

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

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.checkForNewToys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.checkForNewToysByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, objectType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.checkForNewToysInSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slot)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.chooseXPBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, choiceID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.convertResources

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.currencies

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.customizationObjects

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Vehicle Customization, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.getAllCollectedToysId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.getEnvironmentState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables, Maps and Environment

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.getFriendsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.getHangToyEffectEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Visual Effects, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.getHangarEdgeColor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables, Hangar and Garage

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.getHangarNameMask

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables, Hangar and Garage

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.getInstalledToyInSlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.getIsPiggyOpenAnimationTriggered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Animation, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.getIsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.getLastViewedTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, menuName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.getLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.getNumberOfSlotsByType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.getPiggyTokensCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.getResourceTypeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.getResourceTypeTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.getSlotDescrs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.getTokenCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.getToyDescr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (toyID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.getToysBySlot

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.hangToy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.isDogObtainTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.isFinished

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.isMaxAtmosphereLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.isRestoringSlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.isSackOwnerTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.isSacksMarkerShown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables, Battle Interface and HUD

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.isSuspended

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.isTokenReceived

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.prepareNotifications

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokens)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.requester

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.resourceCollecting

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.sacksHelper

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.sendSeenToys

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, slotID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.serverSettings

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.setCustomizationObjectLevelUp

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Vehicle Customization, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.setFriendsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, spaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables, Social Features and Communication

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.setHangToyEffectEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Visual Effects, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.setIsPiggyOpenAnimationTriggered

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isTriggered)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Animation, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.setIsResourcesFinishVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isVisited)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.setIsSacksMarker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables, Battle Interface and HUD

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.setLastViewedTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, menuName, tabName, isReset)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.setPiggyTokensCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, amount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.setResourceTypeFrom

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resource)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.setResourceTypeTo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resource)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.setSomethingVisited

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.setWidgetLevelUpAnimationEnd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.showStateMessage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.surpriseBannerHelper

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IWalletController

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

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IWalletController.componentsStatuses

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IWalletController"
}

**Additional Topics:** Entities and Components, Resources and Configuration

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IWalletController.isAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IWalletController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IWalletController.isNotAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IWalletController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IWalletController.isSyncing

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IWalletController"
}

**Additional Topics:** Resources and Configuration, Client-Server Communication, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IWalletController.status

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IWalletController"
}

**Additional Topics:** Resources and Configuration, Entities and Components, Equipment and Consumables

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.NyMarketLackTheResTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_NyMarketLackTheResTooltip__hoController", 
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

**Additional Topics:** Resources and Configuration, Equipment and Consumables

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.NyMarketLackTheResTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resourceType, price)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.NyMarketLackTheResTooltip"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.NyMarketLackTheResTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.NyMarketLackTheResTooltip"
}

**Additional Topics:** Resources and Configuration

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.R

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

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Equipment and Consumables

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourceTooltip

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

**Additional Topics:** Resources and Configuration, Equipment and Consumables

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourceTooltip._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, resourceType, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourceTooltip"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourceTooltip.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourceTooltip"
}

**Additional Topics:** Resources and Configuration

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_initialize", 
    "getIsWalletAvailable", 
    "getResourceFromType", 
    "getResourceToType", 
    "getResources", 
    "getResourcesType", 
    "onAccept", 
    "onCancel", 
    "resourceFrom", 
    "resourceTo", 
    "setIsWalletAvailable", 
    "setResources"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogModel"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogModel.getIsWalletAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogModel"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogModel.getResourceFromType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogModel"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogModel.getResourceToType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogModel"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogModel.getResources

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogModel"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogModel.getResourcesType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogModel"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogModel.resourceFrom

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogModel"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogModel.resourceTo

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogModel"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogModel.setIsWalletAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogModel"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogModel.setResources

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogModel"
}

**Additional Topics:** Resources and Configuration, Battle Modes and Scenarios, Equipment and Consumables

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_ResourcesConvertDialogView__fromResourceType", 
    "_ResourcesConvertDialogView__hoController", 
    "_ResourcesConvertDialogView__onBalanceUpdated", 
    "_ResourcesConvertDialogView__onWalletChanged", 
    "_ResourcesConvertDialogView__updateBalance", 
    "_ResourcesConvertDialogView__wallet", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_onAccept", 
    "_onCancel", 
    "_onLoading", 
    "createToolTipContent", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogBaseView"
  ]
}

**Additional Topics:** Resources and Configuration

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogView._ResourcesConvertDialogView__onBalanceUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogView"
}

**Additional Topics:** Resources and Configuration

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogView._ResourcesConvertDialogView__onWalletChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogView"
}

**Additional Topics:** Resources and Configuration

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogView._ResourcesConvertDialogView__updateBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogView"
}

**Additional Topics:** Resources and Configuration

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogView"
}

**Additional Topics:** Resources and Configuration

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogView._onAccept

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogView"
}

**Additional Topics:** Resources and Configuration

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogView._onCancel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogView"
}

**Additional Topics:** Resources and Configuration

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fromResourceType, fromValue, toResourceType, toValue, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogView"
}

**Additional Topics:** Resources and Configuration

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogView.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogView"
}

**Additional Topics:** Resources and Configuration

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogView"
}

**Additional Topics:** Resources and Configuration

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ViewSettings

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

**Additional Topics:** Resources and Configuration

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ViewSettings.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ViewSettings"
}

**Additional Topics:** Resources and Configuration

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ViewSettings.flags

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ViewSettings"
}

**Additional Topics:** Resources and Configuration

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ViewSettings.layoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ViewSettings"
}

**Additional Topics:** Resources and Configuration

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ViewSettings.model

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ViewSettings"
}

**Additional Topics:** Resources and Configuration

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ViewSettings.proxy

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ViewSettings"
}

**Additional Topics:** Resources and Configuration

### holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ViewSettings.sharedLayoutID

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ViewSettings"
}

**Additional Topics:** Resources and Configuration

## Relationships

- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.NyMarketLackTheResTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.NyMarketLackTheResTooltip - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.NyMarketLackTheResTooltip._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.NyMarketLackTheResTooltip - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.NyMarketLackTheResTooltip.viewModel (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.DialogButtons - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourceTooltip - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourceTooltip - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourceTooltip._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourceTooltip - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourceTooltip.viewModel (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.FullScreenDialogBaseView - **INHERITS** -> gui.impl.pub.view_impl.ViewImpl (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.FullScreenDialogBaseView - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.FullScreenDialogBaseView._finalize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.FullScreenDialogBaseView - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.FullScreenDialogBaseView.stopWaiting (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.FullScreenDialogBaseView - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.FullScreenDialogBaseView._getAdditionalData (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.FullScreenDialogBaseView - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.FullScreenDialogBaseView._setResult (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.FullScreenDialogBaseView - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.FullScreenDialogBaseView.wait (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogModel.getResourcesType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogModel.setIsWalletAvailable (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogModel.getResourceToType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogModel.getResourceFromType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogModel.getIsWalletAvailable (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogModel - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogModel.resourceTo (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogModel - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogModel.resourceFrom (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogModel.setResources (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogModel._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogModel.getResources (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.HoResourceModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.HoResourceModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.HoResourceModel.setValue (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.HoResourceModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.HoResourceModel._initialize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.HoResourceModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.HoResourceModel.getType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.HoResourceModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.HoResourceModel.getValue (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.HoResourceModel - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.HoResourceModel.setType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController - **INHERITS** -> skeletons.gui.game_control.IFestivityController (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.setLastViewedTab (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.setWidgetLevelUpAnimationEnd (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.customizationObjects (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.isSacksMarkerShown (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.sendSeenToys (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.isEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.isSuspended (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.setCustomizationObjectLevelUp (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.getSlotDescrs (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.getHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.resourceCollecting (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.setPiggyTokensCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.isRestoringSlots (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.showStateMessage (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.getFirstNonReceivedMarketPlaceCollectionData (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.getHangarEdgeColor (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.sacksHelper (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.setFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.checkForNewToys (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.getAllCollectedToysId (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.getToyDescr (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.getNumberOfSlotsByType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.setIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.setResourceTypeFrom (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.setIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.chooseXPBonus (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.getInstalledToyInSlot (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.getResourceTypeFrom (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.setSomethingVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.isMaxAtmosphereLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.getTokenCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.setHangToyEffectEnabled (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.getEnvironmentState (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.getResourceTypeTo (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.surpriseBannerHelper (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.serverSettings (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.getHangarNameMask (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.getLevel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.setIsSacksMarker (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.isFinished (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.getIsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.currencies (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.getToysBySlot (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.isSackOwnerTokenReceived (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.checkForNewToysByType (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.prepareNotifications (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.isTokenReceived (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.isDogObtainTokenReceived (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.requester (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.convertResources (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.getLastViewedTab (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.hangToy (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.getPiggyTokensCount (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.getFriendsResourcesFinishVisited (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.getIsPiggyOpenAnimationTriggered (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.setResourceTypeTo (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IHolidayOpsController.checkForNewToysInSlot (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IWalletController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IWalletController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IWalletController.status (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IWalletController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IWalletController.componentsStatuses (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IWalletController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IWalletController.isAvailable (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IWalletController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IWalletController.isNotAvailable (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IWalletController - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.IWalletController.isSyncing (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogView - **INHERITS** -> gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogBaseView (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogView - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogView._finalize (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogView - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogView._ResourcesConvertDialogView__onBalanceUpdated (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogView - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogView._onLoading (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogView - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogView._onAccept (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogView - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogView.viewModel (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogView - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogView.createToolTipContent (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogView - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogView._ResourcesConvertDialogView__onWalletChanged (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogView - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogView._ResourcesConvertDialogView__updateBalance (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogView - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ResourcesConvertDialogView._onCancel (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ViewSettings - **INHERITS** -> py2to3.patched_typing.Generic (Runtime class __bases__)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ViewSettings - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ViewSettings.sharedLayoutID (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ViewSettings - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ViewSettings.layoutID (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ViewSettings - **DECLARES_METHOD** -> holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ViewSettings.clear (Runtime class dictionary)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ViewSettings - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ViewSettings.flags (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ViewSettings - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ViewSettings.proxy (Runtime property descriptor)
- holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ViewSettings - **DECLARES_PROPERTY** -> holiday_ops.gui.impl.lobby.dialogs.resources_converter.resources_convert_dialog.ViewSettings.model (Runtime property descriptor)