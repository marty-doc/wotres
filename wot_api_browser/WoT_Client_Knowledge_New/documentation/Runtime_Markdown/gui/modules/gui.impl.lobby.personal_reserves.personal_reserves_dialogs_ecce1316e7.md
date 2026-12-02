# gui.impl.lobby.personal_reserves.personal_reserves_dialogs

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.lobby.personal_reserves.personal_reserves_dialogs
- **Objects:** 86
- **Updated:** 2026-12-02 11:12:56

## Objects

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/lobby/personal_reserves/personal_reserves_dialogs.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 34, 
  "attribute_names": [
    "BOOSTER_IMAGE_LOOKUP", 
    "Booster", 
    "ButtonType", 
    "BuyAndActivateBoosterDialogBuilder", 
    "BuyGoldDialogBuilder", 
    "CancelButton", 
    "ConfirmButton", 
    "CurrencySize", 
    "DefaultDialogPlaceHolders", 
    "DialogButtons", 
    "FullScreenDialogWindowWrapper", 
    "GOODIE_RESOURCE_TYPE", 
    "IconPositionLogicEnum", 
    "ImageSubstitution", 
    "R", 
    "ResDialogBuilder", 
    "SimpleTextContent", 
    "SinglePriceFooter", 
    "TYPE_CHECKING", 
    "UPGRADE_IMAGE_LOOKUP", 
    "adisp_async", 
    "backport", 
    "getBuyAndActivateBoosterDialog", 
    "getBuyGoldDialog", 
    "getUpgradeBoosterDialog", 
    "showDialogAndLogInteraction", 
    "wg_async"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 37, 
  "attribute_names": [
    "_Booster__buildPrice", 
    "_Booster__epicController", 
    "_Booster__getActiveBoosterTypes", 
    "_Booster__getActiveBoostersByCategory", 
    "_Booster__getActiveResources", 
    "_Booster__readyForEvent", 
    "_isEnoughMoney", 
    "buyPrices", 
    "category", 
    "getBonusDescription", 
    "getBuyPrice", 
    "getDescription", 
    "getExpiryDate", 
    "getExpiryDateStr", 
    "getIsAttainable", 
    "getQualityIcon", 
    "getSellPrice", 
    "getShopIcon", 
    "getShortLeftTimeStr", 
    "getTypeAsString", 
    "inCooldown", 
    "isAvailable", 
    "isEventBooster", 
    "isHidden", 
    "isReadyToActivate", 
    "isReadyToUpdate", 
    "isReadyToUse", 
    "kpi", 
    "longDescriptionSpecial", 
    "mayPurchase", 
    "quality", 
    "sellPrices", 
    "shortDescriptionSpecial"
  ], 
  "bases": [
    "gui.goodies.goodie_items.BoosterUICommon"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster._Booster__buildPrice

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster._Booster__getActiveBoosterTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster._Booster__getActiveBoostersByCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster._Booster__getActiveResources

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster._Booster__readyForEvent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster._isEnoughMoney

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, prices, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster.buyPrices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster.category

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster.getBonusDescription

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster.getBuyPrice

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster.getDescription

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster.getExpiryDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster.getExpiryDateStr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster.getIsAttainable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster.getQualityIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster.getSellPrice

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster.getShopIcon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster.getShortLeftTimeStr

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster.getTypeAsString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster.inCooldown

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster.isAvailable

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster.isEventBooster

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster.isHidden

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster.isReadyToActivate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster.isReadyToUpdate

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster.isReadyToUse

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster.kpi

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster.longDescriptionSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster.mayPurchase

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, money)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster.quality

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster.sellPrices

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster.shortDescriptionSpecial

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.ButtonType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "GHOST", 
    "MAIN", 
    "PRIMARY", 
    "PRIMARY_GREEN", 
    "PRIMARY_RED", 
    "SECONDARY", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.ButtonType._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_dialogs.ButtonType"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.BuyAndActivateBoosterDialogBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_extendTemplate", 
    "_getConfirmLabel", 
    "boosterPrice", 
    "needsToBuy", 
    "setWarning", 
    "warning"
  ], 
  "bases": [
    "gui.impl.dialogs.gf_builders.ResDialogBuilder"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.BuyAndActivateBoosterDialogBuilder._extendTemplate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, template)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_dialogs.BuyAndActivateBoosterDialogBuilder"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.BuyAndActivateBoosterDialogBuilder._getConfirmLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, needsToBuy)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_dialogs.BuyAndActivateBoosterDialogBuilder"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.BuyAndActivateBoosterDialogBuilder.setWarning

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, warning)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_dialogs.BuyAndActivateBoosterDialogBuilder"
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.BuyGoldDialogBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_extendTemplate", 
    "boosterPrice", 
    "setWarning", 
    "warning"
  ], 
  "bases": [
    "gui.impl.dialogs.gf_builders.ResDialogBuilder"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.BuyGoldDialogBuilder._extendTemplate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, template)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_dialogs.BuyGoldDialogBuilder"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.BuyGoldDialogBuilder.setWarning

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, warning)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_dialogs.BuyGoldDialogBuilder"
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.CancelButton

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.dialogs.dialog_template_button.ButtonPresenter"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.ConfirmButton

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [], 
  "bases": [
    "gui.impl.dialogs.dialog_template_button.ButtonPresenter"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.CurrencySize

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "BIG", 
    "LARGE", 
    "SMALL", 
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

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.CurrencySize._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_dialogs.CurrencySize"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.DefaultDialogPlaceHolders

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "CONTENT", 
    "FOOTER", 
    "ICON", 
    "TITLE", 
    "TOP_RIGHT", 
    "_initialize"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.DefaultDialogPlaceHolders._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_dialogs.DefaultDialogPlaceHolders"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.DialogButtons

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

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.FullScreenDialogWindowWrapper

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

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.FullScreenDialogWindowWrapper._FullScreenDialogWindowWrapper__makeNotificationLockKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_dialogs.FullScreenDialogWindowWrapper"
}

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.FullScreenDialogWindowWrapper._finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_dialogs.FullScreenDialogWindowWrapper"
}

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.FullScreenDialogWindowWrapper._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_dialogs.FullScreenDialogWindowWrapper"
}

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.FullScreenDialogWindowWrapper.createIfNotExist

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_dialogs.FullScreenDialogWindowWrapper"
}

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.FullScreenDialogWindowWrapper.stopWaiting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, result)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_dialogs.FullScreenDialogWindowWrapper"
}

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.FullScreenDialogWindowWrapper.wait

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_dialogs.FullScreenDialogWindowWrapper"
}

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.GOODIE_RESOURCE_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "CREDITS", 
    "CREW_XP", 
    "FL_XP", 
    "FREE_XP", 
    "FREE_XP_CREW_XP", 
    "FREE_XP_MAIN_XP", 
    "GOLD", 
    "XP"
  ], 
  "bases": []
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Store and Purchases

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.IconPositionLogicEnum

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "BOTTOMALIGNMENT", 
    "CENTREDANDTHROUGHCONTENT", 
    "MOVECONTENTBELOW", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.IconPositionLogicEnum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_dialogs.IconPositionLogicEnum"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.ImageSubstitution

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

