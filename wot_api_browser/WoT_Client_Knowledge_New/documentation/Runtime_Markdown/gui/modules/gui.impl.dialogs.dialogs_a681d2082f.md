# gui.impl.dialogs.dialogs

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.dialogs.dialogs
- **Objects:** 201
- **Updated:** 2026-12-02 11:06:14

## Objects

### gui.impl.dialogs.dialogs

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/dialogs/dialogs.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 66, 
  "attribute_names": [
    "AsyncReturn", 
    "BaseDialog", 
    "BlueprintsConversionView", 
    "DialogButtons", 
    "DialogWindow", 
    "ExchangeToBuyItems", 
    "ExchangeToUpgradeDevice", 
    "FreeSkillConfirmationDialog", 
    "FullScreenDialogWindowWrapper", 
    "IGuiLoader", 
    "MentorAssignmentDialog", 
    "ProBoostConfirmDialog", 
    "ProBoostSwitchDialog", 
    "QuitGameDialogWindow", 
    "R", 
    "ServiceRecordCustomizationConfirmDialog", 
    "SingleDialogResult", 
    "SkillsTrainingConfirmDialog", 
    "SubscriptionAwardDialog", 
    "TrophyDeviceUpgradeConfirmView", 
    "UpgradableDeviceUpgradeConfirmView", 
    "WindowStatus", 
    "absolute_import", 
    "blueprintsConversion", 
    "dependency", 
    "isPremiumRetrainWarning", 
    "modernizedDeviceUpgradeConfirm", 
    "quitGame", 
    "show", 
    "showBaseDialog", 
    "showCrewBooksPurchaseDialog", 
    "showCustomBlurSingleDialog", 
    "showDismissTankmanDialog", 
    "showDocumentChangeDialog", 
    "showEnlargeBarracksDialog", 
    "showExchangeToBuyItemsDialog", 
    "showExchangeToUpgradeDeviceDialog", 
    "showFreeSkillConfirmationDialog", 
    "showLearnPerkConfirmationDialog", 
    "showMentorAssignmentConfirmDialog", 
    "showPerksDropDialog", 
    "showProBoostConfirmDialog", 
    "showProBoostSwitchDialog", 
    "showRecruitNewTankmanDialog", 
    "showRenewableSubscriptionRewardDialog", 
    "showRestoreTankmanDialog", 
    "showRetrainMassiveDialog", 
    "showRetrainPremiumVehicleDialog", 
    "showRetrainSingleDialog", 
    "showServiceRecordCustomizationConfirmDialog", 
    "showSimple", 
    "showSimpleWithResultData", 
    "showSingleDialog", 
    "showSingleDialogWithResultData", 
    "showSkillsTrainingConfirmDialog", 
    "showSkinApplyDialog", 
    "trophyDeviceUpgradeConfirm", 
    "typing", 
    "wg_async", 
    "wg_await"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.dialogs.AsyncReturn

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

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### gui.impl.dialogs.dialogs.BaseDialog

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "BACKGROUND_IMAGE", 
    "DEFAULT_DIMMER_ALPHA", 
    "LAYOUT_ID", 
    "VIEW_MODEL", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_addButton", 
    "_buildButton", 
    "_dumpContentParams", 
    "_dumpResourcesParams", 
    "_getEvents", 
    "_onAction", 
    "_onLoading", 
    "_setButtons", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogBaseView"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.dialogs.BaseDialog.VIEW_MODEL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialogs.BaseDialog"
}

### gui.impl.dialogs.dialogs.BaseDialog._addButton

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, monoButton)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialogs.BaseDialog"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.dialogs.BaseDialog._buildButton

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialogs.BaseDialog"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.dialogs.BaseDialog._dumpContentParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialogs.BaseDialog"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.dialogs.BaseDialog._dumpResourcesParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialogs.BaseDialog"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables

### gui.impl.dialogs.dialogs.BaseDialog._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialogs.BaseDialog"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.dialogs.dialogs.BaseDialog._onAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialogs.BaseDialog"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.dialogs.BaseDialog._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialogs.BaseDialog"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.dialogs.BaseDialog._setButtons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialogs.BaseDialog"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.dialogs.BaseDialog.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.dialogs.BaseDialog"
}

### gui.impl.dialogs.dialogs.BlueprintsConversionView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "_BlueprintsConversionView__blueprints", 
    "_BlueprintsConversionView__getInitialNationalUsageCounts", 
    "_BlueprintsConversionView__onBlueprintsBalanceChanged", 
    "_BlueprintsConversionView__onBlueprintsModeChanged", 
    "_BlueprintsConversionView__onBlueprintsSettingsChanged", 
    "_BlueprintsConversionView__onSelectItem", 
    "_BlueprintsConversionView__onSliderShift", 
    "_BlueprintsConversionView__setBalanceBlock", 
    "_BlueprintsConversionView__setNationalPriceOptions", 
    "_BlueprintsConversionView__setUsedFragmentsPrice", 
    "_BlueprintsConversionView__triggerSyncInitiator", 
    "_BlueprintsConversionView__updateBallanceBlock", 
    "_BlueprintsConversionView__updateBlocks", 
    "_BlueprintsConversionView__updateNotEnoughFields", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_getAdditionalData", 
    "_initialize", 
    "_onLoading", 
    "createToolTip", 
    "createToolTipContent", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogView"
  ]
}

### gui.impl.dialogs.dialogs.BlueprintsConversionView._BlueprintsConversionView__blueprints

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.dialogs.BlueprintsConversionView"
}

### gui.impl.dialogs.dialogs.BlueprintsConversionView._BlueprintsConversionView__getInitialNationalUsageCounts

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialogs.BlueprintsConversionView"
}

### gui.impl.dialogs.dialogs.BlueprintsConversionView._BlueprintsConversionView__onBlueprintsBalanceChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialogs.BlueprintsConversionView"
}

### gui.impl.dialogs.dialogs.BlueprintsConversionView._BlueprintsConversionView__onBlueprintsModeChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialogs.BlueprintsConversionView"
}

### gui.impl.dialogs.dialogs.BlueprintsConversionView._BlueprintsConversionView__onBlueprintsSettingsChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialogs.BlueprintsConversionView"
}

### gui.impl.dialogs.dialogs.BlueprintsConversionView._BlueprintsConversionView__onSelectItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialogs.BlueprintsConversionView"
}

### gui.impl.dialogs.dialogs.BlueprintsConversionView._BlueprintsConversionView__onSliderShift

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialogs.BlueprintsConversionView"
}

### gui.impl.dialogs.dialogs.BlueprintsConversionView._BlueprintsConversionView__setBalanceBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fragmentsBalance)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialogs.BlueprintsConversionView"
}

### gui.impl.dialogs.dialogs.BlueprintsConversionView._BlueprintsConversionView__setNationalPriceOptions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, optionsArray)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialogs.BlueprintsConversionView"
}

### gui.impl.dialogs.dialogs.BlueprintsConversionView._BlueprintsConversionView__setUsedFragmentsPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mainPriceModel, usedAdditionalPrice)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialogs.BlueprintsConversionView"
}

### gui.impl.dialogs.dialogs.BlueprintsConversionView._BlueprintsConversionView__triggerSyncInitiator

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialogs.BlueprintsConversionView"
}

### gui.impl.dialogs.dialogs.BlueprintsConversionView._BlueprintsConversionView__updateBallanceBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, fragmentsBallance)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialogs.BlueprintsConversionView"
}

### gui.impl.dialogs.dialogs.BlueprintsConversionView._BlueprintsConversionView__updateBlocks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialogs.BlueprintsConversionView"
}

### gui.impl.dialogs.dialogs.BlueprintsConversionView._BlueprintsConversionView__updateNotEnoughFields

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, priceOptions, usedPrices)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialogs.BlueprintsConversionView"
}

### gui.impl.dialogs.dialogs.BlueprintsConversionView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialogs.BlueprintsConversionView"
}

### gui.impl.dialogs.dialogs.BlueprintsConversionView._getAdditionalData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialogs.BlueprintsConversionView"
}

### gui.impl.dialogs.dialogs.BlueprintsConversionView._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialogs.BlueprintsConversionView"
}

### gui.impl.dialogs.dialogs.BlueprintsConversionView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialogs.BlueprintsConversionView"
}

### gui.impl.dialogs.dialogs.BlueprintsConversionView.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialogs.BlueprintsConversionView"
}

### gui.impl.dialogs.dialogs.BlueprintsConversionView.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialogs.BlueprintsConversionView"
}

### gui.impl.dialogs.dialogs.BlueprintsConversionView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.dialogs.BlueprintsConversionView"
}

