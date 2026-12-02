# gui.Scaleform.daapi.view.lobby.customization.customization_item_vo

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.customization.customization_item_vo
- **Objects:** 81
- **Updated:** 2026-12-02 11:01:12

## Objects

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/customization/customization_item_vo.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "AccountSettings", 
    "CUSTOMIZATION_STYLE_ITEMS_VISITED", 
    "CustomizationCarouselRendererVO", 
    "EDITING_STYLE_REASONS", 
    "EditingStyleReason", 
    "GUI_ITEM_TYPE", 
    "ITEM_PRICE_EMPTY", 
    "PROJECTION_DECAL_FORM_TO_UI_ID", 
    "PROJECTION_DECAL_IMAGE_FORM_TAG", 
    "ProjectionDecalFormTags", 
    "R", 
    "VEHICLE_CUSTOMIZATION", 
    "_DEFAULT_IMAGE_SCALE", 
    "_ICON_ALPHA_BY_GUI_ITEM_TYPE", 
    "_PROJECTION_DECAL_FORM_TO_IMAGE_SCALE", 
    "absolute_import", 
    "backport", 
    "buildCustomizationItemDataVO", 
    "getItemPricesVO", 
    "isRendererPipelineDeferred", 
    "text_styles"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 66, 
  "attribute_names": [
    "_AccountSettings__cache", 
    "_AccountSettings__checkUserKeyBinding", 
    "_AccountSettings__getPlayerName", 
    "_AccountSettings__getSessionSettings", 
    "_AccountSettings__getUserSessionSettings", 
    "_AccountSettings__isCleanPC", 
    "_AccountSettings__isFirstRun", 
    "_AccountSettings__sessionSettings", 
    "_AccountSettings__setSessionSettings", 
    "_getValue", 
    "_readSection", 
    "_readUserSection", 
    "_setValue", 
    "checkAndResetFireKeyIfInUse", 
    "clearCache", 
    "clearKeyAndSetNewCommand", 
    "clearVehicleViewedModules", 
    "clearVersionedRules", 
    "completeVersionedRules", 
    "convert", 
    "getBattleHints", 
    "getBattleMattersSetting", 
    "getCompletedVersionedRules", 
    "getCounters", 
    "getFavorites", 
    "getFilter", 
    "getFilterDefault", 
    "getFilterDefaults", 
    "getManualData", 
    "getManualUnreadPages", 
    "getNewbieHints", 
    "getNotificationDefault", 
    "getNotifications", 
    "getSessionSettings", 
    "getSessionSettingsDefault", 
    "getSettings", 
    "getSettingsDefault", 
    "getUIFlag", 
    "getVehicleViewedModules", 
    "invalidateNewSettingsCounter", 
    "isCleanPC", 
    "isVersionedRuleCompleted", 
    "onSettingsChanging", 
    "overrideDefaultSettings", 
    "rebindKey", 
    "removeOldCommandAndReuseFireKey", 
    "setBattleHints", 
    "setBattleMattersSetting", 
    "setCounters", 
    "setFavorites", 
    "setFilter", 
    "setManualData", 
    "setManualUnreadPages", 
    "setNewbieHints", 
    "setNotifications", 
    "setSessionSettings", 
    "setSettings", 
    "setUIFlag", 
    "setVehicleViewedModules", 
    "settingsCore", 
    "updateNewSettingsCounter", 
    "version"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.CUSTOMIZATION_STYLE_ITEMS_VISITED

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

CustomizationStyleItemsVisited

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.CustomizationCarouselRendererVO

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 53, 
  "attribute_names": [
    "asDict", 
    "autoRentEnabled", 
    "buyOperationAllowed", 
    "buyPrice", 
    "customizationDisplayType", 
    "defaultIconAlpha", 
    "editBtnEnabled", 
    "editNoveltyCounter", 
    "editableIcon", 
    "extraNames", 
    "formFactor", 
    "formIconSource", 
    "hasBonus", 
    "icon", 
    "imageCached", 
    "imageScale", 
    "intCD", 
    "isAllSeasons", 
    "isAlreadyUsed", 
    "isChained", 
    "isDarked", 
    "isDim", 
    "isEquipped", 
    "isInProgress", 
    "isLinked", 
    "isNew", 
    "isProgressionRewindEnabled", 
    "isRare", 
    "isRental", 
    "isSpecial", 
    "isUnsuitable", 
    "isWide", 
    "isWithSerialNumber", 
    "lockText", 
    "locked", 
    "noveltyCounter", 
    "progressionLevel", 
    "quantity", 
    "rarityBackgroundIconSource", 
    "rarityIconSource", 
    "rentalInfoText", 
    "showAlert", 
    "showDetailItems", 
    "showDisabled", 
    "showEditBtnHint", 
    "showEditableHint", 
    "showRareIcon", 
    "tooltip", 
    "typeId"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Hangar and Garage, Graphics and Rendering

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.CustomizationCarouselRendererVO.asDict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.CustomizationCarouselRendererVO"
}

**Additional Topics:** Hangar and Garage, Graphics and Rendering

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.EDITING_STYLE_REASONS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "DISABLED", 
    "ENABLED", 
    "IS_EDITABLE", 
    "NOT_EDITABLE", 
    "NOT_HAVE_ANY_PROGRESSIVE_DECALS", 
    "NOT_REACHED_LEVEL"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.EditingStyleReason

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.GUI_ITEM_TYPE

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

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.ProjectionDecalFormTags

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "ALL", 
    "PREFIX", 
    "RECT1X2", 
    "RECT1X3", 
    "RECT1X4", 
    "RECT1X6", 
    "SQUARE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicle Customization

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.R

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

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.VEHICLE_CUSTOMIZATION

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11427, 
  "attribute_names": [
    "ATTACHMENT_AERIAL_ADVANCE", 
    "ATTACHMENT_AERIAL_ADVANCE_CUS_244_BP21_GB_BROWNING", 
    "ATTACHMENT_AERIAL_ADVANCE_CUS_244_BP21_GB_BROWNING_DESCRIPTION", 
    "ATTACHMENT_AERIAL_ADVANCE_CUS_245_BP21_GB_RADAR", 
    "ATTACHMENT_AERIAL_ADVANCE_CUS_246_BP21_GB_TYPEF", 
    "ATTACHMENT_AERIAL_ADVANCE_CUS_247_BP21_GB_MARKI", 
    "ATTACHMENT_AERIAL_ADVANCE_CUS_248_BP21_GB_MARKV", 
    "ATTACHMENT_AIR_DEFENSE_SUITE", 
    "ATTACHMENT_AIR_DEFENSE_SUITE_CUS_249_BP21_J_MACHINEGUN", 
    "ATTACHMENT_AIR_DEFENSE_SUITE_CUS_249_BP21_J_MACHINEGUN_DESCRIPTION", 
    "ATTACHMENT_AIR_DEFENSE_SUITE_CUS_250_BP21_J_SEARCHLIGHT", 
    "ATTACHMENT_AIR_DEFENSE_SUITE_CUS_251_BP21_J_CANNON", 
    "ATTACHMENT_AIR_DEFENSE_SUITE_CUS_252_BP21_J_WIRE", 
    "ATTACHMENT_AIR_DEFENSE_SUITE_CUS_253_BP21_J_MACHINEGUN", 
    "ATTACHMENT_ALLIANCE_ARSENAL", 
    "ATTACHMENT_ALLIANCE_ARSENAL_CUS_100_WT_ELECTRICPARTS", 
    "ATTACHMENT_ALLIANCE_ARSENAL_CUS_101_WT_CONTAINER", 
    "ATTACHMENT_ALLIANCE_ARSENAL_CUS_102_WT_MILITARYBATTERIES", 
    "ATTACHMENT_ALLIANCE_ARSENAL_CUS_98_WT_CAMERA", 
    "ATTACHMENT_ALLIANCE_ARSENAL_CUS_99_WT_MACHINEGUN", 
    "ATTACHMENT_ALLIANCE_ARSENAL_CUS_99_WT_MACHINEGUN_DESCRIPTION", 
    "ATTACHMENT_ALTERED_ATTACHMENTS", 
    "ATTACHMENT_ALTERED_ATTACHMENTS_CUS_214_LS_OPTICALDEVICE", 
    "ATTACHMENT_ALTERED_ATTACHMENTS_CUS_215_LS_MACHINEGUNN", 
    "ATTACHMENT_ALTERED_ATTACHMENTS_CUS_216_LS_GASBALOONS", 
    "ATTACHMENT_ALTERED_ATTACHMENTS_CUS_216_LS_GASBALOONS_DESCRIPTION", 
    "ATTACHMENT_ALTERED_ATTACHMENTS_CUS_217_LS_BARRELS", 
    "ATTACHMENT_ALTERED_ATTACHMENTS_CUS_218_LS_WINCH", 
    "ATTACHMENT_ANOMALY_ARMORY", 
    "ATTACHMENT_ANOMALY_ARMORY_CUS_46_LS_TV_01", 
    "ATTACHMENT_ANOMALY_ARMORY_CUS_47_LS_TV_02", 
    "ATTACHMENT_ANOMALY_ARMORY_CUS_48_LS_BARBED_WIRE", 
    "ATTACHMENT_ANOMALY_ARMORY_CUS_49_LS_ROAD_SIGNS", 
    "ATTACHMENT_ANOMALY_ARMORY_CUS_50_LS_MIRIUM_COLLECTOR", 
    "ATTACHMENT_ANTIQUE_ODDITIES", 
    "ATTACHMENT_ANTIQUE_ODDITIES_CUS_26_MYSTIC_MIRROR", 
    "ATTACHMENT_ANTIQUE_ODDITIES_CUS_27_MYSTIC_MYSTICAL_THINGS", 
    "ATTACHMENT_ANTIQUE_ODDITIES_CUS_28_MYSTIC_MONKEY", 
    "ATTACHMENT_ANTIQUE_ODDITIES_CUS_29_MYSTIC_SUITCASES", 
    "ATTACHMENT_ANTIQUE_ODDITIES_CUS_30_MYSTIC_TELESCOPE", 
    "ATTACHMENT_ARMIESA", 
    "ATTACHMENT_ARMIESA_CUS_133_ARMIESA_MILITARYSTUFF", 
    "ATTACHMENT_ARMIESA_CUS_135_ARMIESA_PROJECTOR", 
    "ATTACHMENT_ARMIESA_CUS_57_ARMIESA_MACHINEGUN", 
    "ATTACHMENT_ARMIESA_CUS_58_ARMIESA_AMMOCRATES", 
    "ATTACHMENT_ARMIESA_CUS_60_ARMIESA_BAZOOKA", 
    "ATTACHMENT_AVIATION", 
    "ATTACHMENT_AVIATION_CUS_123_AVIATION_RADAR", 
    "ATTACHMENT_AVIATION_CUS_123_AVIATION_RADAR_DESCRIPTION", 
    "ATTACHMENT_AVIATION_CUS_124_AVIATION_CAMERA", 
    "ATTACHMENT_AVIATION_CUS_125_AVIATION_BOMB", 
    "ATTACHMENT_AVIATION_CUS_126_AVIATION_TURRET", 
    "ATTACHMENT_AVIATION_CUS_127_AVIATION_PROPELLERS", 
    "ATTACHMENT_BENEDICTS_GADGETS", 
    "ATTACHMENT_BENEDICTS_GADGETS_CUS_146_CS_RADAR", 
    "ATTACHMENT_BENEDICTS_GADGETS_CUS_147_CS_ENIGMAMACHINE", 
    "ATTACHMENT_BENEDICTS_GADGETS_CUS_148_CS_RECORDINGEQUIPMENT", 
    "ATTACHMENT_BENEDICTS_GADGETS_CUS_149_CS_TURINGMACHINE", 
    "ATTACHMENT_BENEDICTS_GADGETS_CUS_56_ARMIESA_SEARCHLIGHT", 
    "ATTACHMENT_BENEDICTS_GADGETS_CUS_56_ARMIESA_SEARCHLIGHT_DESCRIPTION", 
    "ATTACHMENT_BEYOND_PANDORA", 
    "ATTACHMENT_BEYOND_PANDORA_CUS_36_FGM_MACHINEGUN", 
    "ATTACHMENT_BEYOND_PANDORA_CUS_36_FGM_MACHINEGUN_DESCRIPTION", 
    "ATTACHMENT_BEYOND_PANDORA_CUS_37_FGM_PROJECTOR", 
    "ATTACHMENT_BEYOND_PANDORA_CUS_38_FGM_LUGGAGE", 
    "ATTACHMENT_BEYOND_PANDORA_CUS_39_FGM_FILTERUNIT", 
    "ATTACHMENT_BEYOND_PANDORA_CUS_40_FGM_WINCH", 
    "ATTACHMENT_BIRTHDAY_BASH", 
    "ATTACHMENT_BIRTHDAY_BASH_CUS_103_A15_MOUSE_MASCOT", 
    "ATTACHMENT_BIRTHDAY_BASH_CUS_103_A15_MOUSE_MASCOT_DESCRIPTION", 
    "ATTACHMENT_BIRTHDAY_BASH_CUS_104_A15_DEER_MASCOT", 
    "ATTACHMENT_BIRTHDAY_BASH_CUS_105_A15_SAFE", 
    "ATTACHMENT_BIRTHDAY_BASH_CUS_106_A15_CINEMA_SET", 
    "ATTACHMENT_BIRTHDAY_BASH_CUS_107_A15_TANK_BUILDER_SET", 
    "ATTACHMENT_CARNIVAL_CURIOUS", 
    "ATTACHMENT_CARNIVAL_CURIOUS_CUS_204_JACK_IN_THE_BOX", 
    "ATTACHMENT_CARNIVAL_CURIOUS_CUS_205_CIRCUS_CANNON", 
    "ATTACHMENT_CARNIVAL_CURIOUS_CUS_206_BUMPER_CAR", 
    "ATTACHMENT_CARNIVAL_CURIOUS_CUS_207_CAROUSEL_HORSE", 
    "ATTACHMENT_CARNIVAL_CURIOUS_CUS_208_SHOOTING_GALLERY", 
    "ATTACHMENT_CELESTIAL", 
    "ATTACHMENT_CELESTIAL_CUS_108_CELESTIAL_BANNER", 
    "ATTACHMENT_CELESTIAL_CUS_109_CELESTIAL_BELL", 
    "ATTACHMENT_CELESTIAL_CUS_109_CELESTIAL_BELL_DESCRIPTION", 
    "ATTACHMENT_CELESTIAL_CUS_110_CELESTIAL_CANNON", 
    "ATTACHMENT_CELESTIAL_CUS_111_CELESTIAL_CHEST", 
    "ATTACHMENT_CELESTIAL_CUS_112_CELESTIAL_XUNLEICHONG", 
    "ATTACHMENT_CELESTIAL_FLAME", 
    "ATTACHMENT_CELESTIAL_FLAME_CUS_170_LUNAR_HORSE", 
    "ATTACHMENT_CELESTIAL_FLAME_CUS_171_LUNAR_FIREWORKS", 
    "ATTACHMENT_CELESTIAL_FLAME_CUS_171_LUNAR_FIREWORKS_DESCRIPTION", 
    "ATTACHMENT_CELESTIAL_FLAME_CUS_172_LUNAR_DRUMS", 
    "ATTACHMENT_CELESTIAL_FLAME_CUS_173_LUNAR_DRAGON", 
    "ATTACHMENT_CELESTIAL_FLAME_CUS_174_LUNAR_TREE", 
    "ATTACHMENT_CHALLENGER_S_BOUNTY", 
    "ATTACHMENT_CHALLENGER_S_BOUNTY_CUS_229_CHALLENGES_INSIGNIA", 
    "ATTACHMENT_CHALLENGER_S_BOUNTY_CUS_229_CHALLENGES_INSIGNIA_DESCRIPTION", 
    "ATTACHMENT_CHALLENGER_S_BOUNTY_CUS_230_CHALLENGES_TROPHY", 
    "ATTACHMENT_CHALLENGER_S_BOUNTY_CUS_231_CHALLENGES_BREACH", 
    "ATTACHMENT_CHALLENGER_S_BOUNTY_CUS_232_CHALLENGES_ORDER", 
    "ATTACHMENT_CHALLENGER_S_BOUNTY_CUS_233_CHALLENGES_ARMOR", 
    "ATTACHMENT_COVERT_OPERATIONS", 
    "ATTACHMENT_COVERT_OPERATIONS_CUS_279_PM3_LOCATOR", 
    "ATTACHMENT_COVERT_OPERATIONS_CUS_279_PM3_LOCATOR_DESCRIPTION", 
    "ATTACHMENT_COVERT_OPERATIONS_CUS_280_PM3_LASER", 
    "ATTACHMENT_COVERT_OPERATIONS_CUS_281_PM3_RIFLE", 
    "ATTACHMENT_COVERT_OPERATIONS_CUS_282_PM3_ATGW", 
    "ATTACHMENT_COVERT_OPERATIONS_CUS_283_PM3_M47", 
    "ATTACHMENT_DARK_TOWER_TROPHIES", 
    "ATTACHMENT_DARK_TOWER_TROPHIES_CUS_290_HW_MAGNETICHARPOON", 
    "ATTACHMENT_DOOMGYUS_KEEPSAKES", 
    "ATTACHMENT_DOOMGYUS_KEEPSAKES_CUS_309_CLASSIC_HUD", 
    "ATTACHMENT_DOOMGYUS_KEEPSAKES_CUS_309_CLASSIC_HUD_DESCRIPTION", 
    "ATTACHMENT_DOOMGYUS_KEEPSAKES_CUS_310_DOOM_ORNAMENT", 
    "ATTACHMENT_DOOMGYUS_KEEPSAKES_CUS_311_CHAINGUN", 
    "ATTACHMENT_DOOMGYUS_KEEPSAKES_CUS_312_DEMON_DISPOSAL_KIT", 
    "ATTACHMENT_DOOMGYUS_KEEPSAKES_CUS_313_MARINES_STASH", 
    "ATTACHMENT_DRAGON_VANGUARD", 
    "ATTACHMENT_DRAGON_VANGUARD_CUS_12_ASIA_DRAGON_HEAD", 
    "ATTACHMENT_DRAGON_VANGUARD_CUS_12_ASIA_DRAGON_HEAD_DESCRIPTION", 
    "ATTACHMENT_DRAGON_VANGUARD_CUS_13_ASIA_SHIELD_WITH_WEAPON", 
    "ATTACHMENT_DRAGON_VANGUARD_CUS_14_ASIA_DRAGON_WEAPON", 
    "ATTACHMENT_DRAGON_VANGUARD_CUS_15_ASIA_ARROW_THROWER", 
    "ATTACHMENT_DRAGON_VANGUARD_CUS_16_ASIA_BATTERING_RAM", 
    "ATTACHMENT_ECHOES_FROM_BEYOND", 
    "ATTACHMENT_ECHOES_FROM_BEYOND_CUS_41_FGM_PHOTOGUN", 
    "ATTACHMENT_ECHOES_FROM_BEYOND_CUS_42_FGM_MACHINEGUN", 
    "ATTACHMENT_ECHOES_FROM_BEYOND_CUS_43_FGM_CANISTERS", 
    "ATTACHMENT_ECHOES_FROM_BEYOND_CUS_44_FGM_MIRIUMCONTAINER", 
    "ATTACHMENT_ECHOES_FROM_BEYOND_CUS_45_FGM_BROKENCONTAINER", 
    "ATTACHMENT_ECHOES_FROM_BEYOND_CUS_45_FGM_BROKENCONTAINER_DESCRIPTION", 
    "ATTACHMENT_ENGINEERS_INVENTIONS", 
    "ATTACHMENT_ENGINEERS_INVENTIONS_CUS_93_WT_PROJECTOR", 
    "ATTACHMENT_ENGINEERS_INVENTIONS_CUS_94_WT_ELECTRICGUN", 
    "ATTACHMENT_ENGINEERS_INVENTIONS_CUS_95_WT_BATTERIES", 
    "ATTACHMENT_ENGINEERS_INVENTIONS_CUS_96_WT_COPPERDEVICE", 
    "ATTACHMENT_ENGINEERS_INVENTIONS_CUS_97_WT_ELECTRICCONTAINER", 
    "ATTACHMENT_ENGINEERS_INVENTIONS_CUS_97_WT_ELECTRICCONTAINER_DESCRIPTION", 
    "ATTACHMENT_EXPEDITION_ESSENTIALS", 
    "ATTACHMENT_EXPEDITION_ESSENTIALS_CUS_239_JM_CAMERA", 
    "ATTACHMENT_EXPEDITION_ESSENTIALS_CUS_240_JM_GRAMOPHONE", 
    "ATTACHMENT_EXPEDITION_ESSENTIALS_CUS_241_JM_SPORTINVENTORY", 
    "ATTACHMENT_EXPEDITION_ESSENTIALS_CUS_242_JM_LIGHTING", 
    "ATTACHMENT_EXPEDITION_ESSENTIALS_CUS_243_JM_BBQ", 
    "ATTACHMENT_EXPEDITION_ESSENTIALS_CUS_243_JM_BBQ_DESCRIPTION", 
    "ATTACHMENT_FESTIVE_FIREPOWER", 
    "ATTACHMENT_FESTIVE_FIREPOWER_CUS_128_REVELRY_WREATH", 
    "ATTACHMENT_FESTIVE_FIREPOWER_CUS_129_REVELRY_GNOME", 
    "ATTACHMENT_FESTIVE_FIREPOWER_CUS_130_REVELRY_SLEIGH", 
    "ATTACHMENT_FESTIVE_FIREPOWER_CUS_131_REVELRY_STOCKINGS", 
    "ATTACHMENT_FESTIVE_FIREPOWER_CUS_132_REVELRY_GINGERBREADMEN", 
    "ATTACHMENT_FIELD_OPERATIONS", 
    "ATTACHMENT_FIELD_OPERATIONS_CUS_72_OTG_PROJECTOR", 
    "ATTACHMENT_FIELD_OPERATIONS_CUS_73_OTG_MACHINEGUN", 
    "ATTACHMENT_FIELD_OPERATIONS_CUS_74_OTG_AMMUNITIONBOXES", 
    "ATTACHMENT_FIELD_OPERATIONS_CUS_75_OTG_BARRELS", 
    "ATTACHMENT_FIELD_OPERATIONS_CUS_76_OTG_CANISTERS", 
    "ATTACHMENT_FIELD_SALVAGE", 
    "ATTACHMENT_FIELD_SALVAGE_CUS_234_LS_ANTENNA", 
    "ATTACHMENT_FIELD_SALVAGE_CUS_235_LS_ARMORPLATE", 
    "ATTACHMENT_FIELD_SALVAGE_CUS_236_LS_REINFORCEDFLASHLIGHT", 
    "ATTACHMENT_FIELD_SALVAGE_CUS_237_LS_SMALLTURRET", 
    "ATTACHMENT_FIELD_SALVAGE_CUS_238_LS_TROPHYWHEELS", 
    "ATTACHMENT_FIELD_SALVAGE_CUS_289_HW_SPIDERSPOTLIGHT", 
    "ATTACHMENT_FIELD_SALVAGE_CUS_291_HW_SPAREBATTERIES", 
    "ATTACHMENT_FIELD_SALVAGE_CUS_292_HW_POWERCOLLECTOR", 
    "ATTACHMENT_FIELD_SALVAGE_CUS_293_HW_SPIDERMINES", 
    "ATTACHMENT_FIGHT_LIKE_HELL", 
    "ATTACHMENT_FIGHT_LIKE_HELL_CUS_304_BP21_DEMON", 
    "ATTACHMENT_FIGHT_LIKE_HELL_CUS_304_BP21_DEMON_DESCRIPTION", 
    "ATTACHMENT_FIGHT_LIKE_HELL_CUS_305_BP21_GUN", 
    "ATTACHMENT_FIGHT_LIKE_HELL_CUS_306_BP21_ROCKETLAUNCHER", 
    "ATTACHMENT_FIGHT_LIKE_HELL_CUS_307_BP21_STUFF", 
    "ATTACHMENT_FIGHT_LIKE_HELL_CUS_308_BP21_ARMOR", 
    "ATTACHMENT_FIRE_HORSE_GEAR", 
    "ATTACHMENT_FIRE_HORSE_GEAR_CUS_118_BIKER_HEADLIGHT", 
    "ATTACHMENT_FIRE_HORSE_GEAR_CUS_119_BIKER_MACHINEGUN", 
    "ATTACHMENT_FIRE_HORSE_GEAR_CUS_120_BIKER_ENGINE", 
    "ATTACHMENT_FIRE_HORSE_GEAR_CUS_121_BIKER_BIKE", 
    "ATTACHMENT_FIRE_HORSE_GEAR_CUS_121_BIKER_BIKE_DESCRIPTION", 
    "ATTACHMENT_FIRE_HORSE_GEAR_CUS_122_BIKER_BAGS", 
    "ATTACHMENT_FOOTBALL_FEVER", 
    "ATTACHMENT_FOOTBALL_FEVER_CUS_219_FB26_BALL", 
    "ATTACHMENT_FOOTBALL_FEVER_CUS_219_FB26_BALL_DESCRIPTION", 
    "ATTACHMENT_FOOTBALL_FEVER_CUS_220_FB26_REFEREE", 
    "ATTACHMENT_FOOTBALL_FEVER_CUS_221_FB26_FOOTBALLER", 
    "ATTACHMENT_FOOTBALL_FEVER_CUS_222_FB26_FAN", 
    "ATTACHMENT_FOOTBALL_FEVER_CUS_223_FB26_TEAM", 
    "ATTACHMENT_FROZEN_FRONTIER", 
    "ATTACHMENT_FROZEN_FRONTIER_CUS_274_POLAR_LIGHTS", 
    "ATTACHMENT_FROZEN_FRONTIER_CUS_275_POLAR_ANEMOMETER", 
    "ATTACHMENT_FROZEN_FRONTIER_CUS_275_POLAR_ANEMOMETER_DESCRIPTION", 
    "ATTACHMENT_FROZEN_FRONTIER_CUS_276_POLAR_SLEDGE", 
    "ATTACHMENT_FROZEN_FRONTIER_CUS_277_POLAR_DRILL", 
    "ATTACHMENT_FROZEN_FRONTIER_CUS_278_POLAR_EQUIPMENT", 
    "ATTACHMENT_GENERAL", 
    "ATTACHMENT_GUNSLOT", 
    "ATTACHMENT_GUNSLOT_A179_GUNSLEEVE_ROCK", 
    "ATTACHMENT_GUNSLOT_A182_GUNSLEEVE_BULLY", 
    "ATTACHMENT_GUNSLOT_A183_GUNSLEEVE_ARROWHEAD", 
    "ATTACHMENT_GUNSLOT_A191_GUNSLEEVE_REDHOT", 
    "ATTACHMENT_GUNSLOT_A195_GUNSLEEVE_QUICKDRAW", 
    "ATTACHMENT_GUNSLOT_CH67_GUNSLEEVE_THUNDER", 
    "ATTACHMENT_GUNSLOT_CH70_GUNSLEEVE_FIREGOD", 
    "ATTACHMENT_GUNSLOT_CH71_GUNSLEEVE_INESCAPABLE", 
    "ATTACHMENT_GUNSLOT_CZ46_GUNSLEEVE_DARING", 
    "ATTACHMENT_GUNSLOT_F135_GUNSLEEVE_WOODPECKER", 
    "ATTACHMENT_GUNSLOT_F136_GUNSLEEVE_BEAST", 
    "ATTACHMENT_GUNSLOT_F143_GUNSLEEVE_ARDENTSOUL", 
    "ATTACHMENT_GUNSLOT_G185_GUNSLEEVE_HAUNTING", 
    "ATTACHMENT_GUNSLOT_G187_GUNSLEEVE_FORTRESS", 
    "ATTACHMENT_GUNSLOT_G188_GUNSLEEVE_GHOST", 
    "ATTACHMENT_GUNSLOT_G189_GUNSLEEVE_KILLSHOT", 
    "ATTACHMENT_GUNSLOT_G197_GUNSLEEVE_DOPPELGANGER", 
    "ATTACHMENT_GUNSLOT_GB147_GUNSLEEVE_CONCUSSION", 
    "ATTACHMENT_GUNSLOT_GB152_GUNSLEEVE_CENTIPEDE", 
    "ATTACHMENT_GUNSLOT_GB158_GUNSLEEVE_SLIPSTREAM", 
    "ATTACHMENT_GUNSLOT_IT43_GUNSLEEVE_AMBUSH", 
    "ATTACHMENT_GUNSLOT_J52_GUNSLEEVE_TEMPERED", 
    "ATTACHMENT_GUNSLOT_J53_GUNSLEEVE_SKYFIRE", 
    "ATTACHMENT_GUNSLOT_PL37_GUNSLEEVE_KNIGHT", 
    "ATTACHMENT_GUNSLOT_R228_GUNSLEEVE_MAUL", 
    "ATTACHMENT_GUNSLOT_R230_GUNSLEEVE_UNSTOPPABLE", 
    "ATTACHMENT_GUNSLOT_S36_GUNSLEEVE_NIGHTMARE", 
    "ATTACHMENT_GUNSLOT_S41_GUNSLEEVE_FORESTNYMPH", 
    "ATTACHMENT_GUNSLOT_SHORTDESCRIPTIONSPECIAL", 
    "ATTACHMENT_HEAVY_ORDNANCE", 
    "ATTACHMENT_HEAVY_ORDNANCE_CUS_113_HISTORICAL_M129", 
    "ATTACHMENT_HEAVY_ORDNANCE_CUS_113_HISTORICAL_M129_DESCRIPTION", 
    "ATTACHMENT_HEAVY_ORDNANCE_CUS_114_HISTORICAL_MK18", 
    "ATTACHMENT_HEAVY_ORDNANCE_CUS_115_HISTORICAL_AIRCRAFTCANNON", 
    "ATTACHMENT_HEAVY_ORDNANCE_CUS_116_HISTORICAL_ROCKETLAUNCHER", 
    "ATTACHMENT_HEAVY_ORDNANCE_CUS_117_HISTORICAL_CREWSTUFF", 
    "ATTACHMENT_IRON_FURY", 
    "ATTACHMENT_IRON_FURY_CUS_01_BRUTAL_FLAMETHROWER", 
    "ATTACHMENT_IRON_FURY_CUS_02_BRUTAL_AMMUNITION_BOXES", 
    "ATTACHMENT_IRON_FURY_CUS_03_BRUTAL_NIGHT_VISION_DEVICE", 
    "ATTACHMENT_IRON_FURY_CUS_04_BRUTAL_MACHINE_GUN", 
    "ATTACHMENT_IRON_FURY_CUS_04_BRUTAL_MACHINE_GUN_DESCRIPTION", 
    "ATTACHMENT_IRON_FURY_CUS_25_BRUTAL_RECOILLESS_RIFLE", 
    "ATTACHMENT_JUSTICE_AND_VIRTUE", 
    "ATTACHMENT_JUSTICE_AND_VIRTUE_CUS_209_OB_LANTERN", 
    "ATTACHMENT_JUSTICE_AND_VIRTUE_CUS_210_OB_GONG", 
    "ATTACHMENT_JUSTICE_AND_VIRTUE_CUS_211_OB_PONYAGA", 
    "ATTACHMENT_JUSTICE_AND_VIRTUE_CUS_212_OB_REDHAREARMOR", 
    "ATTACHMENT_JUSTICE_AND_VIRTUE_CUS_213_OB_LAMELLARARMOR", 
    "ATTACHMENT_JUSTICE_AND_VIRTUE_CUS_213_OB_LAMELLARARMOR_DESCRIPTION", 
    "ATTACHMENT_LIONHEART_RECON", 
    "ATTACHMENT_LIONHEART_RECON_CUS_05_SCOUT_RADAR_DISPLAY", 
    "ATTACHMENT_LIONHEART_RECON_CUS_06_SCOUT_RADAR", 
    "ATTACHMENT_LIONHEART_RECON_CUS_07_SCOUT_MOTOBIKE", 
    "ATTACHMENT_LIONHEART_RECON_CUS_08_SCOUT_MANUAL_ROCKET", 
    "ATTACHMENT_LIONHEART_RECON_CUS_09_SCOUT_ROCKET_SYSTEM", 
    "ATTACHMENT_MAFIA_TOMMYS_STORY", 
    "ATTACHMENT_MAFIA_TOMMYS_STORY_CUS_180_BP19_TAXISIGN", 
    "ATTACHMENT_MAFIA_TOMMYS_STORY_CUS_181_BP19_TOMMYGUN", 
    "ATTACHMENT_MAFIA_TOMMYS_STORY_CUS_182_BP19_BARSIGN", 
    "ATTACHMENT_MAFIA_TOMMYS_STORY_CUS_182_BP19_BARSIGN_DESCRIPTION", 
    "ATTACHMENT_MAFIA_TOMMYS_STORY_CUS_183_BP19_MISSIONKIT", 
    "ATTACHMENT_MAFIA_TOMMYS_STORY_CUS_184_BP19_RACINGKIT", 
    "ATTACHMENT_NIGHT_RAID", 
    "ATTACHMENT_NIGHT_RAID_CUS_51_ARMIESG_FLAMETHROWER", 
    "ATTACHMENT_NIGHT_RAID_CUS_53_ARMIESG_PROJECTOR", 
    "ATTACHMENT_NIGHT_RAID_CUS_54_ARMIESG_OPTICALGUN", 
    "ATTACHMENT_NIGHT_RAID_CUS_55_ARMIESG_GUNSKIT", 
    "ATTACHMENT_NIGHT_RAID_CUS_77_ARMIESG_MG08", 
    "ATTACHMENT_NOSTALGIA_OVERLOAD", 
    "ATTACHMENT_NOSTALGIA_OVERLOAD_CUS_299_RETRO_TV", 
    "ATTACHMENT_NOSTALGIA_OVERLOAD_CUS_299_RETRO_TV_DESCRIPTION", 
    "ATTACHMENT_NOSTALGIA_OVERLOAD_CUS_300_RETRO_CONSOLE", 
    "ATTACHMENT_NOSTALGIA_OVERLOAD_CUS_301_RETRO_LAN", 
    "ATTACHMENT_NOSTALGIA_OVERLOAD_CUS_302_RETRO_SHELF", 
    "ATTACHMENT_NOSTALGIA_OVERLOAD_CUS_303_RETRO_PARTY", 
    "ATTACHMENT_OCEANIC_SENTINEL", 
    "ATTACHMENT_OCEANIC_SENTINEL_CUS_10_MARINE_HARPOON", 
    "ATTACHMENT_OCEANIC_SENTINEL_CUS_11_MARINE_SHARK", 
    "ATTACHMENT_OCEANIC_SENTINEL_CUS_11_MARINE_SHARK_DESCRIPTION", 
    "ATTACHMENT_OCEANIC_SENTINEL_CUS_17_MARINE_MINE", 
    "ATTACHMENT_OCEANIC_SENTINEL_CUS_18_MARINE_PERISCOPE", 
    "ATTACHMENT_OCEANIC_SENTINEL_CUS_19_MARINE_ANCHOR", 
    "ATTACHMENT_POWER_SURGE", 
    "ATTACHMENT_POWER_SURGE_CUS_264_WT_RANGEFINDER", 
    "ATTACHMENT_POWER_SURGE_CUS_265_WT_GUN", 
    "ATTACHMENT_POWER_SURGE_CUS_266_WT_BATTERY", 
    "ATTACHMENT_POWER_SURGE_CUS_267_WT_TRAP", 
    "ATTACHMENT_POWER_SURGE_CUS_267_WT_TRAP_DESCRIPTION", 
    "ATTACHMENT_POWER_SURGE_CUS_268_WT_GENERATOR", 
    "ATTACHMENT_QUARTERMASTER_S_CACHE", 
    "ATTACHMENT_QUARTERMASTER_S_CACHE_CUS_190_ARMIESA_SIGNALLAMP", 
    "ATTACHMENT_QUARTERMASTER_S_CACHE_CUS_191_ARMIESA_BROWNINGM1917", 
    "ATTACHMENT_QUARTERMASTER_S_CACHE_CUS_192_ARMIESA_JERRYCANS", 
    "ATTACHMENT_QUARTERMASTER_S_CACHE_CUS_193_ARMIESA_AIRBORNESET", 
    "ATTACHMENT_QUARTERMASTER_S_CACHE_CUS_59_ARMIESA_FIELDGEAR", 
    "ATTACHMENT_RELICS_OF_MEISHAN", 
    "ATTACHMENT_RELICS_OF_MEISHAN_CUS_284_FCN_TOTEM", 
    "ATTACHMENT_RELICS_OF_MEISHAN_CUS_284_FCN_TOTEM_DESCRIPTION", 
    "ATTACHMENT_RELICS_OF_MEISHAN_CUS_285_FCN_HELMET", 
    "ATTACHMENT_RELICS_OF_MEISHAN_CUS_286_FCN_EQUIPMENTLI", 
    "ATTACHMENT_RELICS_OF_MEISHAN_CUS_287_FCN_EQUIPMENTYAO", 
    "ATTACHMENT_RELICS_OF_MEISHAN_CUS_288_FCN_EQUIPMENTGUO"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.VEHICLE_CUSTOMIZATION.getBonusName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.VEHICLE_CUSTOMIZATION"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.VEHICLE_CUSTOMIZATION.getElementBonusDesc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, itemTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.VEHICLE_CUSTOMIZATION"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.VEHICLE_CUSTOMIZATION.getMapName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.VEHICLE_CUSTOMIZATION"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.VEHICLE_CUSTOMIZATION.getSeasonName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.VEHICLE_CUSTOMIZATION"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.VEHICLE_CUSTOMIZATION.getSeasonSelectedName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.VEHICLE_CUSTOMIZATION"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.VEHICLE_CUSTOMIZATION.getSheetBtnRemoveText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, itemType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.VEHICLE_CUSTOMIZATION"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.VEHICLE_CUSTOMIZATION.getSheetEmptyDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, itemType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.VEHICLE_CUSTOMIZATION"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.VEHICLE_CUSTOMIZATION.getSheetSeasonName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.VEHICLE_CUSTOMIZATION"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.VEHICLE_CUSTOMIZATION.getSheetVehPartName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, elementType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.VEHICLE_CUSTOMIZATION"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.VEHICLE_CUSTOMIZATION.getShortBonusName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.VEHICLE_CUSTOMIZATION"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo._DEFAULT_IMAGE_SCALE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.buildCustomizationItemDataVO

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.getItemPricesVO

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*itemPrices)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.isRendererPipelineDeferred

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Graphics and Rendering

## Relationships

- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.VEHICLE_CUSTOMIZATION - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.VEHICLE_CUSTOMIZATION - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.VEHICLE_CUSTOMIZATION.getElementBonusDesc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.VEHICLE_CUSTOMIZATION - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.VEHICLE_CUSTOMIZATION.getSheetEmptyDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.VEHICLE_CUSTOMIZATION - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.VEHICLE_CUSTOMIZATION.getSeasonSelectedName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.VEHICLE_CUSTOMIZATION - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.VEHICLE_CUSTOMIZATION.getSheetVehPartName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.VEHICLE_CUSTOMIZATION - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.VEHICLE_CUSTOMIZATION.getMapName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.VEHICLE_CUSTOMIZATION - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.VEHICLE_CUSTOMIZATION.getSheetSeasonName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.VEHICLE_CUSTOMIZATION - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.VEHICLE_CUSTOMIZATION.getBonusName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.VEHICLE_CUSTOMIZATION - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.VEHICLE_CUSTOMIZATION.getSeasonName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.VEHICLE_CUSTOMIZATION - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.VEHICLE_CUSTOMIZATION.getShortBonusName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.VEHICLE_CUSTOMIZATION - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.VEHICLE_CUSTOMIZATION.getSheetBtnRemoveText (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.CustomizationCarouselRendererVO - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.CustomizationCarouselRendererVO - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.CustomizationCarouselRendererVO.asDict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.getNotifications (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.getFilterDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.setManualData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.getNotificationDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.setUIFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.getFilterDefaults (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings._getValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.completeVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.setCounters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.getFavorites (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.clearCache (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.getCounters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.setNotifications (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings._readSection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.getNewbieHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.setNewbieHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings._readUserSection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.isCleanPC (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.getBattleHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.getUIFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.getFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.setSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.getSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.rebindKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.convert (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.getSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.setFavorites (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.getSettingsDefault (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.setBattleHints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.setFilter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.getManualData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings._setValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.onSettingsChanging (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.clearVersionedRules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.AccountSettings.setSessionSettings (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.EDITING_STYLE_REASONS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.ProjectionDecalFormTags - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo.EditingStyleReason - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_item_vo - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)