ImageSubstitution(resourceID, placeholder, marginTop, marginRight, marginBottom, marginLeft)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 18, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "marginBottom", 
    "marginLeft", 
    "marginRight", 
    "marginTop", 
    "placeholder", 
    "resourceID"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.ImageSubstitution._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_dialogs.ImageSubstitution"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.ImageSubstitution._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new ImageSubstitution object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_dialogs.ImageSubstitution"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.ImageSubstitution._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new ImageSubstitution object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_dialogs.ImageSubstitution"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.ImageSubstitution.marginBottom

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_dialogs.ImageSubstitution"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.ImageSubstitution.marginLeft

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_dialogs.ImageSubstitution"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.ImageSubstitution.marginRight

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_dialogs.ImageSubstitution"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.ImageSubstitution.marginTop

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_dialogs.ImageSubstitution"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.ImageSubstitution.placeholder

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_dialogs.ImageSubstitution"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.ImageSubstitution.resourceID

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_dialogs.ImageSubstitution"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.R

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

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.ResDialogBuilder

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_ResDialogBuilder__showBalance", 
    "_extendTemplate", 
    "setMessagesAndButtons", 
    "setShowBalance"
  ], 
  "bases": [
    "gui.impl.dialogs.gf_builders.BaseDialogBuilder"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.ResDialogBuilder._extendTemplate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, template)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_dialogs.ResDialogBuilder"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.ResDialogBuilder.setMessagesAndButtons

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_dialogs.ResDialogBuilder"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.ResDialogBuilder.setShowBalance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_dialogs.ResDialogBuilder"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.SimpleTextContent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_LAYOUT_DYN_ACCESSOR", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "gui.impl.dialogs.sub_views.common.simple_text.SimpleText"
  ]
}