### gui.impl.dialogs.dialogs.DialogButtons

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

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.dialogs.DialogWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "_DialogWindow__blur", 
    "_DialogWindow__buttonToFocus", 
    "_DialogWindow__event", 
    "_DialogWindow__focusInited", 
    "_DialogWindow__result", 
    "_DialogWindow__scope", 
    "_addButton", 
    "_finalize", 
    "_getButton", 
    "_getResultData", 
    "_initialize", 
    "_onButtonClick", 
    "_onClosed", 
    "_onFocus", 
    "_removeAllButtons", 
    "_setAnimationHighlight", 
    "_setBackgroundImage", 
    "_setButtonEnabled", 
    "_setIconHighlight", 
    "_setPreset", 
    "_setShowSoundId", 
    "bottomContentViewModel", 
    "contentViewModel", 
    "gui", 
    "viewModel", 
    "wait"
  ], 
  "bases": [
    "frameworks.wulf.windows_system.window.Window"
  ]
}

### gui.impl.dialogs.dialogs.DialogWindow._addButton

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialogs.DialogWindow"
}

### gui.impl.dialogs.dialogs.DialogWindow._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialogs.DialogWindow"
}

### gui.impl.dialogs.dialogs.DialogWindow._getButton

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialogs.DialogWindow"
}

### gui.impl.dialogs.dialogs.DialogWindow._getResultData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialogs.DialogWindow"
}

### gui.impl.dialogs.dialogs.DialogWindow._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialogs.DialogWindow"
}

### gui.impl.dialogs.dialogs.DialogWindow._onButtonClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialogs.DialogWindow"
}

### gui.impl.dialogs.dialogs.DialogWindow._onClosed

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialogs.DialogWindow"
}

### gui.impl.dialogs.dialogs.DialogWindow._onFocus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, focused)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialogs.DialogWindow"
}

### gui.impl.dialogs.dialogs.DialogWindow._removeAllButtons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialogs.DialogWindow"
}

### gui.impl.dialogs.dialogs.DialogWindow._setAnimationHighlight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialogs.DialogWindow"
}

### gui.impl.dialogs.dialogs.DialogWindow._setBackgroundImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialogs.DialogWindow"
}

### gui.impl.dialogs.dialogs.DialogWindow._setButtonEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, buttonName, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialogs.DialogWindow"
}

### gui.impl.dialogs.dialogs.DialogWindow._setIconHighlight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialogs.DialogWindow"
}

### gui.impl.dialogs.dialogs.DialogWindow._setPreset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialogs.DialogWindow"
}

### gui.impl.dialogs.dialogs.DialogWindow._setShowSoundId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialogs.DialogWindow"
}

### gui.impl.dialogs.dialogs.DialogWindow.bottomContentViewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.dialogs.DialogWindow"
}

### gui.impl.dialogs.dialogs.DialogWindow.contentViewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.dialogs.DialogWindow"
}

### gui.impl.dialogs.dialogs.DialogWindow.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.dialogs.DialogWindow"
}

### gui.impl.dialogs.dialogs.DialogWindow.wait

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialogs.DialogWindow"
}

### gui.impl.dialogs.dialogs.ExchangeToBuyItems

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "gui.impl.lobby.dialogs.exchange_with_items.ExchangeWithItems"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.dialogs.ExchangeToUpgradeDevice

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
    "_getContentClass"
  ], 
  "bases": [
    "gui.impl.lobby.dialogs.exchange_with_items.ExchangeWithItems"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.dialogs.ExchangeToUpgradeDevice._getContentClass

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialogs.ExchangeToUpgradeDevice"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.dialogs.FreeSkillConfirmationDialog

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "_FreeSkillConfirmationDialog__appLoader", 
    "_FreeSkillConfirmationDialog__skill", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_itemsCache", 
    "_onLoading"
  ], 
  "bases": [
    "gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.BaseCrewDialogTemplateView"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.dialogs.dialogs.FreeSkillConfirmationDialog._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialogs.FreeSkillConfirmationDialog"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.dialogs.dialogs.FullScreenDialogWindowWrapper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_FullScreenDialogWindowWrapper__NOTIFICATIONS_LOCK_KEY", 
    "_FullScreenDialogWindowWrapper__gui", 
    "_FullScreenDialogWindowWrapper__makeNotificationLockKey", 
    "_blur", 
    "_doBlur", 
    "_finalize", 
    "_initialize", 
    "_wrappedView", 
    "createIfNotExist", 
    "stopWaiting", 
    "wait"
  ], 
  "bases": [
    "gui.impl.pub.lobby_window.LobbyWindow"
  ]
}

### gui.impl.dialogs.dialogs.FullScreenDialogWindowWrapper._FullScreenDialogWindowWrapper__makeNotificationLockKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialogs.FullScreenDialogWindowWrapper"
}

### gui.impl.dialogs.dialogs.FullScreenDialogWindowWrapper._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialogs.FullScreenDialogWindowWrapper"
}

### gui.impl.dialogs.dialogs.FullScreenDialogWindowWrapper._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialogs.FullScreenDialogWindowWrapper"
}

### gui.impl.dialogs.dialogs.FullScreenDialogWindowWrapper.createIfNotExist

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialogs.FullScreenDialogWindowWrapper"
}

### gui.impl.dialogs.dialogs.FullScreenDialogWindowWrapper.stopWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialogs.FullScreenDialogWindowWrapper"
}

### gui.impl.dialogs.dialogs.FullScreenDialogWindowWrapper.wait

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialogs.FullScreenDialogWindowWrapper"
}

### gui.impl.dialogs.dialogs.IGuiLoader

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

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.dialogs.dialogs.IGuiLoader.entitiesFactory

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.dialogs.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.dialogs.dialogs.IGuiLoader.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialogs.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.dialogs.dialogs.IGuiLoader.formatters

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.dialogs.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.dialogs.dialogs.IGuiLoader.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialogs.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.dialogs.dialogs.IGuiLoader.layoutManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.dialogs.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.dialogs.dialogs.IGuiLoader.resourceManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.dialogs.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Resources and Configuration

### gui.impl.dialogs.dialogs.IGuiLoader.scale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.dialogs.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.dialogs.dialogs.IGuiLoader.systemLocale

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.dialogs.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Localization and Text, Platform and System Integration

### gui.impl.dialogs.dialogs.IGuiLoader.tutorial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.dialogs.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.dialogs.dialogs.IGuiLoader.uiLogger

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.dialogs.IGuiLoader"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Logging and Diagnostics

### gui.impl.dialogs.dialogs.IGuiLoader.windowsManager

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.dialogs.IGuiLoader"
}

### gui.impl.dialogs.dialogs.MentorAssignmentDialog

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "LAYOUT_ID", 
    "VIEW_MODEL", 
    "_MentorAssignmentDialog__getSkillLevel", 
    "_MentorAssignmentDialog__loseXp", 
    "_MentorAssignmentDialog__onInputChange", 
    "_MentorAssignmentDialog__sourceTankman", 
    "_MentorAssignmentDialog__targetTankman", 
    "_MentorAssignmentDialog__targetVehicle", 
    "_MentorAssignmentDialog__totalXp", 
    "_MentorAssignmentDialog__updateSubmitButton", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_appLoader", 
    "_finalize", 
    "_getEvents", 
    "_itemsCache", 
    "_itemsFactory", 
    "_onLoaded", 
    "_onLoading", 
    "_toolTipMgr", 
    "_updateData", 
    "createToolTip", 
    "createToolTipContent", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.BaseCrewDialogTemplateView"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.dialogs.MentorAssignmentDialog.VIEW_MODEL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialogs.MentorAssignmentDialog"
}

### gui.impl.dialogs.dialogs.MentorAssignmentDialog._MentorAssignmentDialog__getSkillLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isDonor, skillName, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialogs.MentorAssignmentDialog"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.dialogs.dialogs.MentorAssignmentDialog._MentorAssignmentDialog__onInputChange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialogs.MentorAssignmentDialog"
}

**Additional Topics:** Equipment and Consumables, Controls and Input

### gui.impl.dialogs.dialogs.MentorAssignmentDialog._MentorAssignmentDialog__updateSubmitButton

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialogs.MentorAssignmentDialog"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.dialogs.MentorAssignmentDialog._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialogs.MentorAssignmentDialog"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.dialogs.MentorAssignmentDialog._getEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialogs.MentorAssignmentDialog"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.dialogs.dialogs.MentorAssignmentDialog._onLoaded

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialogs.MentorAssignmentDialog"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.dialogs.MentorAssignmentDialog._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialogs.MentorAssignmentDialog"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.dialogs.MentorAssignmentDialog._updateData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialogs.MentorAssignmentDialog"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.dialogs.MentorAssignmentDialog.createToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialogs.MentorAssignmentDialog"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.dialogs.MentorAssignmentDialog.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialogs.MentorAssignmentDialog"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.dialogs.MentorAssignmentDialog.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.dialogs.MentorAssignmentDialog"
}

### gui.impl.dialogs.dialogs.ProBoostConfirmDialog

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
    "_buildContentParams", 
    "_buildResourcesParams", 
    "_onAction", 
    "_setButtons"
  ], 
  "bases": [
    "gui.impl.lobby.dialogs.wot_plus.base_dialog.BaseDialog"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.dialogs.ProBoostConfirmDialog._buildContentParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, contentParams)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialogs.ProBoostConfirmDialog"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.dialogs.ProBoostConfirmDialog._buildResourcesParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialogs.ProBoostConfirmDialog"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables

### gui.impl.dialogs.dialogs.ProBoostConfirmDialog._onAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialogs.ProBoostConfirmDialog"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.dialogs.ProBoostConfirmDialog._setButtons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialogs.ProBoostConfirmDialog"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.dialogs.ProBoostSwitchDialog

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "LAYOUT_ID", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_buildContentParams", 
    "_buildResourcesParams", 
    "_onAction", 
    "_setButtons"
  ], 
  "bases": [
    "gui.impl.lobby.dialogs.wot_plus.base_dialog.BaseDialog"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.dialogs.ProBoostSwitchDialog._buildContentParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, contentParams)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialogs.ProBoostSwitchDialog"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.dialogs.ProBoostSwitchDialog._buildResourcesParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, contentParams)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialogs.ProBoostSwitchDialog"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables

### gui.impl.dialogs.dialogs.ProBoostSwitchDialog._onAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialogs.ProBoostSwitchDialog"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.dialogs.ProBoostSwitchDialog._setButtons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialogs.ProBoostSwitchDialog"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.dialogs.QuitGameDialogWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_QuitGameDialogWindow__appLoader", 
    "_QuitGameDialogWindow__onResize", 
    "_battleApp", 
    "_finalize", 
    "_initialize", 
    "handleEscKey"
  ], 
  "bases": [
    "gui.impl.pub.dialog_window.DialogWindow", 
    "gui.Scaleform.managers.battle_input.BattleGUIKeyHandler"
  ]
}

### gui.impl.dialogs.dialogs.QuitGameDialogWindow._QuitGameDialogWindow__onResize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialogs.QuitGameDialogWindow"
}

### gui.impl.dialogs.dialogs.QuitGameDialogWindow._battleApp

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.dialogs.QuitGameDialogWindow"
}

### gui.impl.dialogs.dialogs.QuitGameDialogWindow._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialogs.QuitGameDialogWindow"
}

### gui.impl.dialogs.dialogs.QuitGameDialogWindow._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialogs.QuitGameDialogWindow"
}

### gui.impl.dialogs.dialogs.QuitGameDialogWindow.handleEscKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, isDown)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialogs.QuitGameDialogWindow"
}

### gui.impl.dialogs.dialogs.R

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

### gui.impl.dialogs.dialogs.ServiceRecordCustomizationConfirmDialog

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
    "_buildResourcesParams", 
    "_onAction", 
    "_setButtons"
  ], 
  "bases": [
    "gui.impl.lobby.dialogs.wot_plus.base_dialog.BaseDialog"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.dialogs.dialogs.ServiceRecordCustomizationConfirmDialog._buildResourcesParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialogs.ServiceRecordCustomizationConfirmDialog"
}

**Additional Topics:** Resources and Configuration, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.dialogs.dialogs.ServiceRecordCustomizationConfirmDialog._onAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialogs.ServiceRecordCustomizationConfirmDialog"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.dialogs.dialogs.ServiceRecordCustomizationConfirmDialog._setButtons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialogs.ServiceRecordCustomizationConfirmDialog"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.dialogs.dialogs.SingleDialogResult

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

SingleDialogResult(busy, result)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "busy", 
    "result"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.dialogs.SingleDialogResult._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialogs.SingleDialogResult"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.dialogs.SingleDialogResult._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new SingleDialogResult object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialogs.SingleDialogResult"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.dialogs.SingleDialogResult._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new SingleDialogResult object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialogs.SingleDialogResult"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.dialogs.SingleDialogResult.busy

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.dialogs.SingleDialogResult"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.dialogs.SingleDialogResult.result

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.dialogs.SingleDialogResult"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.dialogs.SkillsTrainingConfirmDialog

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "LAYOUT_ID", 
    "VIEW_MODEL", 
    "_SkillsTrainingConfirmDialog__availableSkillsData", 
    "_SkillsTrainingConfirmDialog__isClosed", 
    "_SkillsTrainingConfirmDialog__skillsList", 
    "_SkillsTrainingConfirmDialog__skillsRole", 
    "_SkillsTrainingConfirmDialog__tankman", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_closeClickHandler", 
    "_getAdditionalData", 
    "_onLoading", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.dialogs.dialog_template.DialogTemplateView"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.dialogs.dialogs.SkillsTrainingConfirmDialog.VIEW_MODEL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialogs.SkillsTrainingConfirmDialog"
}

**Additional Topics:** Battle Modes and Scenarios

### gui.impl.dialogs.dialogs.SkillsTrainingConfirmDialog._closeClickHandler

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialogs.SkillsTrainingConfirmDialog"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables, Events and Handlers

### gui.impl.dialogs.dialogs.SkillsTrainingConfirmDialog._getAdditionalData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialogs.SkillsTrainingConfirmDialog"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.dialogs.dialogs.SkillsTrainingConfirmDialog._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialogs.SkillsTrainingConfirmDialog"
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.dialogs.dialogs.SkillsTrainingConfirmDialog.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.dialogs.SkillsTrainingConfirmDialog"
}

**Additional Topics:** Battle Modes and Scenarios

### gui.impl.dialogs.dialogs.SubscriptionAwardDialog

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "LAYOUT_ID", 
    "_SubscriptionAwardDialog__buildBenefits", 
    "_SubscriptionAwardDialog__buildWotPlusCoreContent", 
    "_SubscriptionAwardDialog__buildWotPlusCoreResources", 
    "_SubscriptionAwardDialog__buildWotPlusProContent", 
    "_SubscriptionAwardDialog__buildWotPlusProResources", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_buildContentParams", 
    "_buildResourcesParams", 
    "_finalize", 
    "_onAction", 
    "_onInfo", 
    "_onLoading", 
    "_sendNotificationsOnClose", 
    "_setButtons", 
    "_systemMessages", 
    "_wotPlusCtrl"
  ], 
  "bases": [
    "gui.impl.lobby.dialogs.wot_plus.base_dialog.BaseDialog"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.dialogs.SubscriptionAwardDialog._SubscriptionAwardDialog__buildBenefits

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, benefitsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialogs.SubscriptionAwardDialog"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.dialogs.SubscriptionAwardDialog._SubscriptionAwardDialog__buildWotPlusCoreContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialogs.SubscriptionAwardDialog"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.dialogs.SubscriptionAwardDialog._SubscriptionAwardDialog__buildWotPlusCoreResources

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialogs.SubscriptionAwardDialog"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables

### gui.impl.dialogs.dialogs.SubscriptionAwardDialog._SubscriptionAwardDialog__buildWotPlusProContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialogs.SubscriptionAwardDialog"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.dialogs.SubscriptionAwardDialog._SubscriptionAwardDialog__buildWotPlusProResources

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialogs.SubscriptionAwardDialog"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables

### gui.impl.dialogs.dialogs.SubscriptionAwardDialog._buildContentParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, unlockedTier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialogs.SubscriptionAwardDialog"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.dialogs.SubscriptionAwardDialog._buildResourcesParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, unlockedTier)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialogs.SubscriptionAwardDialog"
}

**Additional Topics:** Resources and Configuration, Equipment and Consumables

### gui.impl.dialogs.dialogs.SubscriptionAwardDialog._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialogs.SubscriptionAwardDialog"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.dialogs.SubscriptionAwardDialog._onAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialogs.SubscriptionAwardDialog"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.dialogs.SubscriptionAwardDialog._onInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialogs.SubscriptionAwardDialog"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.dialogs.SubscriptionAwardDialog._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialogs.SubscriptionAwardDialog"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.dialogs.SubscriptionAwardDialog._sendNotificationsOnClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialogs.SubscriptionAwardDialog"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication

### gui.impl.dialogs.dialogs.SubscriptionAwardDialog._setButtons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialogs.SubscriptionAwardDialog"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.dialogs.TrophyDeviceUpgradeConfirmView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_TrophyDeviceUpgradeConfirmView__appLoader", 
    "_TrophyDeviceUpgradeConfirmView__canPurchaseUpgrade", 
    "_TrophyDeviceUpgradeConfirmView__getSubmitBtnTooltip", 
    "_TrophyDeviceUpgradeConfirmView__goldOperationsEnabled", 
    "_TrophyDeviceUpgradeConfirmView__itemsCache", 
    "_TrophyDeviceUpgradeConfirmView__onMoneyUpdated", 
    "_TrophyDeviceUpgradeConfirmView__onWalletStatusChanged", 
    "_TrophyDeviceUpgradeConfirmView__setUpgradeCost", 
    "_TrophyDeviceUpgradeConfirmView__trophyBasicModule", 
    "_TrophyDeviceUpgradeConfirmView__upgradePrice", 
    "_TrophyDeviceUpgradeConfirmView__wallet", 
    "_finalize", 
    "_getResultData", 
    "_initialize"
  ], 
  "bases": [
    "gui.impl.pub.dialog_window.DialogWindow"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.dialogs.TrophyDeviceUpgradeConfirmView._TrophyDeviceUpgradeConfirmView__canPurchaseUpgrade

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialogs.TrophyDeviceUpgradeConfirmView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.dialogs.TrophyDeviceUpgradeConfirmView._TrophyDeviceUpgradeConfirmView__getSubmitBtnTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, canUpgrade)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialogs.TrophyDeviceUpgradeConfirmView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.dialogs.TrophyDeviceUpgradeConfirmView._TrophyDeviceUpgradeConfirmView__onMoneyUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialogs.TrophyDeviceUpgradeConfirmView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.dialogs.TrophyDeviceUpgradeConfirmView._TrophyDeviceUpgradeConfirmView__onWalletStatusChanged

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialogs.TrophyDeviceUpgradeConfirmView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.dialogs.TrophyDeviceUpgradeConfirmView._TrophyDeviceUpgradeConfirmView__setUpgradeCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialogs.TrophyDeviceUpgradeConfirmView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.dialogs.TrophyDeviceUpgradeConfirmView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialogs.TrophyDeviceUpgradeConfirmView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.dialogs.TrophyDeviceUpgradeConfirmView._getResultData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialogs.TrophyDeviceUpgradeConfirmView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.dialogs.TrophyDeviceUpgradeConfirmView._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialogs.TrophyDeviceUpgradeConfirmView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.dialogs.UpgradableDeviceUpgradeConfirmView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "LAYOUT_ID", 
    "VIEW_MODEL", 
    "_UpgradableDeviceUpgradeConfirmView__appLoader", 
    "_UpgradableDeviceUpgradeConfirmView__canGetMoreCurrency", 
    "_UpgradableDeviceUpgradeConfirmView__canPurchaseUpgrade", 
    "_UpgradableDeviceUpgradeConfirmView__currentModule", 
    "_UpgradableDeviceUpgradeConfirmView__getConfirmButtonTxtRes", 
    "_UpgradableDeviceUpgradeConfirmView__getSubmitTooltipFactory", 
    "_UpgradableDeviceUpgradeConfirmView__initBalance", 
    "_UpgradableDeviceUpgradeConfirmView__isSubmitDisabled", 
    "_UpgradableDeviceUpgradeConfirmView__itemsCache", 
    "_UpgradableDeviceUpgradeConfirmView__onDeconstructed", 
    "_UpgradableDeviceUpgradeConfirmView__onMoneyUpdated", 
    "_UpgradableDeviceUpgradeConfirmView__optDevicesUpdated", 
    "_UpgradableDeviceUpgradeConfirmView__setUpgradeCost", 
    "_UpgradableDeviceUpgradeConfirmView__updateUpgradeStatus", 
    "_UpgradableDeviceUpgradeConfirmView__upgradePrice", 
    "_UpgradableDeviceUpgradeConfirmView__vehicle", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry", 
    "_finalize", 
    "_onLoading", 
    "_setResult", 
    "viewModel"
  ], 
  "bases": [
    "gui.impl.dialogs.dialog_template.DialogTemplateView"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.dialogs.UpgradableDeviceUpgradeConfirmView.VIEW_MODEL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialogs.UpgradableDeviceUpgradeConfirmView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.dialogs.UpgradableDeviceUpgradeConfirmView._UpgradableDeviceUpgradeConfirmView__canGetMoreCurrency

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialogs.UpgradableDeviceUpgradeConfirmView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.dialogs.UpgradableDeviceUpgradeConfirmView._UpgradableDeviceUpgradeConfirmView__canPurchaseUpgrade

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialogs.UpgradableDeviceUpgradeConfirmView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.dialogs.UpgradableDeviceUpgradeConfirmView._UpgradableDeviceUpgradeConfirmView__getConfirmButtonTxtRes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialogs.UpgradableDeviceUpgradeConfirmView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.dialogs.UpgradableDeviceUpgradeConfirmView._UpgradableDeviceUpgradeConfirmView__getSubmitTooltipFactory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialogs.UpgradableDeviceUpgradeConfirmView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.dialogs.UpgradableDeviceUpgradeConfirmView._UpgradableDeviceUpgradeConfirmView__initBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialogs.UpgradableDeviceUpgradeConfirmView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.dialogs.UpgradableDeviceUpgradeConfirmView._UpgradableDeviceUpgradeConfirmView__isSubmitDisabled

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialogs.UpgradableDeviceUpgradeConfirmView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.dialogs.UpgradableDeviceUpgradeConfirmView._UpgradableDeviceUpgradeConfirmView__onMoneyUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialogs.UpgradableDeviceUpgradeConfirmView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.dialogs.UpgradableDeviceUpgradeConfirmView._UpgradableDeviceUpgradeConfirmView__optDevicesUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, _, diff)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialogs.UpgradableDeviceUpgradeConfirmView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.dialogs.UpgradableDeviceUpgradeConfirmView._UpgradableDeviceUpgradeConfirmView__setUpgradeCost

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialogs.UpgradableDeviceUpgradeConfirmView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.dialogs.UpgradableDeviceUpgradeConfirmView._UpgradableDeviceUpgradeConfirmView__updateUpgradeStatus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialogs.UpgradableDeviceUpgradeConfirmView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.dialogs.UpgradableDeviceUpgradeConfirmView._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialogs.UpgradableDeviceUpgradeConfirmView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.dialogs.UpgradableDeviceUpgradeConfirmView._onLoading

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialogs.UpgradableDeviceUpgradeConfirmView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.dialogs.UpgradableDeviceUpgradeConfirmView._setResult

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.dialogs.dialogs.UpgradableDeviceUpgradeConfirmView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.dialogs.UpgradableDeviceUpgradeConfirmView.viewModel

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.dialogs.dialogs.UpgradableDeviceUpgradeConfirmView"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.dialogs.WindowStatus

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

### gui.impl.dialogs.dialogs.blueprintsConversion

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.dialogs.isPremiumRetrainWarning

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics, Store and Purchases

### gui.impl.dialogs.dialogs.modernizedDeviceUpgradeConfirm

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Battle Modes and Scenarios

### gui.impl.dialogs.dialogs.quitGame

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.dialogs.show

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.dialogs.showBaseDialog

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.dialogs.showCrewBooksPurchaseDialog

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases

### gui.impl.dialogs.dialogs.showCustomBlurSingleDialog

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.dialogs.showDismissTankmanDialog

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.dialogs.dialogs.showDocumentChangeDialog

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.dialogs.showEnlargeBarracksDialog

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.dialogs.showExchangeToBuyItemsDialog

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.dialogs.showExchangeToUpgradeDeviceDialog

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.dialogs.showFreeSkillConfirmationDialog

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.dialogs.dialogs.showLearnPerkConfirmationDialog

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.dialogs.dialogs.showMentorAssignmentConfirmDialog

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.dialogs.showPerksDropDialog

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Crew and Skills, Equipment and Consumables

### gui.impl.dialogs.dialogs.showProBoostConfirmDialog

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.dialogs.showProBoostSwitchDialog

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.dialogs.showRecruitNewTankmanDialog

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Vehicles

### gui.impl.dialogs.dialogs.showRenewableSubscriptionRewardDialog

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.dialogs.dialogs.showRestoreTankmanDialog

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Store and Purchases, Vehicles

### gui.impl.dialogs.dialogs.showRetrainMassiveDialog

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.dialogs.showRetrainPremiumVehicleDialog

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Store and Purchases, Vehicles

### gui.impl.dialogs.dialogs.showRetrainSingleDialog

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.dialogs.showServiceRecordCustomizationConfirmDialog

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage

### gui.impl.dialogs.dialogs.showSimple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.dialogs.showSimpleWithResultData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.dialogs.showSingleDialog

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.dialogs.showSingleDialogWithResultData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.dialogs.showSkillsTrainingConfirmDialog

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, Crew and Skills, Equipment and Consumables

### gui.impl.dialogs.dialogs.showSkinApplyDialog

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.dialogs.trophyDeviceUpgradeConfirm

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.impl.dialogs.dialogs.wg_async

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### gui.impl.dialogs.dialogs.wg_await

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

## Relationships