**Additional Topics:** Equipment and Consumables, Localization and Text

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.SimpleTextContent._LAYOUT_DYN_ACCESSOR

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_dialogs.SimpleTextContent"
}

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Localization and Text, Resources and Configuration

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.SinglePriceFooter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "LAYOUT_DYN_ACCESSOR", 
    "_abc_cache", 
    "_abc_negative_cache", 
    "_abc_negative_cache_version", 
    "_abc_registry"
  ], 
  "bases": [
    "gui.impl.dialogs.sub_views.common.single_price.SinglePrice"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.SinglePriceFooter.LAYOUT_DYN_ACCESSOR

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Accessor for a node in the WULF resource tree (the 'R' object).
Attribute access (R.images.foo) walks the tree; each attribute returns
another ResAccessor for the child node. Mirrors the Gameface-side DynAccessor.

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.lobby.personal_reserves.personal_reserves_dialogs.SinglePriceFooter"
}

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, Resources and Configuration

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.adisp_async

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.getBuyAndActivateBoosterDialog

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (booster)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.getBuyGoldDialog

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (booster)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.getUpgradeBoosterDialog

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (booster, previousBooster)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.showDialogAndLogInteraction

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables

### gui.impl.lobby.personal_reserves.personal_reserves_dialogs.wg_async

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Client-Server Communication, Equipment and Consumables

## Relationships

- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.ConfirmButton - **INHERITS** -> gui.impl.dialogs.dialog_template_button.ButtonPresenter (Runtime class __bases__)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.CurrencySize - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.CurrencySize - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_dialogs.CurrencySize._member_type_ (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.ImageSubstitution - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.ImageSubstitution - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_dialogs.ImageSubstitution._make (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.ImageSubstitution - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_dialogs.ImageSubstitution._replace (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.ImageSubstitution - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_dialogs.ImageSubstitution._asdict (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.ImageSubstitution - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_reserves.personal_reserves_dialogs.ImageSubstitution.marginRight (Runtime property descriptor)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.ImageSubstitution - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_reserves.personal_reserves_dialogs.ImageSubstitution.placeholder (Runtime property descriptor)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.ImageSubstitution - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_reserves.personal_reserves_dialogs.ImageSubstitution.resourceID (Runtime property descriptor)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.ImageSubstitution - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_reserves.personal_reserves_dialogs.ImageSubstitution.marginBottom (Runtime property descriptor)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.ImageSubstitution - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_reserves.personal_reserves_dialogs.ImageSubstitution.marginLeft (Runtime property descriptor)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.ImageSubstitution - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_reserves.personal_reserves_dialogs.ImageSubstitution.marginTop (Runtime property descriptor)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.CancelButton - **INHERITS** -> gui.impl.dialogs.dialog_template_button.ButtonPresenter (Runtime class __bases__)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.ButtonType - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.ButtonType - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_dialogs.ButtonType._member_type_ (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.SimpleTextContent - **INHERITS** -> gui.impl.dialogs.sub_views.common.simple_text.SimpleText (Runtime class __bases__)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.SimpleTextContent - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_dialogs.SimpleTextContent._LAYOUT_DYN_ACCESSOR (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.IconPositionLogicEnum - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.IconPositionLogicEnum - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_dialogs.IconPositionLogicEnum._member_type_ (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.BuyAndActivateBoosterDialogBuilder - **INHERITS** -> gui.impl.dialogs.gf_builders.ResDialogBuilder (Runtime class __bases__)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.BuyAndActivateBoosterDialogBuilder - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_dialogs.BuyAndActivateBoosterDialogBuilder._getConfirmLabel (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.BuyAndActivateBoosterDialogBuilder - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_dialogs.BuyAndActivateBoosterDialogBuilder._extendTemplate (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.BuyAndActivateBoosterDialogBuilder - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_dialogs.BuyAndActivateBoosterDialogBuilder.setWarning (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.BuyGoldDialogBuilder - **INHERITS** -> gui.impl.dialogs.gf_builders.ResDialogBuilder (Runtime class __bases__)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.BuyGoldDialogBuilder - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_dialogs.BuyGoldDialogBuilder._extendTemplate (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.BuyGoldDialogBuilder - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_dialogs.BuyGoldDialogBuilder.setWarning (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.FullScreenDialogWindowWrapper - **INHERITS** -> gui.impl.pub.lobby_window.LobbyWindow (Runtime class __bases__)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.FullScreenDialogWindowWrapper - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_dialogs.FullScreenDialogWindowWrapper._finalize (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.FullScreenDialogWindowWrapper - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_dialogs.FullScreenDialogWindowWrapper._FullScreenDialogWindowWrapper__makeNotificationLockKey (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.FullScreenDialogWindowWrapper - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_dialogs.FullScreenDialogWindowWrapper._initialize (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.FullScreenDialogWindowWrapper - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_dialogs.FullScreenDialogWindowWrapper.createIfNotExist (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.FullScreenDialogWindowWrapper - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_dialogs.FullScreenDialogWindowWrapper.stopWaiting (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.FullScreenDialogWindowWrapper - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_dialogs.FullScreenDialogWindowWrapper.wait (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.ResDialogBuilder - **INHERITS** -> gui.impl.dialogs.gf_builders.BaseDialogBuilder (Runtime class __bases__)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.ResDialogBuilder - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_dialogs.ResDialogBuilder.setShowBalance (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.ResDialogBuilder - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_dialogs.ResDialogBuilder._extendTemplate (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.ResDialogBuilder - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_dialogs.ResDialogBuilder.setMessagesAndButtons (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.DialogButtons - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.DefaultDialogPlaceHolders - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.DefaultDialogPlaceHolders - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_dialogs.DefaultDialogPlaceHolders._initialize (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.SinglePriceFooter - **INHERITS** -> gui.impl.dialogs.sub_views.common.single_price.SinglePrice (Runtime class __bases__)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.SinglePriceFooter - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_dialogs.SinglePriceFooter.LAYOUT_DYN_ACCESSOR (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster - **INHERITS** -> gui.goodies.goodie_items.BoosterUICommon (Runtime class __bases__)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster.inCooldown (Runtime property descriptor)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster.getQualityIcon (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster.getTypeAsString (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster.getShortLeftTimeStr (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster.getBonusDescription (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster.getShopIcon (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster._Booster__getActiveResources (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster.quality (Runtime property descriptor)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster.category (Runtime property descriptor)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster.longDescriptionSpecial (Runtime property descriptor)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster._Booster__readyForEvent (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster.getExpiryDateStr (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster.isReadyToActivate (Runtime property descriptor)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster.shortDescriptionSpecial (Runtime property descriptor)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster.isHidden (Runtime property descriptor)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster.sellPrices (Runtime property descriptor)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster.getSellPrice (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster._Booster__getActiveBoostersByCategory (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster._Booster__getActiveBoosterTypes (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster.getDescription (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster.mayPurchase (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster.isReadyToUse (Runtime property descriptor)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster.getBuyPrice (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster.isReadyToUpdate (Runtime property descriptor)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster._isEnoughMoney (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster._Booster__buildPrice (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster.getExpiryDate (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster.isEventBooster (Runtime property descriptor)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster.buyPrices (Runtime property descriptor)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster - **DECLARES_METHOD** -> gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster.getIsAttainable (Runtime class dictionary)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster.kpi (Runtime property descriptor)
- gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster - **DECLARES_PROPERTY** -> gui.impl.lobby.personal_reserves.personal_reserves_dialogs.Booster.isAvailable (Runtime property descriptor)