- gui.impl.dialogs.dialogs.SubscriptionAwardDialog - **INHERITS** -> gui.impl.lobby.dialogs.wot_plus.base_dialog.BaseDialog (Runtime class __bases__)
- gui.impl.dialogs.dialogs.SubscriptionAwardDialog - **DECLARES_METHOD** -> gui.impl.dialogs.dialogs.SubscriptionAwardDialog._finalize (Runtime class dictionary)
- gui.impl.dialogs.dialogs.SubscriptionAwardDialog - **DECLARES_METHOD** -> gui.impl.dialogs.dialogs.SubscriptionAwardDialog._buildContentParams (Runtime class dictionary)
- gui.impl.dialogs.dialogs.SubscriptionAwardDialog - **DECLARES_METHOD** -> gui.impl.dialogs.dialogs.SubscriptionAwardDialog._SubscriptionAwardDialog__buildWotPlusProContent (Runtime class dictionary)
- gui.impl.dialogs.dialogs.SubscriptionAwardDialog - **DECLARES_METHOD** -> gui.impl.dialogs.dialogs.SubscriptionAwardDialog._onAction (Runtime class dictionary)
- gui.impl.dialogs.dialogs.SubscriptionAwardDialog - **DECLARES_METHOD** -> gui.impl.dialogs.dialogs.SubscriptionAwardDialog._buildResourcesParams (Runtime class dictionary)
- gui.impl.dialogs.dialogs.SubscriptionAwardDialog - **DECLARES_METHOD** -> gui.impl.dialogs.dialogs.SubscriptionAwardDialog._SubscriptionAwardDialog__buildWotPlusCoreContent (Runtime class dictionary)
- gui.impl.dialogs.dialogs.SubscriptionAwardDialog - **DECLARES_METHOD** -> gui.impl.dialogs.dialogs.SubscriptionAwardDialog._onLoading (Runtime class dictionary)
- gui.impl.dialogs.dialogs.SubscriptionAwardDialog - **DECLARES_METHOD** -> gui.impl.dialogs.dialogs.SubscriptionAwardDialog._sendNotificationsOnClose (Runtime class dictionary)
- gui.impl.dialogs.dialogs.SubscriptionAwardDialog - **DECLARES_METHOD** -> gui.impl.dialogs.dialogs.SubscriptionAwardDialog._onInfo (Runtime class dictionary)
- gui.impl.dialogs.dialogs.SubscriptionAwardDialog - **DECLARES_METHOD** -> gui.impl.dialogs.dialogs.SubscriptionAwardDialog._SubscriptionAwardDialog__buildWotPlusProResources (Runtime class dictionary)
- gui.impl.dialogs.dialogs.SubscriptionAwardDialog - **DECLARES_METHOD** -> gui.impl.dialogs.dialogs.SubscriptionAwardDialog._SubscriptionAwardDialog__buildWotPlusCoreResources (Runtime class dictionary)
- gui.impl.dialogs.dialogs.SubscriptionAwardDialog - **DECLARES_METHOD** -> gui.impl.dialogs.dialogs.SubscriptionAwardDialog._SubscriptionAwardDialog__buildBenefits (Runtime class dictionary)
- gui.impl.dialogs.dialogs.SubscriptionAwardDialog - **DECLARES_METHOD** -> gui.impl.dialogs.dialogs.SubscriptionAwardDialog._setButtons (Runtime class dictionary)
- gui.impl.dialogs.dialogs.ExchangeToBuyItems - **INHERITS** -> gui.impl.lobby.dialogs.exchange_with_items.ExchangeWithItems (Runtime class __bases__)
- gui.impl.dialogs.dialogs.UpgradableDeviceUpgradeConfirmView - **INHERITS** -> gui.impl.dialogs.dialog_template.DialogTemplateView (Runtime class __bases__)
- gui.impl.dialogs.dialogs.UpgradableDeviceUpgradeConfirmView - **DECLARES_METHOD** -> gui.impl.dialogs.dialogs.UpgradableDeviceUpgradeConfirmView._UpgradableDeviceUpgradeConfirmView__updateUpgradeStatus (Runtime class dictionary)
- gui.impl.dialogs.dialogs.UpgradableDeviceUpgradeConfirmView - **DECLARES_METHOD** -> gui.impl.dialogs.dialogs.UpgradableDeviceUpgradeConfirmView._finalize (Runtime class dictionary)
- gui.impl.dialogs.dialogs.UpgradableDeviceUpgradeConfirmView - **DECLARES_PROPERTY** -> gui.impl.dialogs.dialogs.UpgradableDeviceUpgradeConfirmView.viewModel (Runtime property descriptor)
- gui.impl.dialogs.dialogs.UpgradableDeviceUpgradeConfirmView - **DECLARES_METHOD** -> gui.impl.dialogs.dialogs.UpgradableDeviceUpgradeConfirmView._UpgradableDeviceUpgradeConfirmView__isSubmitDisabled (Runtime class dictionary)
- gui.impl.dialogs.dialogs.UpgradableDeviceUpgradeConfirmView - **DECLARES_METHOD** -> gui.impl.dialogs.dialogs.UpgradableDeviceUpgradeConfirmView._UpgradableDeviceUpgradeConfirmView__canPurchaseUpgrade (Runtime class dictionary)
- gui.impl.dialogs.dialogs.UpgradableDeviceUpgradeConfirmView - **DECLARES_METHOD** -> gui.impl.dialogs.dialogs.UpgradableDeviceUpgradeConfirmView._UpgradableDeviceUpgradeConfirmView__initBalance (Runtime class dictionary)
- gui.impl.dialogs.dialogs.UpgradableDeviceUpgradeConfirmView - **DECLARES_METHOD** -> gui.impl.dialogs.dialogs.UpgradableDeviceUpgradeConfirmView._UpgradableDeviceUpgradeConfirmView__getSubmitTooltipFactory (Runtime class dictionary)
- gui.impl.dialogs.dialogs.UpgradableDeviceUpgradeConfirmView - **DECLARES_METHOD** -> gui.impl.dialogs.dialogs.UpgradableDeviceUpgradeConfirmView.VIEW_MODEL (Runtime class dictionary)
- gui.impl.dialogs.dialogs.UpgradableDeviceUpgradeConfirmView - **DECLARES_METHOD** -> gui.impl.dialogs.dialogs.UpgradableDeviceUpgradeConfirmView._UpgradableDeviceUpgradeConfirmView__canGetMoreCurrency (Runtime class dictionary)
- gui.impl.dialogs.dialogs.UpgradableDeviceUpgradeConfirmView - **DECLARES_METHOD** -> gui.impl.dialogs.dialogs.UpgradableDeviceUpgradeConfirmView._UpgradableDeviceUpgradeConfirmView__setUpgradeCost (Runtime class dictionary)
- gui.impl.dialogs.dialogs.UpgradableDeviceUpgradeConfirmView - **DECLARES_METHOD** -> gui.impl.dialogs.dialogs.UpgradableDeviceUpgradeConfirmView._onLoading (Runtime class dictionary)
- gui.impl.dialogs.dialogs.UpgradableDeviceUpgradeConfirmView - **DECLARES_METHOD** -> gui.impl.dialogs.dialogs.UpgradableDeviceUpgradeConfirmView._UpgradableDeviceUpgradeConfirmView__onMoneyUpdated (Runtime class dictionary)
- gui.impl.dialogs.dialogs.UpgradableDeviceUpgradeConfirmView - **DECLARES_METHOD** -> gui.impl.dialogs.dialogs.UpgradableDeviceUpgradeConfirmView._UpgradableDeviceUpgradeConfirmView__optDevicesUpdated (Runtime class dictionary)
- gui.impl.dialogs.dialogs.UpgradableDeviceUpgradeConfirmView - **DECLARES_METHOD** -> gui.impl.dialogs.dialogs.UpgradableDeviceUpgradeConfirmView._UpgradableDeviceUpgradeConfirmView__getConfirmButtonTxtRes (Runtime class dictionary)
- gui.impl.dialogs.dialogs.UpgradableDeviceUpgradeConfirmView - **DECLARES_METHOD** -> gui.impl.dialogs.dialogs.UpgradableDeviceUpgradeConfirmView._setResult (Runtime class dictionary)
- gui.impl.dialogs.dialogs.MentorAssignmentDialog - **INHERITS** -> gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.BaseCrewDialogTemplateView (Runtime class __bases__)
- gui.impl.dialogs.dialogs.MentorAssignmentDialog - **DECLARES_METHOD** -> gui.impl.dialogs.dialogs.MentorAssignmentDialog._finalize (Runtime class dictionary)
- gui.impl.dialogs.dialogs.MentorAssignmentDialog - **DECLARES_METHOD** -> gui.impl.dialogs.dialogs.MentorAssignmentDialog._MentorAssignmentDialog__getSkillLevel (Runtime class dictionary)
- gui.impl.dialogs.dialogs.MentorAssignmentDialog - **DECLARES_PROPERTY** -> gui.impl.dialogs.dialogs.MentorAssignmentDialog.viewModel (Runtime property descriptor)
- gui.impl.dialogs.dialogs.MentorAssignmentDialog - **DECLARES_METHOD** -> gui.impl.dialogs.dialogs.MentorAssignmentDialog._getEvents (Runtime class dictionary)
- gui.impl.dialogs.dialogs.MentorAssignmentDialog - **DECLARES_METHOD** -> gui.impl.dialogs.dialogs.MentorAssignmentDialog.VIEW_MODEL (Runtime class dictionary)
- gui.impl.dialogs.dialogs.MentorAssignmentDialog - **DECLARES_METHOD** -> gui.impl.dialogs.dialogs.MentorAssignmentDialog._MentorAssignmentDialog__onInputChange (Runtime class dictionary)
- gui.impl.dialogs.dialogs.MentorAssignmentDialog - **DECLARES_METHOD** -> gui.impl.dialogs.dialogs.MentorAssignmentDialog._onLoading (Runtime class dictionary)
- gui.impl.dialogs.dialogs.MentorAssignmentDialog - **DECLARES_METHOD** -> gui.impl.dialogs.dialogs.MentorAssignmentDialog.createToolTip (Runtime class dictionary)
- gui.impl.dialogs.dialogs.MentorAssignmentDialog - **DECLARES_METHOD** -> gui.impl.dialogs.dialogs.MentorAssignmentDialog.createToolTipContent (Runtime class dictionary)
- gui.impl.dialogs.dialogs.MentorAssignmentDialog - **DECLARES_METHOD** -> gui.impl.dialogs.dialogs.MentorAssignmentDialog._MentorAssignmentDialog__updateSubmitButton (Runtime class dictionary)
- gui.impl.dialogs.dialogs.MentorAssignmentDialog - **DECLARES_METHOD** -> gui.impl.dialogs.dialogs.MentorAssignmentDialog._updateData (Runtime class dictionary)
- gui.impl.dialogs.dialogs.MentorAssignmentDialog - **DECLARES_METHOD** -> gui.impl.dialogs.dialogs.MentorAssignmentDialog._onLoaded (Runtime class dictionary)
- gui.impl.dialogs.dialogs.SkillsTrainingConfirmDialog - **INHERITS** -> gui.impl.dialogs.dialog_template.DialogTemplateView (Runtime class __bases__)
- gui.impl.dialogs.dialogs.SkillsTrainingConfirmDialog - **DECLARES_PROPERTY** -> gui.impl.dialogs.dialogs.SkillsTrainingConfirmDialog.viewModel (Runtime property descriptor)
- gui.impl.dialogs.dialogs.SkillsTrainingConfirmDialog - **DECLARES_METHOD** -> gui.impl.dialogs.dialogs.SkillsTrainingConfirmDialog._onLoading (Runtime class dictionary)
- gui.impl.dialogs.dialogs.SkillsTrainingConfirmDialog - **DECLARES_METHOD** -> gui.impl.dialogs.dialogs.SkillsTrainingConfirmDialog.VIEW_MODEL (Runtime class dictionary)
- gui.impl.dialogs.dialogs.SkillsTrainingConfirmDialog - **DECLARES_METHOD** -> gui.impl.dialogs.dialogs.SkillsTrainingConfirmDialog._getAdditionalData (Runtime class dictionary)
- gui.impl.dialogs.dialogs.SkillsTrainingConfirmDialog - **DECLARES_METHOD** -> gui.impl.dialogs.dialogs.SkillsTrainingConfirmDialog._closeClickHandler (Runtime class dictionary)
- gui.impl.dialogs.dialogs.WindowStatus - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.dialogs.dialogs.TrophyDeviceUpgradeConfirmView - **INHERITS** -> gui.impl.pub.dialog_window.DialogWindow (Runtime class __bases__)
- gui.impl.dialogs.dialogs.TrophyDeviceUpgradeConfirmView - **DECLARES_METHOD** -> gui.impl.dialogs.dialogs.TrophyDeviceUpgradeConfirmView._finalize (Runtime class dictionary)
- gui.impl.dialogs.dialogs.TrophyDeviceUpgradeConfirmView - **DECLARES_METHOD** -> gui.impl.dialogs.dialogs.TrophyDeviceUpgradeConfirmView._initialize (Runtime class dictionary)
- gui.impl.dialogs.dialogs.TrophyDeviceUpgradeConfirmView - **DECLARES_METHOD** -> gui.impl.dialogs.dialogs.TrophyDeviceUpgradeConfirmView._getResultData (Runtime class dictionary)
- gui.impl.dialogs.dialogs.TrophyDeviceUpgradeConfirmView - **DECLARES_METHOD** -> gui.impl.dialogs.dialogs.TrophyDeviceUpgradeConfirmView._TrophyDeviceUpgradeConfirmView__onWalletStatusChanged (Runtime class dictionary)
- gui.impl.dialogs.dialogs.TrophyDeviceUpgradeConfirmView - **DECLARES_METHOD** -> gui.impl.dialogs.dialogs.TrophyDeviceUpgradeConfirmView._TrophyDeviceUpgradeConfirmView__setUpgradeCost (Runtime class dictionary)
- gui.impl.dialogs.dialogs.TrophyDeviceUpgradeConfirmView - **DECLARES_METHOD** -> gui.impl.dialogs.dialogs.TrophyDeviceUpgradeConfirmView._TrophyDeviceUpgradeConfirmView__canPurchaseUpgrade (Runtime class dictionary)
- gui.impl.dialogs.dialogs.TrophyDeviceUpgradeConfirmView - **DECLARES_METHOD** -> gui.impl.dialogs.dialogs.TrophyDeviceUpgradeConfirmView._TrophyDeviceUpgradeConfirmView__getSubmitBtnTooltip (Runtime class dictionary)
- gui.impl.dialogs.dialogs.TrophyDeviceUpgradeConfirmView - **DECLARES_METHOD** -> gui.impl.dialogs.dialogs.TrophyDeviceUpgradeConfirmView._TrophyDeviceUpgradeConfirmView__onMoneyUpdated (Runtime class dictionary)
- gui.impl.dialogs.dialogs.ServiceRecordCustomizationConfirmDialog - **INHERITS** -> gui.impl.lobby.dialogs.wot_plus.base_dialog.BaseDialog (Runtime class __bases__)
- gui.impl.dialogs.dialogs.ServiceRecordCustomizationConfirmDialog - **DECLARES_METHOD** -> gui.impl.dialogs.dialogs.ServiceRecordCustomizationConfirmDialog._buildResourcesParams (Runtime class dictionary)
- gui.impl.dialogs.dialogs.ServiceRecordCustomizationConfirmDialog - **DECLARES_METHOD** -> gui.impl.dialogs.dialogs.ServiceRecordCustomizationConfirmDialog._setButtons (Runtime class dictionary)
- gui.impl.dialogs.dialogs.ServiceRecordCustomizationConfirmDialog - **DECLARES_METHOD** -> gui.impl.dialogs.dialogs.ServiceRecordCustomizationConfirmDialog._onAction (Runtime class dictionary)
- gui.impl.dialogs.dialogs.ProBoostSwitchDialog - **INHERITS** -> gui.impl.lobby.dialogs.wot_plus.base_dialog.BaseDialog (Runtime class __bases__)
- gui.impl.dialogs.dialogs.ProBoostSwitchDialog - **DECLARES_METHOD** -> gui.impl.dialogs.dialogs.ProBoostSwitchDialog._setButtons (Runtime class dictionary)
- gui.impl.dialogs.dialogs.ProBoostSwitchDialog - **DECLARES_METHOD** -> gui.impl.dialogs.dialogs.ProBoostSwitchDialog._buildContentParams (Runtime class dictionary)
- gui.impl.dialogs.dialogs.ProBoostSwitchDialog - **DECLARES_METHOD** -> gui.impl.dialogs.dialogs.ProBoostSwitchDialog._onAction (Runtime class dictionary)
- gui.impl.dialogs.dialogs.ProBoostSwitchDialog - **DECLARES_METHOD** -> gui.impl.dialogs.dialogs.ProBoostSwitchDialog._buildResourcesParams (Runtime class dictionary)
- gui.impl.dialogs.dialogs - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.impl.dialogs.dialogs.BaseDialog - **INHERITS** -> gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogBaseView (Runtime class __bases__)
- gui.impl.dialogs.dialogs.BaseDialog - **DECLARES_METHOD** -> gui.impl.dialogs.dialogs.BaseDialog._onLoading (Runtime class dictionary)
- gui.impl.dialogs.dialogs.BaseDialog - **DECLARES_METHOD** -> gui.impl.dialogs.dialogs.BaseDialog._setButtons (Runtime class dictionary)
- gui.impl.dialogs.dialogs.BaseDialog - **DECLARES_PROPERTY** -> gui.impl.dialogs.dialogs.BaseDialog.viewModel (Runtime property descriptor)
- gui.impl.dialogs.dialogs.BaseDialog - **DECLARES_METHOD** -> gui.impl.dialogs.dialogs.BaseDialog._dumpResourcesParams (Runtime class dictionary)
- gui.impl.dialogs.dialogs.BaseDialog - **DECLARES_METHOD** -> gui.impl.dialogs.dialogs.BaseDialog._buildButton (Runtime class dictionary)
- gui.impl.dialogs.dialogs.BaseDialog - **DECLARES_METHOD** -> gui.impl.dialogs.dialogs.BaseDialog._addButton (Runtime class dictionary)
- gui.impl.dialogs.dialogs.BaseDialog - **DECLARES_METHOD** -> gui.impl.dialogs.dialogs.BaseDialog._getEvents (Runtime class dictionary)
- gui.impl.dialogs.dialogs.BaseDialog - **DECLARES_METHOD** -> gui.impl.dialogs.dialogs.BaseDialog.VIEW_MODEL (Runtime class dictionary)
- gui.impl.dialogs.dialogs.BaseDialog - **DECLARES_METHOD** -> gui.impl.dialogs.dialogs.BaseDialog._dumpContentParams (Runtime class dictionary)
- gui.impl.dialogs.dialogs.BaseDialog - **DECLARES_METHOD** -> gui.impl.dialogs.dialogs.BaseDialog._onAction (Runtime class dictionary)
- gui.impl.dialogs.dialogs.DialogButtons - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.dialogs.dialogs.BlueprintsConversionView - **INHERITS** -> gui.impl.lobby.dialogs.full_screen_dialog_view.FullScreenDialogView (Runtime class __bases__)
- gui.impl.dialogs.dialogs.BlueprintsConversionView - **DECLARES_PROPERTY** -> gui.impl.dialogs.dialogs.BlueprintsConversionView._BlueprintsConversionView__blueprints (Runtime property descriptor)
- gui.impl.dialogs.dialogs.BlueprintsConversionView - **DECLARES_METHOD** -> gui.impl.dialogs.dialogs.BlueprintsConversionView._finalize (Runtime class dictionary)
- gui.impl.dialogs.dialogs.BlueprintsConversionView - **DECLARES_METHOD** -> gui.impl.dialogs.dialogs.BlueprintsConversionView.createToolTipContent (Runtime class dictionary)
- gui.impl.dialogs.dialogs.BlueprintsConversionView - **DECLARES_METHOD** -> gui.impl.dialogs.dialogs.BlueprintsConversionView._BlueprintsConversionView__setBalanceBlock (Runtime class dictionary)
- gui.impl.dialogs.dialogs.BlueprintsConversionView - **DECLARES_METHOD** -> gui.impl.dialogs.dialogs.BlueprintsConversionView._BlueprintsConversionView__setUsedFragmentsPrice (Runtime class dictionary)
- gui.impl.dialogs.dialogs.BlueprintsConversionView - **DECLARES_METHOD** -> gui.impl.dialogs.dialogs.BlueprintsConversionView._BlueprintsConversionView__onBlueprintsSettingsChanged (Runtime class dictionary)
- gui.impl.dialogs.dialogs.BlueprintsConversionView - **DECLARES_METHOD** -> gui.impl.dialogs.dialogs.BlueprintsConversionView._BlueprintsConversionView__triggerSyncInitiator (Runtime class dictionary)
- gui.impl.dialogs.dialogs.BlueprintsConversionView - **DECLARES_METHOD** -> gui.impl.dialogs.dialogs.BlueprintsConversionView._BlueprintsConversionView__updateBlocks (Runtime class dictionary)
- gui.impl.dialogs.dialogs.BlueprintsConversionView - **DECLARES_METHOD** -> gui.impl.dialogs.dialogs.BlueprintsConversionView._BlueprintsConversionView__onBlueprintsBalanceChanged (Runtime class dictionary)
- gui.impl.dialogs.dialogs.BlueprintsConversionView - **DECLARES_METHOD** -> gui.impl.dialogs.dialogs.BlueprintsConversionView._onLoading (Runtime class dictionary)
- gui.impl.dialogs.dialogs.BlueprintsConversionView - **DECLARES_METHOD** -> gui.impl.dialogs.dialogs.BlueprintsConversionView.createToolTip (Runtime class dictionary)
- gui.impl.dialogs.dialogs.BlueprintsConversionView - **DECLARES_METHOD** -> gui.impl.dialogs.dialogs.BlueprintsConversionView._BlueprintsConversionView__getInitialNationalUsageCounts (Runtime class dictionary)
- gui.impl.dialogs.dialogs.BlueprintsConversionView - **DECLARES_METHOD** -> gui.impl.dialogs.dialogs.BlueprintsConversionView._initialize (Runtime class dictionary)
- gui.impl.dialogs.dialogs.BlueprintsConversionView - **DECLARES_METHOD** -> gui.impl.dialogs.dialogs.BlueprintsConversionView._BlueprintsConversionView__updateBallanceBlock (Runtime class dictionary)
- gui.impl.dialogs.dialogs.BlueprintsConversionView - **DECLARES_PROPERTY** -> gui.impl.dialogs.dialogs.BlueprintsConversionView.viewModel (Runtime property descriptor)
- gui.impl.dialogs.dialogs.BlueprintsConversionView - **DECLARES_METHOD** -> gui.impl.dialogs.dialogs.BlueprintsConversionView._BlueprintsConversionView__setNationalPriceOptions (Runtime class dictionary)
- gui.impl.dialogs.dialogs.BlueprintsConversionView - **DECLARES_METHOD** -> gui.impl.dialogs.dialogs.BlueprintsConversionView._BlueprintsConversionView__onSelectItem (Runtime class dictionary)
- gui.impl.dialogs.dialogs.BlueprintsConversionView - **DECLARES_METHOD** -> gui.impl.dialogs.dialogs.BlueprintsConversionView._BlueprintsConversionView__onSliderShift (Runtime class dictionary)
- gui.impl.dialogs.dialogs.BlueprintsConversionView - **DECLARES_METHOD** -> gui.impl.dialogs.dialogs.BlueprintsConversionView._BlueprintsConversionView__onBlueprintsModeChanged (Runtime class dictionary)
- gui.impl.dialogs.dialogs.BlueprintsConversionView - **DECLARES_METHOD** -> gui.impl.dialogs.dialogs.BlueprintsConversionView._getAdditionalData (Runtime class dictionary)
- gui.impl.dialogs.dialogs.BlueprintsConversionView - **DECLARES_METHOD** -> gui.impl.dialogs.dialogs.BlueprintsConversionView._BlueprintsConversionView__updateNotEnoughFields (Runtime class dictionary)
- gui.impl.dialogs.dialogs.AsyncReturn - **INHERITS** -> exceptions.StopIteration (Runtime class __bases__)
- gui.impl.dialogs.dialogs.ExchangeToUpgradeDevice - **INHERITS** -> gui.impl.lobby.dialogs.exchange_with_items.ExchangeWithItems (Runtime class __bases__)
- gui.impl.dialogs.dialogs.ExchangeToUpgradeDevice - **DECLARES_METHOD** -> gui.impl.dialogs.dialogs.ExchangeToUpgradeDevice._getContentClass (Runtime class dictionary)
- gui.impl.dialogs.dialogs.QuitGameDialogWindow - **INHERITS** -> gui.impl.pub.dialog_window.DialogWindow (Runtime class __bases__)
- gui.impl.dialogs.dialogs.QuitGameDialogWindow - **INHERITS** -> gui.Scaleform.managers.battle_input.BattleGUIKeyHandler (Runtime class __bases__)
- gui.impl.dialogs.dialogs.QuitGameDialogWindow - **DECLARES_METHOD** -> gui.impl.dialogs.dialogs.QuitGameDialogWindow._finalize (Runtime class dictionary)
- gui.impl.dialogs.dialogs.QuitGameDialogWindow - **DECLARES_METHOD** -> gui.impl.dialogs.dialogs.QuitGameDialogWindow.handleEscKey (Runtime class dictionary)
- gui.impl.dialogs.dialogs.QuitGameDialogWindow - **DECLARES_METHOD** -> gui.impl.dialogs.dialogs.QuitGameDialogWindow._initialize (Runtime class dictionary)
- gui.impl.dialogs.dialogs.QuitGameDialogWindow - **DECLARES_PROPERTY** -> gui.impl.dialogs.dialogs.QuitGameDialogWindow._battleApp (Runtime property descriptor)
- gui.impl.dialogs.dialogs.QuitGameDialogWindow - **DECLARES_METHOD** -> gui.impl.dialogs.dialogs.QuitGameDialogWindow._QuitGameDialogWindow__onResize (Runtime class dictionary)
- gui.impl.dialogs.dialogs.ProBoostConfirmDialog - **INHERITS** -> gui.impl.lobby.dialogs.wot_plus.base_dialog.BaseDialog (Runtime class __bases__)
- gui.impl.dialogs.dialogs.ProBoostConfirmDialog - **DECLARES_METHOD** -> gui.impl.dialogs.dialogs.ProBoostConfirmDialog._setButtons (Runtime class dictionary)
- gui.impl.dialogs.dialogs.ProBoostConfirmDialog - **DECLARES_METHOD** -> gui.impl.dialogs.dialogs.ProBoostConfirmDialog._buildResourcesParams (Runtime class dictionary)
- gui.impl.dialogs.dialogs.ProBoostConfirmDialog - **DECLARES_METHOD** -> gui.impl.dialogs.dialogs.ProBoostConfirmDialog._buildContentParams (Runtime class dictionary)
- gui.impl.dialogs.dialogs.ProBoostConfirmDialog - **DECLARES_METHOD** -> gui.impl.dialogs.dialogs.ProBoostConfirmDialog._onAction (Runtime class dictionary)
- gui.impl.dialogs.dialogs.SingleDialogResult - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.impl.dialogs.dialogs.SingleDialogResult - **DECLARES_PROPERTY** -> gui.impl.dialogs.dialogs.SingleDialogResult.busy (Runtime property descriptor)
- gui.impl.dialogs.dialogs.SingleDialogResult - **DECLARES_METHOD** -> gui.impl.dialogs.dialogs.SingleDialogResult._make (Runtime class dictionary)
- gui.impl.dialogs.dialogs.SingleDialogResult - **DECLARES_METHOD** -> gui.impl.dialogs.dialogs.SingleDialogResult._replace (Runtime class dictionary)
- gui.impl.dialogs.dialogs.SingleDialogResult - **DECLARES_METHOD** -> gui.impl.dialogs.dialogs.SingleDialogResult._asdict (Runtime class dictionary)
- gui.impl.dialogs.dialogs.SingleDialogResult - **DECLARES_PROPERTY** -> gui.impl.dialogs.dialogs.SingleDialogResult.result (Runtime property descriptor)
- gui.impl.dialogs.dialogs.DialogWindow - **INHERITS** -> frameworks.wulf.windows_system.window.Window (Runtime class __bases__)
- gui.impl.dialogs.dialogs.DialogWindow - **DECLARES_METHOD** -> gui.impl.dialogs.dialogs.DialogWindow._setIconHighlight (Runtime class dictionary)
- gui.impl.dialogs.dialogs.DialogWindow - **DECLARES_METHOD** -> gui.impl.dialogs.dialogs.DialogWindow._finalize (Runtime class dictionary)
- gui.impl.dialogs.dialogs.DialogWindow - **DECLARES_METHOD** -> gui.impl.dialogs.dialogs.DialogWindow._setAnimationHighlight (Runtime class dictionary)
- gui.impl.dialogs.dialogs.DialogWindow - **DECLARES_METHOD** -> gui.impl.dialogs.dialogs.DialogWindow._setBackgroundImage (Runtime class dictionary)
- gui.impl.dialogs.dialogs.DialogWindow - **DECLARES_METHOD** -> gui.impl.dialogs.dialogs.DialogWindow._onFocus (Runtime class dictionary)
- gui.impl.dialogs.dialogs.DialogWindow - **DECLARES_METHOD** -> gui.impl.dialogs.dialogs.DialogWindow._setButtonEnabled (Runtime class dictionary)
- gui.impl.dialogs.dialogs.DialogWindow - **DECLARES_PROPERTY** -> gui.impl.dialogs.dialogs.DialogWindow.viewModel (Runtime property descriptor)
- gui.impl.dialogs.dialogs.DialogWindow - **DECLARES_METHOD** -> gui.impl.dialogs.dialogs.DialogWindow._getResultData (Runtime class dictionary)
- gui.impl.dialogs.dialogs.DialogWindow - **DECLARES_METHOD** -> gui.impl.dialogs.dialogs.DialogWindow._addButton (Runtime class dictionary)
- gui.impl.dialogs.dialogs.DialogWindow - **DECLARES_PROPERTY** -> gui.impl.dialogs.dialogs.DialogWindow.contentViewModel (Runtime property descriptor)
- gui.impl.dialogs.dialogs.DialogWindow - **DECLARES_METHOD** -> gui.impl.dialogs.dialogs.DialogWindow.wait (Runtime class dictionary)
- gui.impl.dialogs.dialogs.DialogWindow - **DECLARES_PROPERTY** -> gui.impl.dialogs.dialogs.DialogWindow.bottomContentViewModel (Runtime property descriptor)
- gui.impl.dialogs.dialogs.DialogWindow - **DECLARES_METHOD** -> gui.impl.dialogs.dialogs.DialogWindow._onClosed (Runtime class dictionary)
- gui.impl.dialogs.dialogs.DialogWindow - **DECLARES_METHOD** -> gui.impl.dialogs.dialogs.DialogWindow._setShowSoundId (Runtime class dictionary)
- gui.impl.dialogs.dialogs.DialogWindow - **DECLARES_METHOD** -> gui.impl.dialogs.dialogs.DialogWindow._removeAllButtons (Runtime class dictionary)
- gui.impl.dialogs.dialogs.DialogWindow - **DECLARES_METHOD** -> gui.impl.dialogs.dialogs.DialogWindow._onButtonClick (Runtime class dictionary)
- gui.impl.dialogs.dialogs.DialogWindow - **DECLARES_METHOD** -> gui.impl.dialogs.dialogs.DialogWindow._initialize (Runtime class dictionary)
- gui.impl.dialogs.dialogs.DialogWindow - **DECLARES_METHOD** -> gui.impl.dialogs.dialogs.DialogWindow._setPreset (Runtime class dictionary)
- gui.impl.dialogs.dialogs.DialogWindow - **DECLARES_METHOD** -> gui.impl.dialogs.dialogs.DialogWindow._getButton (Runtime class dictionary)
- gui.impl.dialogs.dialogs - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.impl.dialogs.dialogs.FreeSkillConfirmationDialog - **INHERITS** -> gui.impl.lobby.crew.dialogs.base_crew_dialog_template_view.BaseCrewDialogTemplateView (Runtime class __bases__)
- gui.impl.dialogs.dialogs.FreeSkillConfirmationDialog - **DECLARES_METHOD** -> gui.impl.dialogs.dialogs.FreeSkillConfirmationDialog._onLoading (Runtime class dictionary)
- gui.impl.dialogs.dialogs.FullScreenDialogWindowWrapper - **INHERITS** -> gui.impl.pub.lobby_window.LobbyWindow (Runtime class __bases__)
- gui.impl.dialogs.dialogs.FullScreenDialogWindowWrapper - **DECLARES_METHOD** -> gui.impl.dialogs.dialogs.FullScreenDialogWindowWrapper._finalize (Runtime class dictionary)
- gui.impl.dialogs.dialogs.FullScreenDialogWindowWrapper - **DECLARES_METHOD** -> gui.impl.dialogs.dialogs.FullScreenDialogWindowWrapper._FullScreenDialogWindowWrapper__makeNotificationLockKey (Runtime class dictionary)
- gui.impl.dialogs.dialogs.FullScreenDialogWindowWrapper - **DECLARES_METHOD** -> gui.impl.dialogs.dialogs.FullScreenDialogWindowWrapper._initialize (Runtime class dictionary)
- gui.impl.dialogs.dialogs.FullScreenDialogWindowWrapper - **DECLARES_METHOD** -> gui.impl.dialogs.dialogs.FullScreenDialogWindowWrapper.createIfNotExist (Runtime class dictionary)
- gui.impl.dialogs.dialogs.FullScreenDialogWindowWrapper - **DECLARES_METHOD** -> gui.impl.dialogs.dialogs.FullScreenDialogWindowWrapper.stopWaiting (Runtime class dictionary)
- gui.impl.dialogs.dialogs.FullScreenDialogWindowWrapper - **DECLARES_METHOD** -> gui.impl.dialogs.dialogs.FullScreenDialogWindowWrapper.wait (Runtime class dictionary)
- gui.impl.dialogs.dialogs.IGuiLoader - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.dialogs.dialogs.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.dialogs.dialogs.IGuiLoader.entitiesFactory (Runtime property descriptor)
- gui.impl.dialogs.dialogs.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.dialogs.dialogs.IGuiLoader.scale (Runtime property descriptor)
- gui.impl.dialogs.dialogs.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.dialogs.dialogs.IGuiLoader.resourceManager (Runtime property descriptor)
- gui.impl.dialogs.dialogs.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.dialogs.dialogs.IGuiLoader.uiLogger (Runtime property descriptor)
- gui.impl.dialogs.dialogs.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.dialogs.dialogs.IGuiLoader.formatters (Runtime property descriptor)
- gui.impl.dialogs.dialogs.IGuiLoader - **DECLARES_METHOD** -> gui.impl.dialogs.dialogs.IGuiLoader.fini (Runtime class dictionary)
- gui.impl.dialogs.dialogs.IGuiLoader - **DECLARES_METHOD** -> gui.impl.dialogs.dialogs.IGuiLoader.init (Runtime class dictionary)
- gui.impl.dialogs.dialogs.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.dialogs.dialogs.IGuiLoader.layoutManager (Runtime property descriptor)
- gui.impl.dialogs.dialogs.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.dialogs.dialogs.IGuiLoader.windowsManager (Runtime property descriptor)
- gui.impl.dialogs.dialogs.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.dialogs.dialogs.IGuiLoader.systemLocale (Runtime property descriptor)
- gui.impl.dialogs.dialogs.IGuiLoader - **DECLARES_PROPERTY** -> gui.impl.dialogs.dialogs.IGuiLoader.tutorial (Runtime property descriptor)