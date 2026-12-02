# web.web_client_api.ui.vehicle

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Client-Server Communication
- **Identifier:** REPL://module/web.web_client_api.ui.vehicle
- **Objects:** 350
- **Updated:** 2026-12-02 11:23:48

## Objects

### web.web_client_api.ui.vehicle

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/web/web_client_api/ui/vehicle.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 120, 
  "attribute_names": [
    "AccountSettings", 
    "ClientSelectableCameraObject", 
    "CompensationSpec", 
    "CompensationType", 
    "Currency", 
    "CustomizationModes", 
    "CustomizationNamesToTypes", 
    "DEFAULT_STYLED_VEHICLES", 
    "Field", 
    "GUI_ITEM_TYPE", 
    "ICustomizationService", 
    "IEpicBattleMetaGameController", 
    "IItemsCache", 
    "ITEM_TYPES", 
    "IVehicleComparisonBasket", 
    "ItemPackEntry", 
    "ItemPackType", 
    "ItemPackTypeGroup", 
    "LOG_ERROR", 
    "MONEY_UNDEFINED", 
    "Money", 
    "NotificationPriorityLevel", 
    "ObtainingMethods", 
    "OptionalBlocks", 
    "R", 
    "REQUIRED_COMPENSATION_FIELDS", 
    "REQUIRED_CUSTOMCREW_FIELDS", 
    "REQUIRED_ITEM_FIELDS", 
    "REQUIRED_TANKMAN_FIELDS", 
    "REQ_CRITERIA", 
    "STYLE_PREVIEW_VEHICLES_POOL", 
    "SoftException", 
    "SystemMessages", 
    "TabID", 
    "VEHICLE_PREVIEW", 
    "VEHPREVIEW_CONSTANTS", 
    "VIEW_ALIAS", 
    "VehicleCompareWebApiMixin", 
    "VehicleComparisonBasketWebApiMixin", 
    "VehicleOfferEntry", 
    "VehiclePreviewWebApiMixin", 
    "VehicleSellWebApiMixin", 
    "W2CSchema", 
    "_BPBitStylePreviewSchema", 
    "_CUSTOM_CREW_KEYS", 
    "_ItemPackEntry", 
    "_ItemPackValidationError", 
    "_MarathonRewardScreen", 
    "_MarathonVehiclePackPreviewSchema", 
    "_ShowcaseVehicleStylePreviewSchema", 
    "_VehicleCustomizationPreviewSchema", 
    "_VehicleListStylePreviewSchema", 
    "_VehicleMarathonStylePreviewSchema", 
    "_VehicleOfferEntry", 
    "_VehicleOffersPreviewSchema", 
    "_VehiclePackPreviewSchema", 
    "_VehiclePreviewSchema", 
    "_VehicleSchema", 
    "_VehicleStylePreviewSchema", 
    "_VehicleStylePreviewWithTabsSchema", 
    "_buyPriceValidator", 
    "_doesVehicleCDExist", 
    "_equalsCompensations", 
    "_getItemKey", 
    "_getOfferCrew", 
    "_getOfferID", 
    "_getOfferStr", 
    "_getRentLeft", 
    "_getStylePreviewShowFunc", 
    "_isValidObtainingMethod", 
    "_logger", 
    "_ms", 
    "_parseBuyPrice", 
    "_parseItemsPack", 
    "_parseOffers", 
    "_parseRent", 
    "_pushInvalidPreviewMessage", 
    "_validateBlocks", 
    "_validateItemsCompensation", 
    "_validateItemsCompensationRequiredFields", 
    "_validateItemsCustomCrewRequiredFields", 
    "_validateItemsPack", 
    "_validateItemsPackTypes", 
    "_validateItemsRequiredFields", 
    "_validatePrice", 
    "_validateVehiclesCDList", 
    "absolute_import", 
    "backport", 
    "basestring", 
    "canInstallStyle", 
    "dependency", 
    "event_dispatcher", 
    "first", 
    "g_currentVehicle", 
    "getCDFromId", 
    "getCurrentLocalServerTimestamp", 
    "getDateTimeInLocal", 
    "getDateTimeInUTC", 
    "getLogger", 
    "getTimeStructInLocal", 
    "getTimestampFromISO", 
    "groupby", 
    "partial", 
    "random", 
    "showHangar", 
    "showMarathonRewardScreen", 
    "showMissionsMarathon", 
    "showStyleBuyingPreview", 
    "showStylePreview", 
    "showStyleProgressionPreview", 
    "utcToLocalDatetime", 
    "vehicles", 
    "viewitems", 
    "w2c"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.ui.vehicle.AccountSettings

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

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### web.web_client_api.ui.vehicle.AccountSettings._AccountSettings__checkUserKeyBinding

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key=, command=, commandSectionItems=)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### web.web_client_api.ui.vehicle.AccountSettings._AccountSettings__getPlayerName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### web.web_client_api.ui.vehicle.AccountSettings._AccountSettings__getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### web.web_client_api.ui.vehicle.AccountSettings._AccountSettings__getUserSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### web.web_client_api.ui.vehicle.AccountSettings._AccountSettings__setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### web.web_client_api.ui.vehicle.AccountSettings._getValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### web.web_client_api.ui.vehicle.AccountSettings._readSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (ds, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Equipment and Consumables, Vehicles

### web.web_client_api.ui.vehicle.AccountSettings._readUserSection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.AccountSettings"
}

**Additional Topics:** Resources and Configuration, XML and Game Configuration, Equipment and Consumables, Vehicles

### web.web_client_api.ui.vehicle.AccountSettings._setValue

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### web.web_client_api.ui.vehicle.AccountSettings.checkAndResetFireKeyIfInUse

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (expectedCommand, expectedKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### web.web_client_api.ui.vehicle.AccountSettings.clearCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### web.web_client_api.ui.vehicle.AccountSettings.clearKeyAndSetNewCommand

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (newCommand, commandKey)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### web.web_client_api.ui.vehicle.AccountSettings.clearVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Vehicles

### web.web_client_api.ui.vehicle.AccountSettings.clearVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### web.web_client_api.ui.vehicle.AccountSettings.completeVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### web.web_client_api.ui.vehicle.AccountSettings.convert

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### web.web_client_api.ui.vehicle.AccountSettings.getBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, Vehicles

### web.web_client_api.ui.vehicle.AccountSettings.getBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, Vehicles

### web.web_client_api.ui.vehicle.AccountSettings.getCompletedVersionedRules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### web.web_client_api.ui.vehicle.AccountSettings.getCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Resources and Configuration, Vehicles

### web.web_client_api.ui.vehicle.AccountSettings.getFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### web.web_client_api.ui.vehicle.AccountSettings.getFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### web.web_client_api.ui.vehicle.AccountSettings.getFilterDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### web.web_client_api.ui.vehicle.AccountSettings.getFilterDefaults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (names)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### web.web_client_api.ui.vehicle.AccountSettings.getManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### web.web_client_api.ui.vehicle.AccountSettings.getManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### web.web_client_api.ui.vehicle.AccountSettings.getNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### web.web_client_api.ui.vehicle.AccountSettings.getNotificationDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, Vehicles

### web.web_client_api.ui.vehicle.AccountSettings.getNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, Vehicles

### web.web_client_api.ui.vehicle.AccountSettings.getSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### web.web_client_api.ui.vehicle.AccountSettings.getSessionSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### web.web_client_api.ui.vehicle.AccountSettings.getSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### web.web_client_api.ui.vehicle.AccountSettings.getSettingsDefault

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### web.web_client_api.ui.vehicle.AccountSettings.getUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### web.web_client_api.ui.vehicle.AccountSettings.getVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Vehicles

### web.web_client_api.ui.vehicle.AccountSettings.invalidateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Resources and Configuration, Security and Validation

### web.web_client_api.ui.vehicle.AccountSettings.isCleanPC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### web.web_client_api.ui.vehicle.AccountSettings.isVersionedRuleCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, ruleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### web.web_client_api.ui.vehicle.AccountSettings.onSettingsChanging

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### web.web_client_api.ui.vehicle.AccountSettings.overrideDefaultSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### web.web_client_api.ui.vehicle.AccountSettings.rebindKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (key, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Controls and Input, Resources and Configuration, Vehicles

### web.web_client_api.ui.vehicle.AccountSettings.removeOldCommandAndReuseFireKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (oldCommand, newCommand)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### web.web_client_api.ui.vehicle.AccountSettings.setBattleHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, Vehicles

### web.web_client_api.ui.vehicle.AccountSettings.setBattleMattersSetting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.AccountSettings"
}

**Additional Topics:** Battle Logic, Equipment and Consumables, Resources and Configuration, Vehicles

### web.web_client_api.ui.vehicle.AccountSettings.setCounters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Resources and Configuration, Vehicles

### web.web_client_api.ui.vehicle.AccountSettings.setFavorites

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### web.web_client_api.ui.vehicle.AccountSettings.setFilter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### web.web_client_api.ui.vehicle.AccountSettings.setManualData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### web.web_client_api.ui.vehicle.AccountSettings.setManualUnreadPages

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (content)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### web.web_client_api.ui.vehicle.AccountSettings.setNewbieHints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### web.web_client_api.ui.vehicle.AccountSettings.setNotifications

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Social Features and Communication, Vehicles

### web.web_client_api.ui.vehicle.AccountSettings.setSessionSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### web.web_client_api.ui.vehicle.AccountSettings.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### web.web_client_api.ui.vehicle.AccountSettings.setUIFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, Resources and Configuration, Vehicles, XML and Game Configuration

### web.web_client_api.ui.vehicle.AccountSettings.setVehicleViewedModules

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehIntCD, modules)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.AccountSettings"
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration, Vehicles

### web.web_client_api.ui.vehicle.AccountSettings.updateNewSettingsCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (defaultDict, savedDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.AccountSettings"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Resources and Configuration, Vehicles

### web.web_client_api.ui.vehicle.ClientSelectableCameraObject

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "allCameraObjects", 
    "deselectAll", 
    "hangarSpace", 
    "onDeselect", 
    "onEnterWorld", 
    "onLeaveWorld", 
    "onMouseClick", 
    "onSelect", 
    "setState", 
    "state", 
    "switchCamera"
  ], 
  "bases": [
    "ClientSelectableObject.ClientSelectableObject"
  ]
}

**Additional Topics:** Camera and View, Equipment and Consumables, Vehicles

### web.web_client_api.ui.vehicle.ClientSelectableCameraObject.deselectAll

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.ClientSelectableCameraObject"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Vehicles

### web.web_client_api.ui.vehicle.ClientSelectableCameraObject.onDeselect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.ClientSelectableCameraObject"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Vehicles

### web.web_client_api.ui.vehicle.ClientSelectableCameraObject.onEnterWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, prereqs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.ClientSelectableCameraObject"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Vehicles

### web.web_client_api.ui.vehicle.ClientSelectableCameraObject.onLeaveWorld

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.ClientSelectableCameraObject"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Vehicles

### web.web_client_api.ui.vehicle.ClientSelectableCameraObject.onMouseClick

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.ClientSelectableCameraObject"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Controls and Input, Vehicles

### web.web_client_api.ui.vehicle.ClientSelectableCameraObject.onSelect

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.ClientSelectableCameraObject"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Vehicles

### web.web_client_api.ui.vehicle.ClientSelectableCameraObject.setState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.ClientSelectableCameraObject"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Vehicles

### web.web_client_api.ui.vehicle.ClientSelectableCameraObject.state

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.vehicle.ClientSelectableCameraObject"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Vehicles

### web.web_client_api.ui.vehicle.ClientSelectableCameraObject.switchCamera

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.ClientSelectableCameraObject"
}

**Additional Topics:** Camera and View, Equipment and Consumables, Vehicles

### web.web_client_api.ui.vehicle.CompensationSpec

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

CompensationSpec(type, value, count)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "count", 
    "type", 
    "value"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.ui.vehicle.CompensationSpec._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.CompensationSpec"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.ui.vehicle.CompensationSpec._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new CompensationSpec object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.CompensationSpec"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.ui.vehicle.CompensationSpec._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new CompensationSpec object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.CompensationSpec"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.ui.vehicle.CompensationSpec.count

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.vehicle.CompensationSpec"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.ui.vehicle.CompensationSpec.type

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.vehicle.CompensationSpec"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.ui.vehicle.CompensationSpec.value

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.vehicle.CompensationSpec"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.ui.vehicle.CompensationType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "MONEY"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.ui.vehicle.Currency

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

### web.web_client_api.ui.vehicle.Currency.convertExternal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.Currency"
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Progression and Economy, Vehicles

### web.web_client_api.ui.vehicle.Currency.currencyExternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.Currency"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### web.web_client_api.ui.vehicle.Currency.currencyInternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.Currency"
}

**Additional Topics:** Equipment and Consumables, Progression and Economy, Vehicles

### web.web_client_api.ui.vehicle.GUI_ITEM_TYPE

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

### web.web_client_api.ui.vehicle.ICustomizationService

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 57, 
  "attribute_names": [
    "buyItems", 
    "changeStyleProgressionLevelPreview", 
    "closeCustomization", 
    "createCtx", 
    "destroyCtx", 
    "fini", 
    "getAnchorParams", 
    "getCamouflages", 
    "getCtx", 
    "getCurrentOutfit", 
    "getCurrentProgressionStyleLevel", 
    "getCurrentStyle", 
    "getCustomOutfit", 
    "getEmptyOutfit", 
    "getEmptyOutfitWithNationalEmblems", 
    "getHightlighter", 
    "getItemByCD", 
    "getItemByID", 
    "getItemCDByQuestID", 
    "getItems", 
    "getPaints", 
    "getPointForRegionLeaderLine", 
    "getQuestsForProgressionItem", 
    "getSelectionMode", 
    "getStyleItemByQuestID", 
    "getStyles", 
    "getTypedItemsByCDs", 
    "highlightRegions", 
    "init", 
    "isOver3dScene", 
    "isProgressionQuests", 
    "isRegionSelected", 
    "isStyleInstalled", 
    "lastAppliedSeason", 
    "onCustomizationHelperRecreated", 
    "onOutfitChanged", 
    "onRegionHighlighted", 
    "onVisibilityChanged", 
    "removeAdditionalProgressionData", 
    "resetHighlighting", 
    "resumeHighlighter", 
    "saveLastWrittenDataFromCtx", 
    "selectRegions", 
    "sellItem", 
    "setDOFenabled", 
    "setDOFparams", 
    "setSelectHighlighting", 
    "setSelectingRegionEnabled", 
    "showCustomization", 
    "startHighlighter", 
    "stopHighlighter", 
    "suspendHighlighter", 
    "tryOnOutfit"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Vehicles

### web.web_client_api.ui.vehicle.ICustomizationService.buyItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Vehicles

### web.web_client_api.ui.vehicle.ICustomizationService.changeStyleProgressionLevelPreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### web.web_client_api.ui.vehicle.ICustomizationService.closeCustomization

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Vehicles

### web.web_client_api.ui.vehicle.ICustomizationService.createCtx

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Vehicles

### web.web_client_api.ui.vehicle.ICustomizationService.destroyCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Damage and Destruction, Equipment and Consumables, Hangar and Garage

### web.web_client_api.ui.vehicle.ICustomizationService.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Vehicles

### web.web_client_api.ui.vehicle.ICustomizationService.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId, slotId, regionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Vehicles

### web.web_client_api.ui.vehicle.ICustomizationService.getCamouflages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.ICustomizationService"
}

**Additional Topics:** Vehicle Customization

### web.web_client_api.ui.vehicle.ICustomizationService.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Vehicles

### web.web_client_api.ui.vehicle.ICustomizationService.getCurrentOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Vehicles

### web.web_client_api.ui.vehicle.ICustomizationService.getCurrentProgressionStyleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Progression and Economy

### web.web_client_api.ui.vehicle.ICustomizationService.getCurrentStyle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Vehicles

### web.web_client_api.ui.vehicle.ICustomizationService.getCustomOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Vehicles

### web.web_client_api.ui.vehicle.ICustomizationService.getEmptyOutfit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Vehicles

### web.web_client_api.ui.vehicle.ICustomizationService.getEmptyOutfitWithNationalEmblems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Vehicles

### web.web_client_api.ui.vehicle.ICustomizationService.getHightlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Vehicles

### web.web_client_api.ui.vehicle.ICustomizationService.getItemByCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Vehicles

### web.web_client_api.ui.vehicle.ICustomizationService.getItemByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, itemID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Vehicles

### web.web_client_api.ui.vehicle.ICustomizationService.getItemCDByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### web.web_client_api.ui.vehicle.ICustomizationService.getItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Vehicles

### web.web_client_api.ui.vehicle.ICustomizationService.getPaints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Vehicles

### web.web_client_api.ui.vehicle.ICustomizationService.getPointForRegionLeaderLine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Vehicles

### web.web_client_api.ui.vehicle.ICustomizationService.getQuestsForProgressionItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### web.web_client_api.ui.vehicle.ICustomizationService.getSelectionMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.ICustomizationService"
}

**Additional Topics:** Battle Modes and Scenarios, Vehicle Customization, Equipment and Consumables, Hangar and Garage

### web.web_client_api.ui.vehicle.ICustomizationService.getStyleItemByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### web.web_client_api.ui.vehicle.ICustomizationService.getStyles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Vehicles

### web.web_client_api.ui.vehicle.ICustomizationService.getTypedItemsByCDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, itemCDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Vehicles

### web.web_client_api.ui.vehicle.ICustomizationService.highlightRegions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, regionsMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Vehicles

### web.web_client_api.ui.vehicle.ICustomizationService.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Vehicles

### web.web_client_api.ui.vehicle.ICustomizationService.isOver3dScene

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.vehicle.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Vehicles

### web.web_client_api.ui.vehicle.ICustomizationService.isProgressionQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Missions and Objectives

### web.web_client_api.ui.vehicle.ICustomizationService.isRegionSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Vehicles

### web.web_client_api.ui.vehicle.ICustomizationService.isStyleInstalled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Vehicles

### web.web_client_api.ui.vehicle.ICustomizationService.lastAppliedSeason

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.vehicle.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Vehicles

### web.web_client_api.ui.vehicle.ICustomizationService.removeAdditionalProgressionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (outfit, style, vehCD, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Progression and Economy

### web.web_client_api.ui.vehicle.ICustomizationService.resetHighlighting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Graphics and Rendering

### web.web_client_api.ui.vehicle.ICustomizationService.resumeHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Vehicles

### web.web_client_api.ui.vehicle.ICustomizationService.saveLastWrittenDataFromCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Vehicles

### web.web_client_api.ui.vehicle.ICustomizationService.selectRegions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, regionsMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Vehicles

### web.web_client_api.ui.vehicle.ICustomizationService.sellItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Vehicles

### web.web_client_api.ui.vehicle.ICustomizationService.setDOFenabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Vehicles

### web.web_client_api.ui.vehicle.ICustomizationService.setDOFparams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Vehicles

### web.web_client_api.ui.vehicle.ICustomizationService.setSelectHighlighting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Graphics and Rendering

### web.web_client_api.ui.vehicle.ICustomizationService.setSelectingRegionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Vehicles

### web.web_client_api.ui.vehicle.ICustomizationService.showCustomization

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Vehicles

### web.web_client_api.ui.vehicle.ICustomizationService.startHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Vehicles

### web.web_client_api.ui.vehicle.ICustomizationService.stopHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Vehicles

### web.web_client_api.ui.vehicle.ICustomizationService.suspendHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Vehicles

### web.web_client_api.ui.vehicle.ICustomizationService.tryOnOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.ICustomizationService"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Vehicles

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 87, 
  "attribute_names": [
    "DAILY_QUEST_ID", 
    "FINAL_BADGE_QUEST_ID", 
    "TOKEN_QUEST_ID", 
    "changeEquippedSkills", 
    "enableWelcomeScreen", 
    "getAbilityPointsForLevel", 
    "getAbilitySlotsOrder", 
    "getAbilitySlotsUnlockOrder", 
    "getActiveSeason", 
    "getAlertBlock", 
    "getAllLevelRewards", 
    "getAllSkillsInformation", 
    "getAllUnlockedSkillInfoBySkillId", 
    "getBaseEpicCriteria", 
    "getCompareVisibleVehiclesList", 
    "getCurrentCycleInfo", 
    "getCurrentLevel", 
    "getCurrentProgress", 
    "getCurrentSeasonID", 
    "getCycleInfo", 
    "getCycleOrdinalNumber", 
    "getDailyBattleQuests", 
    "getEpicSkills", 
    "getGroupedSkills", 
    "getLevelForPoints", 
    "getLevelProgress", 
    "getLevelRewards", 
    "getLevelsToUpgradeAllReserves", 
    "getMaxPlayerLevel", 
    "getMergedLevelRewards", 
    "getNextLevelXP", 
    "getNotChosenRewardCount", 
    "getNotChosenRewardTokens", 
    "getNumAbilitySlots", 
    "getPerformanceGroup", 
    "getPlayerLevelInfo", 
    "getPlayerRanksInfo", 
    "getPlayerRanksWithBonusInfo", 
    "getPointsForLevel", 
    "getPointsProgressForLevel", 
    "getRandomReservesBonusProbability", 
    "getReserveCategory", 
    "getReserveData", 
    "getReserveTechName", 
    "getSeasonData", 
    "getSeasonTimeRange", 
    "getSelectedSkills", 
    "getSkillLevelRanks", 
    "getSkillLevels", 
    "getSkillPoints", 
    "getStageLimit", 
    "getStats", 
    "getStoredEpicDiscount", 
    "getSuitableForQueueVehicleLevels", 
    "getTooltipData", 
    "getUnlockableInBattleVehLevels", 
    "getUnlockedAbilityIds", 
    "getValidVehicleLevels", 
    "hasAnyOfferGiftToken", 
    "hasSuitableVehicles", 
    "hasVehiclesToRent", 
    "increaseSkillLevel", 
    "isBattlePassDataEnabled", 
    "isCurVehicleSuitable", 
    "isCurrentCycleActive", 
    "isDailyQuestsRefreshAvailable", 
    "isDailyQuestsUnlocked", 
    "isEnabled", 
    "isEpicPrbActive", 
    "isMaxLevel", 
    "isNeedToTakeReward", 
    "isRandomReservesModeEnabled", 
    "isReserveStack", 
    "isUnlockVehiclesInBattleEnabled", 
    "onBattleAbilitiesUpdated", 
    "onEventEnded", 
    "onGameModeStatusTick", 
    "onPrimeTimeStatusUpdated", 
    "onUpdated", 
    "replaceOfferByGift", 
    "replaceOfferByReward", 
    "selectEpicBattle", 
    "setBattleTypeAsKnown", 
    "showProgressionDuringSomeStates", 
    "storeCycle"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController", 
    "skeletons.gui.game_control.ISeasonProvider"
  ]
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.changeEquippedSkills

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.enableWelcomeScreen

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, User Interface

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getAbilityPointsForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getAbilitySlotsOrder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getActiveSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getAlertBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getAllLevelRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getAllSkillsInformation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getBaseEpicCriteria

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getCompareVisibleVehiclesList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getCurrentCycleInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getCurrentLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getCurrentProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getCurrentSeasonID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getCycleInfo

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getCycleOrdinalNumber

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cycleID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getDailyBattleQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getEpicSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getGroupedSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getLevelForPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, points)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getLevelProgress

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getLevelRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getMaxPlayerLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getMergedLevelRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getNextLevelXP

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getNotChosenRewardCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getNotChosenRewardTokens

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getNumAbilitySlots

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getPerformanceGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Statistics and Analytics, Battle Logic, Entities and Components, Equipment and Consumables

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getPlayerLevelInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getPlayerRanksInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getPointsForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getPointsProgressForLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getRandomReservesBonusProbability

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getReserveCategory

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getReserveData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getReserveTechName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getSeasonData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getSeasonTimeRange

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Timers and Scheduling

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getSelectedSkills

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getSkillLevelRanks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getSkillLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getSkillPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getStageLimit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getStoredEpicDiscount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Store and Purchases

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Matchmaker and Matchmaking

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getTooltipData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tooltip)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getUnlockedAbilityIds

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getValidVehicleLevels

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.hasAnyOfferGiftToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Store and Purchases

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.hasSuitableVehicles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.hasVehiclesToRent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Store and Purchases

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.increaseSkillLevel

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Crew and Skills, Entities and Components, Equipment and Consumables

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.isBattlePassDataEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.isCurVehicleSuitable

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.isCurrentCycleActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.isDailyQuestsUnlocked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Missions and Objectives

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.isEpicPrbActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.isMaxLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.isNeedToTakeReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.isRandomReservesModeEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, Entities and Components, Equipment and Consumables

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.isReserveStack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, reserve)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.replaceOfferByGift

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Store and Purchases

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.replaceOfferByReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonuses)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.selectEpicBattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.setBattleTypeAsKnown

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Vehicles

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.showProgressionDuringSomeStates

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Progression and Economy

### web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.storeCycle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.IEpicBattleMetaGameController"
}

**Additional Topics:** Battle Logic, Entities and Components, Equipment and Consumables, Store and Purchases

### web.web_client_api.ui.vehicle.IVehicleComparisonBasket

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "addVehicle", 
    "addVehicles", 
    "applyNewParameters", 
    "cloneVehicle", 
    "getVehicleAt", 
    "getVehiclesCDs", 
    "getVehiclesCount", 
    "getVehiclesPropertiesIter", 
    "isAvailable", 
    "isEnabled", 
    "isFull", 
    "isLocked", 
    "isReadyToAdd", 
    "maxVehiclesToCompare", 
    "onChange", 
    "onNationChange", 
    "onParametersChange", 
    "onSwitchChange", 
    "removeAllVehicles", 
    "removeVehicleByIdx", 
    "revertVehicleByIdx", 
    "writeCache"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.ui.vehicle.IVehicleComparisonBasket.addVehicle

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.IVehicleComparisonBasket"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.ui.vehicle.IVehicleComparisonBasket.addVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehCDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.IVehicleComparisonBasket"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.ui.vehicle.IVehicleComparisonBasket.applyNewParameters

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.IVehicleComparisonBasket"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.ui.vehicle.IVehicleComparisonBasket.cloneVehicle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.IVehicleComparisonBasket"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.ui.vehicle.IVehicleComparisonBasket.getVehicleAt

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.IVehicleComparisonBasket"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.ui.vehicle.IVehicleComparisonBasket.getVehiclesCDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.IVehicleComparisonBasket"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.ui.vehicle.IVehicleComparisonBasket.getVehiclesCount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.IVehicleComparisonBasket"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.ui.vehicle.IVehicleComparisonBasket.getVehiclesPropertiesIter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, getter)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.IVehicleComparisonBasket"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.ui.vehicle.IVehicleComparisonBasket.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.IVehicleComparisonBasket"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.ui.vehicle.IVehicleComparisonBasket.isEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.IVehicleComparisonBasket"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.ui.vehicle.IVehicleComparisonBasket.isFull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.IVehicleComparisonBasket"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.ui.vehicle.IVehicleComparisonBasket.isLocked

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.vehicle.IVehicleComparisonBasket"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.ui.vehicle.IVehicleComparisonBasket.isReadyToAdd

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.IVehicleComparisonBasket"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.ui.vehicle.IVehicleComparisonBasket.maxVehiclesToCompare

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.vehicle.IVehicleComparisonBasket"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.ui.vehicle.IVehicleComparisonBasket.removeAllVehicles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.IVehicleComparisonBasket"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.ui.vehicle.IVehicleComparisonBasket.removeVehicleByIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.IVehicleComparisonBasket"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.ui.vehicle.IVehicleComparisonBasket.revertVehicleByIdx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, index)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.IVehicleComparisonBasket"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.ui.vehicle.IVehicleComparisonBasket.writeCache

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.IVehicleComparisonBasket"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.ui.vehicle.ItemPackTypeGroup

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 22, 
  "attribute_names": [
    "ATTACHMENT", 
    "CAMOUFLAGE", 
    "CREW", 
    "CREW_BOOKS", 
    "CUSTOM", 
    "CUSTOMIZATION", 
    "DECAL", 
    "DISCOUNT", 
    "GOODIE", 
    "ITEM", 
    "MODIFICATION", 
    "OFFER", 
    "PAINT", 
    "PERSONAL_NUMBER", 
    "PROJECTION_DECAL", 
    "STYLE", 
    "TMAN_TOKEN", 
    "TOKEN", 
    "TRADE_IN", 
    "VEHICLE"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.ui.vehicle.LOG_ERROR

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.ui.vehicle.NotificationPriorityLevel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "HIGH", 
    "LOW", 
    "MEDIUM", 
    "NC_MAPPING", 
    "RANGE", 
    "convertFromNC"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication, Vehicles

### web.web_client_api.ui.vehicle.NotificationPriorityLevel.convertFromNC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, priority)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.NotificationPriorityLevel"
}

**Additional Topics:** Equipment and Consumables, Social Features and Communication, Vehicles

### web.web_client_api.ui.vehicle.OptionalBlocks

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "ALL", 
    "BUYING_PANEL", 
    "CLOSE_BUTTON"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.ui.vehicle.R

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

### web.web_client_api.ui.vehicle.REQ_CRITERIA

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 41, 
  "attribute_names": [
    "ALL", 
    "ARTEFACT", 
    "BADGE", 
    "BATTLE_BOOSTER", 
    "BOOSTER", 
    "COLLECTIBLE", 
    "CREW_ITEM", 
    "CREW_SKINS", 
    "CUSTOM", 
    "CUSTOMIZATION", 
    "DEMOUNT_KIT", 
    "DISCLOSABLE", 
    "DISCOUNT_BUY", 
    "DISCOUNT_SELL", 
    "EMPTY", 
    "EQUIPMENT", 
    "HIDDEN", 
    "INNATION_IDS", 
    "INVENTORY", 
    "INVENTORY_OR_UNLOCKED", 
    "IN_CD_LIST", 
    "IN_OWNERSHIP", 
    "ITEM_TYPES", 
    "ITEM_TYPES_NAMES", 
    "MENTORING_LICENSE", 
    "NATIONS", 
    "NONE", 
    "OPTIONAL_DEVICE", 
    "RECERTIFICATION_FORM", 
    "RECRUIT", 
    "REMOVABLE", 
    "SECRET", 
    "SHELL", 
    "TANKMAN", 
    "TYPE_CRITERIA", 
    "UNLOCKED", 
    "VEHICLE"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.ui.vehicle.REQ_CRITERIA.ALL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.ui.vehicle.REQ_CRITERIA.ARTEFACT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.ui.vehicle.REQ_CRITERIA.BADGE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.ui.vehicle.REQ_CRITERIA.BATTLE_BOOSTER

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Battle Logic, Vehicles

### web.web_client_api.ui.vehicle.REQ_CRITERIA.COLLECTIBLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.ui.vehicle.REQ_CRITERIA.CREW_ITEM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### web.web_client_api.ui.vehicle.REQ_CRITERIA.CREW_SKINS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.REQ_CRITERIA"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Vehicles

### web.web_client_api.ui.vehicle.REQ_CRITERIA.CUSTOM

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (predicate)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.ui.vehicle.REQ_CRITERIA.CUSTOMIZATION

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.REQ_CRITERIA"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Hangar and Garage, Vehicles

### web.web_client_api.ui.vehicle.REQ_CRITERIA.DEMOUNT_KIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.ui.vehicle.REQ_CRITERIA.DISCLOSABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.ui.vehicle.REQ_CRITERIA.DISCOUNT_BUY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.ui.vehicle.REQ_CRITERIA.DISCOUNT_SELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.ui.vehicle.REQ_CRITERIA.EMPTY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.ui.vehicle.REQ_CRITERIA.EQUIPMENT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.ui.vehicle.REQ_CRITERIA.HIDDEN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.ui.vehicle.REQ_CRITERIA.INNATION_IDS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (innationIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.ui.vehicle.REQ_CRITERIA.INVENTORY

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.ui.vehicle.REQ_CRITERIA.INVENTORY_OR_UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.ui.vehicle.REQ_CRITERIA.IN_CD_LIST

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsList)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.ui.vehicle.REQ_CRITERIA.IN_OWNERSHIP

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.ui.vehicle.REQ_CRITERIA.ITEM_TYPES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.ui.vehicle.REQ_CRITERIA.ITEM_TYPES_NAMES

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.ui.vehicle.REQ_CRITERIA.MENTORING_LICENSE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.ui.vehicle.REQ_CRITERIA.NATIONS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (nationIDs=['sweden', 'ussr', 'china', 'usa', 'uk', 'czech', 'japan', 'poland', 'italy', 'g)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.ui.vehicle.REQ_CRITERIA.NONE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.ui.vehicle.REQ_CRITERIA.OPTIONAL_DEVICE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.ui.vehicle.REQ_CRITERIA.RECERTIFICATION_FORM

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.ui.vehicle.REQ_CRITERIA.RECRUIT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.ui.vehicle.REQ_CRITERIA.REMOVABLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.ui.vehicle.REQ_CRITERIA.SECRET

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.ui.vehicle.REQ_CRITERIA.SHELL

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.REQ_CRITERIA"
}

**Additional Topics:** Ballistics and Shells, Equipment and Consumables, Vehicles

### web.web_client_api.ui.vehicle.REQ_CRITERIA.TANKMAN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.REQ_CRITERIA"
}

**Additional Topics:** Vehicles, Equipment and Consumables

### web.web_client_api.ui.vehicle.REQ_CRITERIA.TYPE_CRITERIA

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (itemsTypeID, condition)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.ui.vehicle.REQ_CRITERIA.UNLOCKED

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.ui.vehicle.REQ_CRITERIA.VEHICLE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.REQ_CRITERIA"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.ui.vehicle.VEHICLE_PREVIEW

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 143, 
  "attribute_names": [
    "BUYINGPANEL_ALERTLABEL", 
    "BUYINGPANEL_AVAILABLEFORWOTPLUS", 
    "BUYINGPANEL_BUYBTN_LABEL_BUY", 
    "BUYINGPANEL_BUYBTN_LABEL_BUYITEMPACK", 
    "BUYINGPANEL_BUYBTN_LABEL_EXCHANGE", 
    "BUYINGPANEL_BUYBTN_LABEL_FORCOINSOBTAIN", 
    "BUYINGPANEL_BUYBTN_LABEL_FREEOBTAIN", 
    "BUYINGPANEL_BUYBTN_LABEL_OBTAIN", 
    "BUYINGPANEL_BUYBTN_LABEL_OFFSPRING", 
    "BUYINGPANEL_BUYBTN_LABEL_RENT", 
    "BUYINGPANEL_BUYBTN_LABEL_RESEARCH", 
    "BUYINGPANEL_BUYBTN_LABEL_RESTORE", 
    "BUYINGPANEL_BUYBTN_LABEL_TOBOXES", 
    "BUYINGPANEL_COLLECTIBLE_NOTRESEARCHEDVEHICLESWARNING", 
    "BUYINGPANEL_COMPENSATION", 
    "BUYINGPANEL_COMPENSATION_BODY", 
    "BUYINGPANEL_CUSTOMOFFER_BUY", 
    "BUYINGPANEL_CUSTOMOFFER_RESEARCH", 
    "BUYINGPANEL_FROMBOXES_FULLLABEL", 
    "BUYINGPANEL_FROMBOXES_HIGHLIGHTENLABEL", 
    "BUYINGPANEL_FROMBOXES_LABEL", 
    "BUYINGPANEL_FRONTLINEPACK_COUPONLABEL", 
    "BUYINGPANEL_FRONTLINEPACK_TITLELABEL_ACTIVE", 
    "BUYINGPANEL_FRONTLINEPACK_TITLELABEL_INACTIVE", 
    "BUYINGPANEL_FRONTLINEPACK_TITLELABEL_INACTIVE_ADD_DISCOUNT", 
    "BUYINGPANEL_LABEL", 
    "BUYINGPANEL_NOTRESEARCHEDVEHICLEWARNING", 
    "BUYINGPANEL_OFFER_RENT_FRONTLINE_DESCRIPTION_BODY_CREDITS", 
    "BUYINGPANEL_OFFER_RENT_FRONTLINE_DESCRIPTION_BODY_GOLD", 
    "BUYINGPANEL_OFFER_RENT_FRONTLINE_DESCRIPTION_HEADER", 
    "BUYINGPANEL_OFFER_RENT_FRONTLINE_TOOLTIP_BEST_OFFER", 
    "BUYINGPANEL_OFFER_RENT_FRONTLINE_TOOLTIP_BEST_OFFER_BODY", 
    "BUYINGPANEL_OFFER_RENT_FRONTLINE_TOOLTIP_BEST_OFFER_HEADER", 
    "BUYINGPANEL_OFFER_RENT_FRONTLINE_TOOLTIP_BODY_CYCLESLEFT", 
    "BUYINGPANEL_OFFER_RENT_FRONTLINE_TOOLTIP_BODY_TIMELEFT", 
    "BUYINGPANEL_OFFER_RENT_LABEL_CYCLE", 
    "BUYINGPANEL_OFFER_RENT_LABEL_CYCLES", 
    "BUYINGPANEL_OFFER_RENT_LABEL_ENUM", 
    "BUYINGPANEL_OFFER_RENT_LABEL_SEASON", 
    "BUYINGPANEL_OFFER_RENT_NAME_CYCLE", 
    "BUYINGPANEL_OFFER_RENT_NAME_CYCLES", 
    "BUYINGPANEL_OFFER_RENT_NAME_ENUM", 
    "BUYINGPANEL_OFFER_RENT_NAME_SEASON", 
    "BUYINGPANEL_OFFER_RENT_TITLE_FRONTLINE_ORDINAL", 
    "BUYINGPANEL_PERSONALTRADEIN_TITLE", 
    "BUYINGPANEL_PRESENT", 
    "BUYINGPANEL_PROGRESSIONSTYLES_CURRENTLEVEL", 
    "BUYINGPANEL_PROGRESSIONSTYLES_NOTIFICATION_REWIND_ENABLE_TEXT", 
    "BUYINGPANEL_PROGRESSIONSTYLES_NOTIFICATION_TEXT", 
    "BUYINGPANEL_STYLE_BUTTON_BUY", 
    "BUYINGPANEL_STYLE_CAPTION_USERMONEY", 
    "BUYINGPANEL_STYLE_DESCRIPTION_MAXLEVEL", 
    "BUYINGPANEL_STYLE_DESCRIPTION_NONPROGRESSION", 
    "BUYINGPANEL_STYLE_DESCRIPTION_WAITING", 
    "BUYINGPANEL_STYLE_STATUS_1", 
    "BUYINGPANEL_STYLE_STATUS_2", 
    "BUYINGPANEL_TRADEINLABEL", 
    "BUYINGPANEL_TRADEIN_EXPIRED", 
    "BUYINGPANEL_TRADEIN_FOOTERNOTE", 
    "BUYINGPANEL_TRADEIN_INVALIDTRADEOFFVEHICLE", 
    "BUYINGPANEL_TRADEIN_NOTAVAILABLETRADEOFFVEHICLES", 
    "BUYINGPANEL_TRADEIN_PERSONALTRADEOFFPRICETEXT", 
    "BUYINGPANEL_TRADEIN_TRADEOFFPRICEFREETEXT", 
    "BUYINGPANEL_TRADEIN_TRADEOFFPRICETEXT", 
    "BUYINGPANEL_UNIQUEVEHICLELABEL", 
    "DISCLAIMER", 
    "DISCLAIMER_BUTTON", 
    "HEADER_BACKBTN_DESCRLABEL_BATTLEMATTERS", 
    "HEADER_BACKBTN_DESCRLABEL_BATTLEMATTERSMAINREWARD", 
    "HEADER_BACKBTN_DESCRLABEL_BLUEPRINTSEXCHANGE", 
    "HEADER_BACKBTN_DESCRLABEL_CLANSUPPLY", 
    "HEADER_BACKBTN_DESCRLABEL_COLLECTIONS", 
    "HEADER_BACKBTN_DESCRLABEL_ENUM", 
    "HEADER_BACKBTN_DESCRLABEL_EVENTPROGRESSION", 
    "HEADER_BACKBTN_DESCRLABEL_FRONTLINE", 
    "HEADER_BACKBTN_DESCRLABEL_HANGAR", 
    "HEADER_BACKBTN_DESCRLABEL_LUNAR_MARATHON", 
    "HEADER_BACKBTN_DESCRLABEL_LUNAR_MARATHON_POST", 
    "HEADER_BACKBTN_DESCRLABEL_MARATHON", 
    "HEADER_BACKBTN_DESCRLABEL_PERSONALAWARDS", 
    "HEADER_BACKBTN_DESCRLABEL_RANKED", 
    "HEADER_BACKBTN_DESCRLABEL_REFERRALPROGRAM", 
    "HEADER_BACKBTN_DESCRLABEL_RESEARCHTREE", 
    "HEADER_BACKBTN_DESCRLABEL_RESOURCEWELL", 
    "HEADER_BACKBTN_DESCRLABEL_SHOP", 
    "HEADER_BACKBTN_DESCRLABEL_SKILLTREEPRESTIGE", 
    "HEADER_BACKBTN_DESCRLABEL_STORAGE", 
    "HEADER_BACKBTN_DESCRLABEL_VEHICLECOMPARE", 
    "HEADER_BACKBTN_LABEL", 
    "HEADER_CLOSEBTN_LABEL", 
    "HEADER_TITLE", 
    "HERO_HEADER_TITLE", 
    "INFOPANEL_COLLECTIBLE_DESC", 
    "INFOPANEL_COLLECTIBLE_TITLE", 
    "INFOPANEL_LEVEL", 
    "INFOPANEL_PREMIUM_BONSTEXT", 
    "INFOPANEL_PREMIUM_BONSTITLE", 
    "INFOPANEL_PREMIUM_BUILTINEQUPMENTTEXT", 
    "INFOPANEL_PREMIUM_BUILTINEQUPMENTTITLE", 
    "INFOPANEL_PREMIUM_CREDITSMULTIPLIER", 
    "INFOPANEL_PREMIUM_CREDITSTEXT", 
    "INFOPANEL_PREMIUM_CREWTRANSFERTEXT", 
    "INFOPANEL_PREMIUM_CREWTRANSFERTITLE", 
    "INFOPANEL_PREMIUM_FREEEXPMULTIPLIER", 
    "INFOPANEL_PREMIUM_FREEEXPTEXT", 
    "INFOPANEL_PREMIUM_NOCREWTRANSFERPENALTYTEXT", 
    "INFOPANEL_PREMIUM_RESERVETEXT", 
    "INFOPANEL_PREMIUM_RESERVETITLE", 
    "INFOPANEL_TAB_BROWSE_NAME", 
    "INFOPANEL_TAB_CREWINFO_LOCKTITLE", 
    "INFOPANEL_TAB_CREWINFO_NAME", 
    "INFOPANEL_TAB_ELITEFACTSHEET_INFO", 
    "INFOPANEL_TAB_ELITEFACTSHEET_TITLE", 
    "INFOPANEL_TAB_FACTSHEET_NAME", 
    "INFOPANEL_TAB_LISTDESC_CREW", 
    "INFOPANEL_TAB_LISTDESC_CREWEQUIPS", 
    "INFOPANEL_TAB_LISTDESC_CREWSKILLS", 
    "INFOPANEL_TAB_LISTDESC_CREWSKILLSEQUIPS", 
    "INFOPANEL_TAB_MODULES_NAME", 
    "INFOPANEL_TAB_MODULES_UNLOCKABLEMODULES", 
    "MODULESPANEL_LABEL", 
    "MODULESPANEL_NOMODULESOPTIONS", 
    "MODULESPANEL_STATUS_TEXT", 
    "MODULESPANEL_TITLE", 
    "SHOWCASESTYLEBUYING_ACTIONBTN_LABEL_BUY", 
    "SHOWCASESTYLEBUYING_ACTIONBTN_TOOLTIP_NOTENOUGHFUNDS", 
    "SHOWCASESTYLEBUYING_ACTIONBTN_TOOLTIP_SERVICEUNAVAILABLE", 
    "SHOWCASESTYLEBUYING_ACTIONBTN_TOOLTIP_UNAVAILABLE", 
    "SHOWCASESTYLEBUYING_BOUGHTMSG", 
    "SHOWCASESTYLEBUYING_NOVEHICLEMSG", 
    "SHOWCASESTYLEBUYING_OUTOFTIMEMSG", 
    "SHOWCASESTYLEBUYING_TIMEREMAINING_DESC", 
    "TOPPANEL_TAB_BASEVEHICLE_VEHICLE", 
    "TOPPANEL_TAB_PERSONALNUMBERVEHICLE_STYLE", 
    "TOPPANEL_TAB_STYLE", 
    "TOPPANEL_TAB_VEHICLE", 
    "getBackBtnLabel", 
    "getOfferLabel", 
    "getOfferName"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### web.web_client_api.ui.vehicle.VEHICLE_PREVIEW.getBackBtnLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.VEHICLE_PREVIEW"
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### web.web_client_api.ui.vehicle.VEHICLE_PREVIEW.getOfferLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.VEHICLE_PREVIEW"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases, Vehicles

### web.web_client_api.ui.vehicle.VEHICLE_PREVIEW.getOfferName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.VEHICLE_PREVIEW"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases, Vehicles

### web.web_client_api.ui.vehicle.VEHPREVIEW_CONSTANTS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 40, 
  "attribute_names": [
    "BATTLE_BONUS", 
    "BOTTOM_PANEL_LINKAGE", 
    "BOTTOM_PANEL_OFFER_GIFT_LINKAGE", 
    "BOTTOM_PANEL_OFFER_GIFT_PY_ALIAS", 
    "BOTTOM_PANEL_PY_ALIAS", 
    "BOTTOM_PANEL_SHOWCASE_STYLE_BUYING_LINKAGE", 
    "BOTTOM_PANEL_SHOWCASE_STYLE_BUYING_PY_ALIAS", 
    "BOTTOM_PANEL_STYLE_BUYING_LINKAGE", 
    "BOTTOM_PANEL_STYLE_BUYING_PY_ALIAS", 
    "BOTTOM_PANEL_STYLE_PROGRESSION_LINKAGE", 
    "BOTTOM_PANEL_STYLE_PROGRESSION_PY_ALIAS", 
    "BOTTOM_PANEL_TRADE_IN_LINKAGE", 
    "BOTTOM_PANEL_TRADE_IN_PY_ALIAS", 
    "BOTTOM_PANEL_WELL", 
    "BOTTOM_PANEL_WELL_PY_ALIAS", 
    "BOTTOM_PANEL_WOT_PLUS_LINKAGE", 
    "BROWSE_LINKAGE", 
    "COLLECTIBLE", 
    "COLLECTIBLE_WITHOUT_MODULES", 
    "CREDIT_BONUS", 
    "CREW_BONUS", 
    "CREW_INFO_DATA_CLASS_NAME", 
    "CREW_INFO_LINKAGE", 
    "CREW_TAB_INJECT", 
    "ELITE_FACT_SHEET_DATA_CLASS_NAME", 
    "ELITE_FACT_SHEET_LINKAGE", 
    "FACT_SHEET_DATA_CLASS_NAME", 
    "FACT_SHEET_LINKAGE", 
    "MODULES_LINKAGE", 
    "MODULES_PY_ALIAS", 
    "PARAMETERS_PY_ALIAS", 
    "REGULAR", 
    "REPLACE_BONUS", 
    "TOP_PANEL_TABS_LINKAGE", 
    "TOP_PANEL_TABS_PY_ALIAS", 
    "TRADE_OFF_WIDGET_ALIAS"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### web.web_client_api.ui.vehicle.VIEW_ALIAS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 234, 
  "attribute_names": [
    "ACOUSTIC_POPOVER", 
    "ADVANCED_ACHIEVEMENTS_EARNING_VIEW", 
    "AMMUNITION_SETUP_VIEW", 
    "AWARD_WINDOW", 
    "AWARD_WINDOW_MODAL", 
    "BADGES_PAGE", 
    "BATTLEPASS_CAROUSEL_FILTER_POPOVER", 
    "BATTLE_ABILITY_SELECT_POPOVER", 
    "BATTLE_LOADING", 
    "BATTLE_PAGES", 
    "BATTLE_PASS", 
    "BATTLE_PASS_BADGES_DEMO", 
    "BATTLE_PASS_BROWSER", 
    "BATTLE_PASS_VEHICLE_PREVIEW", 
    "BATTLE_PASS_VIDEO_BROWSER", 
    "BATTLE_QUEUE", 
    "BATTLE_RESULTS", 
    "BATTLE_ROYALE_PAGE", 
    "BATTLE_STRONGHOLDS_QUEUE", 
    "BLUEPRINTS_EXCHANGE_VIEW", 
    "BOOSTERS_PANEL", 
    "BOOSTER_INFO_WINDOW", 
    "BOTS_MENU", 
    "BROWSER", 
    "BROWSER_LOBBY_TOP_SUB", 
    "BROWSER_OVERLAY", 
    "BROWSER_VIEW", 
    "BROWSER_WINDOW", 
    "BROWSER_WINDOW_MODAL", 
    "BUTTON_DIALOG", 
    "CALENDAR", 
    "CAMPAIGN_SELECTOR", 
    "CHALLENGES_INFO", 
    "CHECK_BOX_DIALOG", 
    "CLAN_NOTIFICATION_WINDOW", 
    "CLAN_SUPPLY_INFO_VIEW", 
    "CLASSIC_BATTLE_PAGE", 
    "COLLECTIONS_PAGE", 
    "COLOR_SETTING", 
    "COMP7_BATTLE_PAGE", 
    "COMP7_LIGHT_BATTLE_PAGE", 
    "CONFIGURABLE_VEHICLE_PREVIEW", 
    "CONFIRM_EXCHANGE_DIALOG", 
    "CONFIRM_EXCHANGE_DIALOG_MODAL", 
    "CONFIRM_MODULE_DIALOG", 
    "CREW_OPERATIONS_POPOVER", 
    "CUSTOMIZATION_ANCHOR_POPOVER", 
    "CUSTOMIZATION_BOTTOM_PANEL", 
    "CUSTOMIZATION_EDITED_KIT_POPOVER", 
    "CUSTOMIZATION_FILTER_POPOVER", 
    "CUSTOMIZATION_INSCRIPTION_CONTROLLER", 
    "CUSTOMIZATION_ITEMS_POPOVER", 
    "CUSTOMIZATION_KIT_POPOVER", 
    "CUSTOMIZATION_PROGRESSIVE_KIT_POPOVER", 
    "CUSTOMIZATION_PROPERTIES_SHEET", 
    "CUSTOMIZATION_STYLE_INFO", 
    "DEMONSTRATOR_WINDOW", 
    "DEV_BATTLE_PAGE", 
    "EPIC_BATTLE_PAGE", 
    "EPIC_RANDOM_PAGE", 
    "EULA", 
    "EULA_FULL", 
    "EVENT_BATTLE_PAGE", 
    "EVENT_LOADING", 
    "EXIT_FROM_RESEARCH", 
    "FEEDBACK_BATTLE_BORDER_MAP", 
    "FEEDBACK_BATTLE_EVENTS", 
    "FEEDBACK_DAMAGE_INDICATOR", 
    "FEEDBACK_DAMAGE_LOG", 
    "FEEDBACK_QUESTS_PROGRESS", 
    "FITTING_SELECT_POPOVER", 
    "FREE_X_P_INFO_WINDOW", 
    "GAMMA_WIZARD", 
    "GOODIE_INFO_WINDOW", 
    "GRINCH_BATTLE_PAGE", 
    "GRINCH_LOADING", 
    "GRINCH_SETTINGS_WINDOW", 
    "G_E_INSPECT_WINDOW", 
    "HANGAR_TANK_CAROUSEL_FILTER_POPOVER", 
    "HERO_VEHICLE_PREVIEW", 
    "HOLIDAY_OPS", 
    "HOLIDAY_OPS_GAMEBOARD", 
    "HOLIDAY_OPS_GAMEBOARD_INFO", 
    "HO_LOOT_BOXES_INFO_VIEW", 
    "HO_LOOT_BOXES_MAIN_VIEW", 
    "ICON_DIALOG", 
    "ICON_PRICE_DIALOG", 
    "IMAGE_VIEW", 
    "INGAME_DETAILS_HELP", 
    "INGAME_HELP", 
    "INGAME_MENU", 
    "LAST_STAND_BATTLE_PAGE", 
    "LEGACY_LOBBY_HANGAR", 
    "LEGAL_INFO_TOP_WINDOW", 
    "LEGAL_INFO_WINDOW", 
    "LOBBY_BARRACKS", 
    "LOBBY_CLAN_SUPPLY", 
    "LOBBY_CUSTOMIZATION", 
    "LOBBY_EVENT_BOARDS_AWARDGROUP", 
    "LOBBY_EVENT_BOARDS_MAINTENANCE", 
    "LOBBY_EVENT_BOARDS_PAGINATION", 
    "LOBBY_EVENT_BOARDS_TABLE", 
    "LOBBY_FOOTER_OVERLAPPING", 
    "LOBBY_HANGAR", 
    "LOBBY_HEADER", 
    "LOBBY_HEADER_OVERLAPPING", 
    "LOBBY_MENU", 
    "LOBBY_MISSIONS", 
    "LOBBY_MISSION_DETAILS", 
    "LOBBY_PERSONAL_MISSIONS", 
    "LOBBY_PERSONAL_MISSION_DETAILS", 
    "LOBBY_PROFILE", 
    "LOBBY_STORAGE", 
    "LOBBY_STORE", 
    "LOBBY_STRONGHOLD", 
    "LOBBY_TECHTREE", 
    "LOBBY_TOURNAMENTS", 
    "LOBBY_VEHICLE_MARKER_VIEW", 
    "LOGIN_QUEUE", 
    "LOOT_BOXES_AUTO_OPEN_VIEW", 
    "LOOT_BOXES_INFO_VIEW", 
    "LOOT_BOXES_INTRO_BROWSER_VIEW", 
    "LOOT_BOXES_MAIN_VIEW", 
    "LS_BATTLE_RESULTS", 
    "LS_OVERLAY_WEB_STORE", 
    "MANUAL_BROWSER_VIEW", 
    "MANUAL_CHAPTER_VIEW", 
    "MAPBOX_INFO_OVERLAY", 
    "MAPS_TRAINING_BATTLE_RESULTS", 
    "MAPS_TRAINING_PAGE", 
    "MARATHON_VEHICLE_PREVIEW", 
    "MINIMAP_GRID", 
    "MINIMAP_LOBBY", 
    "MINIMAP_ON_BATTLE_LOADING", 
    "MISSION_AWARD_WINDOW", 
    "MODULE_INFO_WINDOW", 
    "NOTIFICATIONS_LIST", 
    "NOTIFICATION_VIEWER", 
    "OFFER_GIFT_VEHICLE_PREVIEW", 
    "OFFER_GIFT_VIEW", 
    "ONBOARDING_BATTLE_PAGE", 
    "ONBOARDING_SETTINGS_WINDOW", 
    "OPT_DEVICES_SELECT_POPOVER", 
    "OVERLAY_WEB_STORE", 
    "PACK_ITEM_POPOVER", 
    "PERSONAL_MISSIONS_3", 
    "PERSONAL_MISSIONS_BROWSER_VIEW", 
    "PERSONAL_MISSIONS_PAGE", 
    "PET_EVENT", 
    "PET_EVENT_FULLSCREEN", 
    "PET_STORAGE", 
    "PM_CONFIRMATION_DIALOG", 
    "POST_BATTLE_RESULTS", 
    "PROFILE_ACHIEVEMENTS_PAGE", 
    "PROFILE_ACHIEVEMENTS_WINDOW", 
    "PROFILE_AWARDS", 
    "PROFILE_COLLECTIONS_PAGE", 
    "PROFILE_FORMATIONS_PAGE", 
    "PROFILE_HOF", 
    "PROFILE_PRESTIGE_EMBLEM_WIDGET", 
    "PROFILE_PRESTIGE_WIDGET", 
    "PROFILE_STATISTICS", 
    "PROFILE_SUMMARY_PAGE", 
    "PROFILE_SUMMARY_WINDOW", 
    "PROFILE_TAB_NAVIGATOR", 
    "PROFILE_TECHNIQUE_PAGE", 
    "PROFILE_TECHNIQUE_WINDOW", 
    "PROFILE_TOTAL_PAGE", 
    "PROFILE_WINDOW", 
    "PROGRESSIVE_ITEMS_BROWSER_VIEW", 
    "PROMO_PREMIUM_IGR_WINDOW", 
    "QUESTS_CONTROL", 
    "QUESTS_SEASON_AWARDS_WINDOW", 
    "RANDOM_BATTLE_HUD", 
    "RANKED_BATTLE_PAGE", 
    "RECRUIT_PARAMS", 
    "REFERRAL_PROGRAM_WINDOW", 
    "RENTAL_VEHICLE_PREVIEW", 
    "REPORT_BUG", 
    "RESERVE_SELECT_POPOVER", 
    "RESOURCE_WELL_BROWSER_VIEW", 
    "RESOURCE_WELL_COMPLETED_PROGRESSION", 
    "RESOURCE_WELL_PROGRESSION", 
    "RESOURCE_WELL_VEHICLE_PREVIEW", 
    "RSS_NEWS_FEED", 
    "SERVERS_STATS", 
    "SETTINGS_WINDOW", 
    "SHOWCASE_STYLE_BUYING_PREVIEW", 
    "SIMPLE_DIALOG", 
    "SQUAD_TYPE_SELECT_POPOVER", 
    "STORAGE_BLUEPRINTS_FILTER_POPOVER", 
    "STORAGE_VEHICLES_FILTER_POPOVER", 
    "STORAGE_VEHICLE_SELECTOR_POPOVER", 
    "STORY_MODE_BATTLE_PAGE", 
    "STORY_MODE_BATTLE_RESULTS", 
    "STORY_MODE_INTRO_VIDEO_WINDOW", 
    "STORY_MODE_OUTRO_VIDEO_WINDOW", 
    "STORY_MODE_WEB_VIEW_TRANSPARENT", 
    "STRONGHOLD_ADS", 
    "STRONGHOLD_BATTLE_PAGE", 
    "STYLE_BUYING_PREVIEW", 
    "STYLE_PREVIEW", 
    "STYLE_PROGRESSION_PREVIEW", 
    "SWITCH_MODE_PANEL", 
    "SWITCH_PERIPHERY_WINDOW", 
    "SWITCH_PERIPHERY_WINDOW_MODAL", 
    "SYSTEM_MESSAGE_DIALOG", 
    "TANK_CAROUSEL_FILTER_POPOVER", 
    "TELECOM_RENTAL_VIEW", 
    "TEST_WINDOW", 
    "TICKER", 
    "TRADEIN_POPOVER", 
    "TRADE_IN_VEHICLE_PREVIEW", 
    "UI_LOGGER_TEST_DIALOG", 
    "UNBOUND_INJECT_WINDOW", 
    "USER_MISSIONS_HUB_CONTAINER", 
    "USE_FREEW_AWARD_SHEET_DIALOG", 
    "VEHICLES_FILTER_POPOVER", 
    "VEHICLE_BUY_WINDOW", 
    "VEHICLE_COMPARE", 
    "VEHICLE_COMPARE_MAIN_CONFIGURATOR", 
    "VEHICLE_HUB", 
    "VEHICLE_INFO_WINDOW", 
    "VEHICLE_PREVIEW", 
    "VEHICLE_RESTORE_WINDOW", 
    "VEHICLE_SELL_DIALOG", 
    "VEH_POST_PROGRESSION", 
    "VEH_POST_PROGRESSION_CMP", 
    "WEB_VIEW_TRANSPARENT", 
    "WIKI_VIEW", 
    "WINBACK_BATTLE_PAGE", 
    "WOT_PLUS_INFO_VIEW"
  ], 
  "bases": [
    "gui.Scaleform.framework.COMMON_VIEW_ALIAS"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Vehicles

### web.web_client_api.ui.vehicle.VehicleCompareWebApiMixin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "addVehicleToCompare", 
    "comparisonBasket", 
    "getVehicleComparisonBasket"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.ui.vehicle.VehicleCompareWebApiMixin.addVehicleToCompare

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.VehicleCompareWebApiMixin"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.ui.vehicle.VehicleCompareWebApiMixin.getVehicleComparisonBasket

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.VehicleCompareWebApiMixin"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.ui.vehicle.VehicleComparisonBasketWebApiMixin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "openVehicleComparisonBasket"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.ui.vehicle.VehicleComparisonBasketWebApiMixin.openVehicleComparisonBasket

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.VehicleComparisonBasketWebApiMixin"
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.ui.vehicle.VehicleOfferEntry

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

VehicleOfferEntry(id, eventType, rent, crew, name, label, left, buyPrice, bestOffer, buyParams, preferred)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "bestOffer", 
    "buyParams", 
    "buyPrice", 
    "crew", 
    "eventType", 
    "id", 
    "label", 
    "left", 
    "name", 
    "preferred", 
    "rent"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Events and Handlers, Store and Purchases

### web.web_client_api.ui.vehicle.VehicleOfferEntry._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.VehicleOfferEntry"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.ui.vehicle.VehicleOfferEntry._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new VehicleOfferEntry object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.VehicleOfferEntry"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.ui.vehicle.VehicleOfferEntry._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new VehicleOfferEntry object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.VehicleOfferEntry"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.ui.vehicle.VehicleOfferEntry.bestOffer

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 8

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.vehicle.VehicleOfferEntry"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.ui.vehicle.VehicleOfferEntry.buyParams

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 9

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.vehicle.VehicleOfferEntry"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.ui.vehicle.VehicleOfferEntry.buyPrice

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 7

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.vehicle.VehicleOfferEntry"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.ui.vehicle.VehicleOfferEntry.crew

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.vehicle.VehicleOfferEntry"
}

**Additional Topics:** Crew and Skills, Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.ui.vehicle.VehicleOfferEntry.eventType

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.vehicle.VehicleOfferEntry"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, Store and Purchases, Vehicles

### web.web_client_api.ui.vehicle.VehicleOfferEntry.id

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.vehicle.VehicleOfferEntry"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.ui.vehicle.VehicleOfferEntry.label

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.vehicle.VehicleOfferEntry"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.ui.vehicle.VehicleOfferEntry.left

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 6

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.vehicle.VehicleOfferEntry"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.ui.vehicle.VehicleOfferEntry.name

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.vehicle.VehicleOfferEntry"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.ui.vehicle.VehicleOfferEntry.preferred

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 10

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.vehicle.VehicleOfferEntry"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.ui.vehicle.VehicleOfferEntry.rent

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "web.web_client_api.ui.vehicle.VehicleOfferEntry"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases, Vehicles

### web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "_VehiclePreviewWebApiMixin__c11n", 
    "_VehiclePreviewWebApiMixin__getLocalEndTime", 
    "_VehiclePreviewWebApiMixin__getStyledVehicleCD", 
    "_VehiclePreviewWebApiMixin__getVehiclesForStylePreview", 
    "_VehiclePreviewWebApiMixin__getVehiclesIDs", 
    "_VehiclePreviewWebApiMixin__itemsCache", 
    "_VehiclePreviewWebApiMixin__setBackUrl", 
    "_VehiclePreviewWebApiMixin__showStylePreview", 
    "_VehiclePreviewWebApiMixin__validVehiclePreview", 
    "_VehiclePreviewWebApiMixin__validVehiclePreviewPack", 
    "_getVehiclePreviewReturnAlias", 
    "_getVehiclePreviewReturnCallback", 
    "_getVehicleStylePreviewCallback", 
    "_openVehicleStylePreview", 
    "openBPBitStylePreview", 
    "openMarathonRewardScreen", 
    "openMarathonVehiclePackPreview", 
    "openMarathonVehicleStylePreview", 
    "openShowcaseVehicleStylePreview", 
    "openVehicleCustomizationPreview", 
    "openVehicleListStylePreview", 
    "openVehicleOffersPreview", 
    "openVehiclePackPreview", 
    "openVehiclePreview", 
    "openVehicleStylePreview", 
    "openVehicleStylePreviewWithTabs"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin._VehiclePreviewWebApiMixin__getLocalEndTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (date)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Localization and Text

### web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin._VehiclePreviewWebApiMixin__getStyledVehicleCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, styleId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin._VehiclePreviewWebApiMixin__getVehiclesForStylePreview

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin._VehiclePreviewWebApiMixin__getVehiclesIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, items)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin._VehiclePreviewWebApiMixin__setBackUrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cmd, ctx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin._VehiclePreviewWebApiMixin__showStylePreview

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin._VehiclePreviewWebApiMixin__validVehiclePreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, intCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin._VehiclePreviewWebApiMixin__validVehiclePreviewPack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehiclesID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin._getVehiclePreviewReturnAlias

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cmd)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin._getVehiclePreviewReturnCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cmd)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin"
}

**Additional Topics:** Equipment and Consumables, Events and Handlers, User Interface, Hangar and Garage

### web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin._getVehicleStylePreviewCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, cmd)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, Events and Handlers, User Interface

### web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin._openVehicleStylePreview

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin.openBPBitStylePreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin.openMarathonRewardScreen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin"
}

**Additional Topics:** User Interface, Equipment and Consumables, Hangar and Garage, Progression and Economy

### web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin.openMarathonVehiclePackPreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin.openMarathonVehicleStylePreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin.openShowcaseVehicleStylePreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin.openVehicleCustomizationPreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin"
}

**Additional Topics:** Hangar and Garage, Vehicle Customization, Equipment and Consumables, User Interface

### web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin.openVehicleListStylePreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin.openVehicleOffersPreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Store and Purchases

### web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin.openVehiclePackPreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin.openVehiclePreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin.openVehicleStylePreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin.openVehicleStylePreviewWithTabs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### web.web_client_api.ui.vehicle._MarathonRewardScreen

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "marathon_prefix"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Vehicles

### web.web_client_api.ui.vehicle._ShowcaseVehicleStylePreviewSchema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "alternate_item", 
    "back_btn_descr", 
    "back_url", 
    "buy_params", 
    "discount_percent", 
    "end_date", 
    "level", 
    "obtaining_method", 
    "original_price", 
    "price", 
    "style_id", 
    "vehicle_cd"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### web.web_client_api.ui.vehicle._VehicleCustomizationPreviewSchema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "style_id"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Hangar and Garage

### web.web_client_api.ui.vehicle._VehicleMarathonStylePreviewSchema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "back_btn_descr", 
    "back_url", 
    "marathon_prefix", 
    "style_id", 
    "vehicle_cd"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### web.web_client_api.ui.vehicle._VehiclePreviewSchema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "back_url", 
    "hidden_blocks", 
    "items", 
    "vehicle_id"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Vehicles

### web.web_client_api.ui.vehicle._VehicleSchema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "vehicle_id"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.ui.vehicle._VehicleStylePreviewSchema

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_W2CSchemaMeta__methods", 
    "_W2CSchemaMeta__schema", 
    "alternate_item", 
    "back_btn_descr", 
    "back_url", 
    "buy_params", 
    "level", 
    "price", 
    "style_id", 
    "vehicle_cd"
  ], 
  "bases": [
    "web.web_client_api.W2CSchema"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Vehicles

### web.web_client_api.ui.vehicle._buyPriceValidator

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value, *_)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.ui.vehicle._equalsCompensations

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (itemA, itemB)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.ui.vehicle._getItemKey

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (item)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.ui.vehicle._isValidObtainingMethod

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obtainingMethod, _)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.ui.vehicle._logger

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

### web.web_client_api.ui.vehicle._parseBuyPrice

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (buyPrice)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.ui.vehicle._validateItemsCompensation

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (items)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Security and Validation, Vehicles

### web.web_client_api.ui.vehicle._validateItemsCompensationRequiredFields

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (items)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Security and Validation, Vehicles

### web.web_client_api.ui.vehicle._validatePrice

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Security and Validation, Vehicles

### web.web_client_api.ui.vehicle.basestring

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Type basestring cannot be instantiated; it is the base for str and unicode.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Localization and Text, Vehicles

### web.web_client_api.ui.vehicle.first

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.ui.vehicle.getDateTimeInLocal

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (timestamp)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.ui.vehicle.getDateTimeInUTC

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (timestamp)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.ui.vehicle.getLogger

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (name=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Logging and Diagnostics, Vehicles

### web.web_client_api.ui.vehicle.getTimeStructInLocal

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (timestamp)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.ui.vehicle.partial

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

partial(func, *args, **keywords) - new function with partial application
    of the given arguments and keywords.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "args", 
    "func", 
    "keywords"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** Equipment and Consumables, Vehicles

### web.web_client_api.ui.vehicle.showHangar

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Hangar and Garage, Vehicles

### web.web_client_api.ui.vehicle.showMarathonRewardScreen

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (marathonPrefix)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Progression and Economy, Vehicles

### web.web_client_api.ui.vehicle.showMissionsMarathon

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (marathonPrefix=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Missions and Objectives, Vehicles

### web.web_client_api.ui.vehicle.showStyleProgressionPreview

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehCD, style, descr, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Progression and Economy

### web.web_client_api.ui.vehicle.w2c

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Vehicles

## Relationships

- web.web_client_api.ui.vehicle.partial - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.ui.vehicle.OptionalBlocks - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- web.web_client_api.ui.vehicle - **IMPORTS** -> random (Runtime module namespace reference)
- web.web_client_api.ui.vehicle.CompensationType - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- web.web_client_api.ui.vehicle.Currency - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- web.web_client_api.ui.vehicle.Currency - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.Currency.currencyExternalName (Runtime class dictionary)
- web.web_client_api.ui.vehicle.Currency - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.Currency.currencyInternalName (Runtime class dictionary)
- web.web_client_api.ui.vehicle.Currency - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.Currency.convertExternal (Runtime class dictionary)
- web.web_client_api.ui.vehicle.VEHPREVIEW_CONSTANTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.ui.vehicle._MarathonRewardScreen - **INHERITS** -> web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.ui.vehicle.basestring - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.ui.vehicle.ClientSelectableCameraObject - **INHERITS** -> ClientSelectableObject.ClientSelectableObject (Runtime class __bases__)
- web.web_client_api.ui.vehicle.ClientSelectableCameraObject - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.ClientSelectableCameraObject.onDeselect (Runtime class dictionary)
- web.web_client_api.ui.vehicle.ClientSelectableCameraObject - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.ClientSelectableCameraObject.deselectAll (Runtime class dictionary)
- web.web_client_api.ui.vehicle.ClientSelectableCameraObject - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.ClientSelectableCameraObject.onMouseClick (Runtime class dictionary)
- web.web_client_api.ui.vehicle.ClientSelectableCameraObject - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.ClientSelectableCameraObject.switchCamera (Runtime class dictionary)
- web.web_client_api.ui.vehicle.ClientSelectableCameraObject - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.ClientSelectableCameraObject.onEnterWorld (Runtime class dictionary)
- web.web_client_api.ui.vehicle.ClientSelectableCameraObject - **DECLARES_PROPERTY** -> web.web_client_api.ui.vehicle.ClientSelectableCameraObject.state (Runtime property descriptor)
- web.web_client_api.ui.vehicle.ClientSelectableCameraObject - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.ClientSelectableCameraObject.onSelect (Runtime class dictionary)
- web.web_client_api.ui.vehicle.ClientSelectableCameraObject - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.ClientSelectableCameraObject.onLeaveWorld (Runtime class dictionary)
- web.web_client_api.ui.vehicle.ClientSelectableCameraObject - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.ClientSelectableCameraObject.setState (Runtime class dictionary)
- web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin.openVehicleOffersPreview (Runtime class dictionary)
- web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin.openVehicleListStylePreview (Runtime class dictionary)
- web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin.openVehiclePackPreview (Runtime class dictionary)
- web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin._VehiclePreviewWebApiMixin__setBackUrl (Runtime class dictionary)
- web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin._VehiclePreviewWebApiMixin__getLocalEndTime (Runtime class dictionary)
- web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin.openMarathonRewardScreen (Runtime class dictionary)
- web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin._VehiclePreviewWebApiMixin__validVehiclePreview (Runtime class dictionary)
- web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin._VehiclePreviewWebApiMixin__showStylePreview (Runtime class dictionary)
- web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin.openBPBitStylePreview (Runtime class dictionary)
- web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin._VehiclePreviewWebApiMixin__getVehiclesIDs (Runtime class dictionary)
- web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin._VehiclePreviewWebApiMixin__getStyledVehicleCD (Runtime class dictionary)
- web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin._getVehicleStylePreviewCallback (Runtime class dictionary)
- web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin._getVehiclePreviewReturnAlias (Runtime class dictionary)
- web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin._getVehiclePreviewReturnCallback (Runtime class dictionary)
- web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin._openVehicleStylePreview (Runtime class dictionary)
- web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin._VehiclePreviewWebApiMixin__getVehiclesForStylePreview (Runtime class dictionary)
- web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin.openMarathonVehicleStylePreview (Runtime class dictionary)
- web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin.openVehicleStylePreview (Runtime class dictionary)
- web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin._VehiclePreviewWebApiMixin__validVehiclePreviewPack (Runtime class dictionary)
- web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin.openShowcaseVehicleStylePreview (Runtime class dictionary)
- web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin.openVehicleCustomizationPreview (Runtime class dictionary)
- web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin.openVehiclePreview (Runtime class dictionary)
- web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin.openVehicleStylePreviewWithTabs (Runtime class dictionary)
- web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.VehiclePreviewWebApiMixin.openMarathonVehiclePackPreview (Runtime class dictionary)
- web.web_client_api.ui.vehicle._VehicleStylePreviewSchema - **INHERITS** -> web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.ui.vehicle.NotificationPriorityLevel - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.ui.vehicle.NotificationPriorityLevel - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.NotificationPriorityLevel.convertFromNC (Runtime class dictionary)
- web.web_client_api.ui.vehicle.VEHICLE_PREVIEW - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.ui.vehicle.VEHICLE_PREVIEW - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.VEHICLE_PREVIEW.getBackBtnLabel (Runtime class dictionary)
- web.web_client_api.ui.vehicle.VEHICLE_PREVIEW - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.VEHICLE_PREVIEW.getOfferLabel (Runtime class dictionary)
- web.web_client_api.ui.vehicle.VEHICLE_PREVIEW - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.VEHICLE_PREVIEW.getOfferName (Runtime class dictionary)
- web.web_client_api.ui.vehicle.CompensationSpec - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- web.web_client_api.ui.vehicle.CompensationSpec - **DECLARES_PROPERTY** -> web.web_client_api.ui.vehicle.CompensationSpec.count (Runtime property descriptor)
- web.web_client_api.ui.vehicle.CompensationSpec - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.CompensationSpec._make (Runtime class dictionary)
- web.web_client_api.ui.vehicle.CompensationSpec - **DECLARES_PROPERTY** -> web.web_client_api.ui.vehicle.CompensationSpec.value (Runtime property descriptor)
- web.web_client_api.ui.vehicle.CompensationSpec - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.CompensationSpec._replace (Runtime class dictionary)
- web.web_client_api.ui.vehicle.CompensationSpec - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.CompensationSpec._asdict (Runtime class dictionary)
- web.web_client_api.ui.vehicle.CompensationSpec - **DECLARES_PROPERTY** -> web.web_client_api.ui.vehicle.CompensationSpec.type (Runtime property descriptor)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController - **INHERITS** -> skeletons.gui.game_control.ISeasonProvider (Runtime class __bases__)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.isUnlockVehiclesInBattleEnabled (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getAbilitySlotsUnlockOrder (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getNotChosenRewardTokens (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getValidVehicleLevels (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getTooltipData (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getPlayerRanksInfo (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getMaxPlayerLevel (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getNextLevelXP (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getAbilityPointsForLevel (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getCurrentLevel (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.isMaxLevel (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getSelectedSkills (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.selectEpicBattle (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getReserveCategory (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getLevelForPoints (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getActiveSeason (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.changeEquippedSkills (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.isEnabled (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.isBattlePassDataEnabled (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getPerformanceGroup (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.replaceOfferByReward (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getCurrentSeasonID (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.showProgressionDuringSomeStates (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.increaseSkillLevel (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getStageLimit (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getSkillPoints (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getStoredEpicDiscount (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.storeCycle (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getCompareVisibleVehiclesList (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getSeasonTimeRange (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.replaceOfferByGift (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getReserveData (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getStats (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getSeasonData (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getGroupedSkills (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.setBattleTypeAsKnown (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getReserveTechName (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getCycleInfo (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getEpicSkills (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getAbilitySlotsOrder (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.hasVehiclesToRent (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getPlayerLevelInfo (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getPointsProgressForLevel (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.isDailyQuestsUnlocked (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getUnlockedAbilityIds (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getAllLevelRewards (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.isEpicPrbActive (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getBaseEpicCriteria (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getLevelProgress (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.isCurVehicleSuitable (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getSuitableForQueueVehicleLevels (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getSkillLevelRanks (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getRandomReservesBonusProbability (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.isReserveStack (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getAlertBlock (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getPlayerRanksWithBonusInfo (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getCycleOrdinalNumber (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getCurrentProgress (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getCurrentCycleInfo (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getPointsForLevel (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.isNeedToTakeReward (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getSkillLevels (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getMergedLevelRewards (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.isCurrentCycleActive (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getAllUnlockedSkillInfoBySkillId (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getNotChosenRewardCount (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.hasAnyOfferGiftToken (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController - **DECLARES_PROPERTY** -> web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.enableWelcomeScreen (Runtime property descriptor)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getDailyBattleQuests (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getLevelRewards (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getAllSkillsInformation (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.isRandomReservesModeEnabled (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getLevelsToUpgradeAllReserves (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getNumAbilitySlots (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.hasSuitableVehicles (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.isDailyQuestsRefreshAvailable (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IEpicBattleMetaGameController - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.IEpicBattleMetaGameController.getUnlockableInBattleVehLevels (Runtime class dictionary)
- web.web_client_api.ui.vehicle.VehicleOfferEntry - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- web.web_client_api.ui.vehicle.VehicleOfferEntry - **DECLARES_PROPERTY** -> web.web_client_api.ui.vehicle.VehicleOfferEntry.bestOffer (Runtime property descriptor)
- web.web_client_api.ui.vehicle.VehicleOfferEntry - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.VehicleOfferEntry._make (Runtime class dictionary)
- web.web_client_api.ui.vehicle.VehicleOfferEntry - **DECLARES_PROPERTY** -> web.web_client_api.ui.vehicle.VehicleOfferEntry.eventType (Runtime property descriptor)
- web.web_client_api.ui.vehicle.VehicleOfferEntry - **DECLARES_PROPERTY** -> web.web_client_api.ui.vehicle.VehicleOfferEntry.preferred (Runtime property descriptor)
- web.web_client_api.ui.vehicle.VehicleOfferEntry - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.VehicleOfferEntry._replace (Runtime class dictionary)
- web.web_client_api.ui.vehicle.VehicleOfferEntry - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.VehicleOfferEntry._asdict (Runtime class dictionary)
- web.web_client_api.ui.vehicle.VehicleOfferEntry - **DECLARES_PROPERTY** -> web.web_client_api.ui.vehicle.VehicleOfferEntry.rent (Runtime property descriptor)
- web.web_client_api.ui.vehicle.VehicleOfferEntry - **DECLARES_PROPERTY** -> web.web_client_api.ui.vehicle.VehicleOfferEntry.crew (Runtime property descriptor)
- web.web_client_api.ui.vehicle.VehicleOfferEntry - **DECLARES_PROPERTY** -> web.web_client_api.ui.vehicle.VehicleOfferEntry.buyParams (Runtime property descriptor)
- web.web_client_api.ui.vehicle.VehicleOfferEntry - **DECLARES_PROPERTY** -> web.web_client_api.ui.vehicle.VehicleOfferEntry.id (Runtime property descriptor)
- web.web_client_api.ui.vehicle.VehicleOfferEntry - **DECLARES_PROPERTY** -> web.web_client_api.ui.vehicle.VehicleOfferEntry.name (Runtime property descriptor)
- web.web_client_api.ui.vehicle.VehicleOfferEntry - **DECLARES_PROPERTY** -> web.web_client_api.ui.vehicle.VehicleOfferEntry.buyPrice (Runtime property descriptor)
- web.web_client_api.ui.vehicle.VehicleOfferEntry - **DECLARES_PROPERTY** -> web.web_client_api.ui.vehicle.VehicleOfferEntry.label (Runtime property descriptor)
- web.web_client_api.ui.vehicle.VehicleOfferEntry - **DECLARES_PROPERTY** -> web.web_client_api.ui.vehicle.VehicleOfferEntry.left (Runtime property descriptor)
- web.web_client_api.ui.vehicle.ICustomizationService - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.ui.vehicle.ICustomizationService - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.ICustomizationService.buyItems (Runtime class dictionary)
- web.web_client_api.ui.vehicle.ICustomizationService - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- web.web_client_api.ui.vehicle.ICustomizationService - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- web.web_client_api.ui.vehicle.ICustomizationService - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- web.web_client_api.ui.vehicle.ICustomizationService - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.ICustomizationService.setDOFenabled (Runtime class dictionary)
- web.web_client_api.ui.vehicle.ICustomizationService - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.ICustomizationService.fini (Runtime class dictionary)
- web.web_client_api.ui.vehicle.ICustomizationService - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- web.web_client_api.ui.vehicle.ICustomizationService - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.ICustomizationService.createCtx (Runtime class dictionary)
- web.web_client_api.ui.vehicle.ICustomizationService - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- web.web_client_api.ui.vehicle.ICustomizationService - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.ICustomizationService.destroyCtx (Runtime class dictionary)
- web.web_client_api.ui.vehicle.ICustomizationService - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.ICustomizationService.getCamouflages (Runtime class dictionary)
- web.web_client_api.ui.vehicle.ICustomizationService - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.ICustomizationService.resetHighlighting (Runtime class dictionary)
- web.web_client_api.ui.vehicle.ICustomizationService - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.ICustomizationService.closeCustomization (Runtime class dictionary)
- web.web_client_api.ui.vehicle.ICustomizationService - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- web.web_client_api.ui.vehicle.ICustomizationService - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.ICustomizationService.getStyles (Runtime class dictionary)
- web.web_client_api.ui.vehicle.ICustomizationService - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- web.web_client_api.ui.vehicle.ICustomizationService - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- web.web_client_api.ui.vehicle.ICustomizationService - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- web.web_client_api.ui.vehicle.ICustomizationService - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.ICustomizationService.init (Runtime class dictionary)
- web.web_client_api.ui.vehicle.ICustomizationService - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- web.web_client_api.ui.vehicle.ICustomizationService - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.ICustomizationService.showCustomization (Runtime class dictionary)
- web.web_client_api.ui.vehicle.ICustomizationService - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.ICustomizationService.getPaints (Runtime class dictionary)
- web.web_client_api.ui.vehicle.ICustomizationService - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- web.web_client_api.ui.vehicle.ICustomizationService - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- web.web_client_api.ui.vehicle.ICustomizationService - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.ICustomizationService.selectRegions (Runtime class dictionary)
- web.web_client_api.ui.vehicle.ICustomizationService - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- web.web_client_api.ui.vehicle.ICustomizationService - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.ICustomizationService.getItems (Runtime class dictionary)
- web.web_client_api.ui.vehicle.ICustomizationService - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- web.web_client_api.ui.vehicle.ICustomizationService - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.ICustomizationService.stopHighlighter (Runtime class dictionary)
- web.web_client_api.ui.vehicle.ICustomizationService - **DECLARES_PROPERTY** -> web.web_client_api.ui.vehicle.ICustomizationService.isOver3dScene (Runtime property descriptor)
- web.web_client_api.ui.vehicle.ICustomizationService - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.ICustomizationService.getHightlighter (Runtime class dictionary)
- web.web_client_api.ui.vehicle.ICustomizationService - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- web.web_client_api.ui.vehicle.ICustomizationService - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.ICustomizationService.getAnchorParams (Runtime class dictionary)
- web.web_client_api.ui.vehicle.ICustomizationService - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- web.web_client_api.ui.vehicle.ICustomizationService - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- web.web_client_api.ui.vehicle.ICustomizationService - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.ICustomizationService.startHighlighter (Runtime class dictionary)
- web.web_client_api.ui.vehicle.ICustomizationService - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.ICustomizationService.getSelectionMode (Runtime class dictionary)
- web.web_client_api.ui.vehicle.ICustomizationService - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.ICustomizationService.setDOFparams (Runtime class dictionary)
- web.web_client_api.ui.vehicle.ICustomizationService - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- web.web_client_api.ui.vehicle.ICustomizationService - **DECLARES_PROPERTY** -> web.web_client_api.ui.vehicle.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- web.web_client_api.ui.vehicle.ICustomizationService - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.ICustomizationService.getItemByID (Runtime class dictionary)
- web.web_client_api.ui.vehicle.ICustomizationService - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.ICustomizationService.isRegionSelected (Runtime class dictionary)
- web.web_client_api.ui.vehicle.ICustomizationService - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- web.web_client_api.ui.vehicle.ICustomizationService - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- web.web_client_api.ui.vehicle.ICustomizationService - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.ICustomizationService.getCtx (Runtime class dictionary)
- web.web_client_api.ui.vehicle.ICustomizationService - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- web.web_client_api.ui.vehicle.ICustomizationService - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.ICustomizationService.highlightRegions (Runtime class dictionary)
- web.web_client_api.ui.vehicle.ICustomizationService - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.ICustomizationService.getItemByCD (Runtime class dictionary)
- web.web_client_api.ui.vehicle.ICustomizationService - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.ICustomizationService.sellItem (Runtime class dictionary)
- web.web_client_api.ui.vehicle._VehicleSchema - **INHERITS** -> web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.ui.vehicle - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- web.web_client_api.ui.vehicle._ShowcaseVehicleStylePreviewSchema - **INHERITS** -> web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.ui.vehicle.IVehicleComparisonBasket - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- web.web_client_api.ui.vehicle.IVehicleComparisonBasket - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.IVehicleComparisonBasket.cloneVehicle (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IVehicleComparisonBasket - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.IVehicleComparisonBasket.getVehicleAt (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IVehicleComparisonBasket - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.IVehicleComparisonBasket.addVehicles (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IVehicleComparisonBasket - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.IVehicleComparisonBasket.removeAllVehicles (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IVehicleComparisonBasket - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.IVehicleComparisonBasket.revertVehicleByIdx (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IVehicleComparisonBasket - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.IVehicleComparisonBasket.getVehiclesCDs (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IVehicleComparisonBasket - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.IVehicleComparisonBasket.isReadyToAdd (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IVehicleComparisonBasket - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.IVehicleComparisonBasket.removeVehicleByIdx (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IVehicleComparisonBasket - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.IVehicleComparisonBasket.applyNewParameters (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IVehicleComparisonBasket - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.IVehicleComparisonBasket.isEnabled (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IVehicleComparisonBasket - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.IVehicleComparisonBasket.getVehiclesCount (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IVehicleComparisonBasket - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.IVehicleComparisonBasket.addVehicle (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IVehicleComparisonBasket - **DECLARES_PROPERTY** -> web.web_client_api.ui.vehicle.IVehicleComparisonBasket.isLocked (Runtime property descriptor)
- web.web_client_api.ui.vehicle.IVehicleComparisonBasket - **DECLARES_PROPERTY** -> web.web_client_api.ui.vehicle.IVehicleComparisonBasket.maxVehiclesToCompare (Runtime property descriptor)
- web.web_client_api.ui.vehicle.IVehicleComparisonBasket - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.IVehicleComparisonBasket.isFull (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IVehicleComparisonBasket - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.IVehicleComparisonBasket.getVehiclesPropertiesIter (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IVehicleComparisonBasket - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.IVehicleComparisonBasket.isAvailable (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IVehicleComparisonBasket - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.IVehicleComparisonBasket.writeCache (Runtime class dictionary)
- web.web_client_api.ui.vehicle.VIEW_ALIAS - **INHERITS** -> gui.Scaleform.framework.COMMON_VIEW_ALIAS (Runtime class __bases__)
- web.web_client_api.ui.vehicle._VehicleMarathonStylePreviewSchema - **INHERITS** -> web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.ui.vehicle.VehicleCompareWebApiMixin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.ui.vehicle.VehicleCompareWebApiMixin - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.VehicleCompareWebApiMixin.addVehicleToCompare (Runtime class dictionary)
- web.web_client_api.ui.vehicle.VehicleCompareWebApiMixin - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.VehicleCompareWebApiMixin.getVehicleComparisonBasket (Runtime class dictionary)
- web.web_client_api.ui.vehicle.ItemPackTypeGroup - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- web.web_client_api.ui.vehicle._VehicleCustomizationPreviewSchema - **INHERITS** -> web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.ui.vehicle._VehiclePreviewSchema - **INHERITS** -> web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.ui.vehicle.VehicleComparisonBasketWebApiMixin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.ui.vehicle.VehicleComparisonBasketWebApiMixin - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.VehicleComparisonBasketWebApiMixin.openVehicleComparisonBasket (Runtime class dictionary)
- web.web_client_api.ui.vehicle.AccountSettings - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.ui.vehicle.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.AccountSettings.getNotifications (Runtime class dictionary)
- web.web_client_api.ui.vehicle.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.AccountSettings.getFilterDefault (Runtime class dictionary)
- web.web_client_api.ui.vehicle.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.AccountSettings.setManualData (Runtime class dictionary)
- web.web_client_api.ui.vehicle.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.AccountSettings.getNotificationDefault (Runtime class dictionary)
- web.web_client_api.ui.vehicle.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.AccountSettings.getBattleMattersSetting (Runtime class dictionary)
- web.web_client_api.ui.vehicle.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.AccountSettings.setUIFlag (Runtime class dictionary)
- web.web_client_api.ui.vehicle.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.AccountSettings.getFilterDefaults (Runtime class dictionary)
- web.web_client_api.ui.vehicle.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.AccountSettings._getValue (Runtime class dictionary)
- web.web_client_api.ui.vehicle.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.AccountSettings.overrideDefaultSettings (Runtime class dictionary)
- web.web_client_api.ui.vehicle.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.AccountSettings.completeVersionedRules (Runtime class dictionary)
- web.web_client_api.ui.vehicle.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.AccountSettings.setCounters (Runtime class dictionary)
- web.web_client_api.ui.vehicle.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.AccountSettings.getFavorites (Runtime class dictionary)
- web.web_client_api.ui.vehicle.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.AccountSettings._AccountSettings__setSessionSettings (Runtime class dictionary)
- web.web_client_api.ui.vehicle.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.AccountSettings.updateNewSettingsCounter (Runtime class dictionary)
- web.web_client_api.ui.vehicle.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.AccountSettings.clearCache (Runtime class dictionary)
- web.web_client_api.ui.vehicle.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.AccountSettings.getCounters (Runtime class dictionary)
- web.web_client_api.ui.vehicle.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.AccountSettings.setManualUnreadPages (Runtime class dictionary)
- web.web_client_api.ui.vehicle.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.AccountSettings._AccountSettings__checkUserKeyBinding (Runtime class dictionary)
- web.web_client_api.ui.vehicle.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.AccountSettings.setNotifications (Runtime class dictionary)
- web.web_client_api.ui.vehicle.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.AccountSettings._readSection (Runtime class dictionary)
- web.web_client_api.ui.vehicle.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.AccountSettings.getNewbieHints (Runtime class dictionary)
- web.web_client_api.ui.vehicle.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.AccountSettings.setNewbieHints (Runtime class dictionary)
- web.web_client_api.ui.vehicle.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.AccountSettings._readUserSection (Runtime class dictionary)
- web.web_client_api.ui.vehicle.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.AccountSettings.isCleanPC (Runtime class dictionary)
- web.web_client_api.ui.vehicle.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.AccountSettings.checkAndResetFireKeyIfInUse (Runtime class dictionary)
- web.web_client_api.ui.vehicle.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.AccountSettings.getBattleHints (Runtime class dictionary)
- web.web_client_api.ui.vehicle.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.AccountSettings.clearVehicleViewedModules (Runtime class dictionary)
- web.web_client_api.ui.vehicle.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.AccountSettings.getUIFlag (Runtime class dictionary)
- web.web_client_api.ui.vehicle.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.AccountSettings.getFilter (Runtime class dictionary)
- web.web_client_api.ui.vehicle.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.AccountSettings.setSettings (Runtime class dictionary)
- web.web_client_api.ui.vehicle.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.AccountSettings.getSessionSettings (Runtime class dictionary)
- web.web_client_api.ui.vehicle.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.AccountSettings.removeOldCommandAndReuseFireKey (Runtime class dictionary)
- web.web_client_api.ui.vehicle.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.AccountSettings.rebindKey (Runtime class dictionary)
- web.web_client_api.ui.vehicle.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.AccountSettings.convert (Runtime class dictionary)
- web.web_client_api.ui.vehicle.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.AccountSettings._AccountSettings__getSessionSettings (Runtime class dictionary)
- web.web_client_api.ui.vehicle.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.AccountSettings.getSettings (Runtime class dictionary)
- web.web_client_api.ui.vehicle.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.AccountSettings.setFavorites (Runtime class dictionary)
- web.web_client_api.ui.vehicle.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.AccountSettings.getSessionSettingsDefault (Runtime class dictionary)
- web.web_client_api.ui.vehicle.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.AccountSettings.getCompletedVersionedRules (Runtime class dictionary)
- web.web_client_api.ui.vehicle.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.AccountSettings.getSettingsDefault (Runtime class dictionary)
- web.web_client_api.ui.vehicle.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.AccountSettings.setBattleHints (Runtime class dictionary)
- web.web_client_api.ui.vehicle.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.AccountSettings.isVersionedRuleCompleted (Runtime class dictionary)
- web.web_client_api.ui.vehicle.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.AccountSettings.getManualUnreadPages (Runtime class dictionary)
- web.web_client_api.ui.vehicle.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.AccountSettings.setFilter (Runtime class dictionary)
- web.web_client_api.ui.vehicle.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.AccountSettings.invalidateNewSettingsCounter (Runtime class dictionary)
- web.web_client_api.ui.vehicle.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.AccountSettings._AccountSettings__getPlayerName (Runtime class dictionary)
- web.web_client_api.ui.vehicle.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.AccountSettings.getManualData (Runtime class dictionary)
- web.web_client_api.ui.vehicle.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.AccountSettings._AccountSettings__getUserSessionSettings (Runtime class dictionary)
- web.web_client_api.ui.vehicle.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.AccountSettings._setValue (Runtime class dictionary)
- web.web_client_api.ui.vehicle.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.AccountSettings.getVehicleViewedModules (Runtime class dictionary)
- web.web_client_api.ui.vehicle.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.AccountSettings.onSettingsChanging (Runtime class dictionary)
- web.web_client_api.ui.vehicle.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.AccountSettings.clearVersionedRules (Runtime class dictionary)
- web.web_client_api.ui.vehicle.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.AccountSettings.setBattleMattersSetting (Runtime class dictionary)
- web.web_client_api.ui.vehicle.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.AccountSettings.clearKeyAndSetNewCommand (Runtime class dictionary)
- web.web_client_api.ui.vehicle.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.AccountSettings.setVehicleViewedModules (Runtime class dictionary)
- web.web_client_api.ui.vehicle.AccountSettings - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.AccountSettings.setSessionSettings (Runtime class dictionary)
- web.web_client_api.ui.vehicle.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- web.web_client_api.ui.vehicle.REQ_CRITERIA - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.ui.vehicle.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.REQ_CRITERIA.TYPE_CRITERIA (Runtime class dictionary)
- web.web_client_api.ui.vehicle.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.REQ_CRITERIA.CREW_ITEM (Runtime class dictionary)
- web.web_client_api.ui.vehicle.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.REQ_CRITERIA.EQUIPMENT (Runtime class dictionary)
- web.web_client_api.ui.vehicle.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.REQ_CRITERIA.MENTORING_LICENSE (Runtime class dictionary)
- web.web_client_api.ui.vehicle.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.REQ_CRITERIA.EMPTY (Runtime class dictionary)
- web.web_client_api.ui.vehicle.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.REQ_CRITERIA.ARTEFACT (Runtime class dictionary)
- web.web_client_api.ui.vehicle.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.REQ_CRITERIA.INVENTORY_OR_UNLOCKED (Runtime class dictionary)
- web.web_client_api.ui.vehicle.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.REQ_CRITERIA.NONE (Runtime class dictionary)
- web.web_client_api.ui.vehicle.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.REQ_CRITERIA.SHELL (Runtime class dictionary)
- web.web_client_api.ui.vehicle.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.REQ_CRITERIA.UNLOCKED (Runtime class dictionary)
- web.web_client_api.ui.vehicle.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.REQ_CRITERIA.BATTLE_BOOSTER (Runtime class dictionary)
- web.web_client_api.ui.vehicle.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.REQ_CRITERIA.ITEM_TYPES_NAMES (Runtime class dictionary)
- web.web_client_api.ui.vehicle.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.REQ_CRITERIA.CUSTOM (Runtime class dictionary)
- web.web_client_api.ui.vehicle.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.REQ_CRITERIA.SECRET (Runtime class dictionary)
- web.web_client_api.ui.vehicle.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.REQ_CRITERIA.DISCLOSABLE (Runtime class dictionary)
- web.web_client_api.ui.vehicle.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.REQ_CRITERIA.CUSTOMIZATION (Runtime class dictionary)
- web.web_client_api.ui.vehicle.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.REQ_CRITERIA.RECERTIFICATION_FORM (Runtime class dictionary)
- web.web_client_api.ui.vehicle.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.REQ_CRITERIA.DISCOUNT_SELL (Runtime class dictionary)
- web.web_client_api.ui.vehicle.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.REQ_CRITERIA.COLLECTIBLE (Runtime class dictionary)
- web.web_client_api.ui.vehicle.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.REQ_CRITERIA.IN_CD_LIST (Runtime class dictionary)
- web.web_client_api.ui.vehicle.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.REQ_CRITERIA.RECRUIT (Runtime class dictionary)
- web.web_client_api.ui.vehicle.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.REQ_CRITERIA.NATIONS (Runtime class dictionary)
- web.web_client_api.ui.vehicle.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.REQ_CRITERIA.IN_OWNERSHIP (Runtime class dictionary)
- web.web_client_api.ui.vehicle.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.REQ_CRITERIA.INVENTORY (Runtime class dictionary)
- web.web_client_api.ui.vehicle.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.REQ_CRITERIA.REMOVABLE (Runtime class dictionary)
- web.web_client_api.ui.vehicle.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.REQ_CRITERIA.VEHICLE (Runtime class dictionary)
- web.web_client_api.ui.vehicle.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.REQ_CRITERIA.DISCOUNT_BUY (Runtime class dictionary)
- web.web_client_api.ui.vehicle.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.REQ_CRITERIA.TANKMAN (Runtime class dictionary)
- web.web_client_api.ui.vehicle.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.REQ_CRITERIA.BADGE (Runtime class dictionary)
- web.web_client_api.ui.vehicle.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.REQ_CRITERIA.HIDDEN (Runtime class dictionary)
- web.web_client_api.ui.vehicle.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.REQ_CRITERIA.ALL (Runtime class dictionary)
- web.web_client_api.ui.vehicle.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.REQ_CRITERIA.INNATION_IDS (Runtime class dictionary)
- web.web_client_api.ui.vehicle.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.REQ_CRITERIA.ITEM_TYPES (Runtime class dictionary)
- web.web_client_api.ui.vehicle.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.REQ_CRITERIA.OPTIONAL_DEVICE (Runtime class dictionary)
- web.web_client_api.ui.vehicle.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.REQ_CRITERIA.CREW_SKINS (Runtime class dictionary)
- web.web_client_api.ui.vehicle.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.REQ_CRITERIA.DEMOUNT_KIT (Runtime class dictionary)
- web.web_client_api.ui.vehicle.REQ_CRITERIA - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.REQ_CRITERIA.BOOSTER (Runtime class dictionary)
- web.web_client_api.ui.vehicle._VehicleListStylePreviewSchema - **INHERITS** -> web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.ui.vehicle.VehicleSellWebApiMixin - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.ui.vehicle.VehicleSellWebApiMixin - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.VehicleSellWebApiMixin.vehicleSellDialog (Runtime class dictionary)
- web.web_client_api.ui.vehicle.CustomizationModes - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.ui.vehicle.Field - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.ui.vehicle.Field - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.Field.hasType (Runtime class dictionary)
- web.web_client_api.ui.vehicle.Field - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.Field.hasValidator (Runtime class dictionary)
- web.web_client_api.ui.vehicle.TabID - **INHERITS** -> enum.IntEnum (Runtime class __bases__)
- web.web_client_api.ui.vehicle.TabID - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.TabID._member_type_ (Runtime class dictionary)
- web.web_client_api.ui.vehicle - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- web.web_client_api.ui.vehicle - **IMPORTS** -> gui.shared.event_dispatcher (Runtime module namespace reference)
- web.web_client_api.ui.vehicle - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- web.web_client_api.ui.vehicle - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- web.web_client_api.ui.vehicle.ItemPackEntry - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- web.web_client_api.ui.vehicle.ItemPackEntry - **DECLARES_PROPERTY** -> web.web_client_api.ui.vehicle.ItemPackEntry.description (Runtime property descriptor)
- web.web_client_api.ui.vehicle.ItemPackEntry - **DECLARES_PROPERTY** -> web.web_client_api.ui.vehicle.ItemPackEntry.extra (Runtime property descriptor)
- web.web_client_api.ui.vehicle.ItemPackEntry - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.ItemPackEntry._make (Runtime class dictionary)
- web.web_client_api.ui.vehicle.ItemPackEntry - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.ItemPackEntry._replace (Runtime class dictionary)
- web.web_client_api.ui.vehicle.ItemPackEntry - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.ItemPackEntry._asdict (Runtime class dictionary)
- web.web_client_api.ui.vehicle.ItemPackEntry - **DECLARES_PROPERTY** -> web.web_client_api.ui.vehicle.ItemPackEntry.id (Runtime property descriptor)
- web.web_client_api.ui.vehicle.ItemPackEntry - **DECLARES_PROPERTY** -> web.web_client_api.ui.vehicle.ItemPackEntry.count (Runtime property descriptor)
- web.web_client_api.ui.vehicle.ItemPackEntry - **DECLARES_PROPERTY** -> web.web_client_api.ui.vehicle.ItemPackEntry.title (Runtime property descriptor)
- web.web_client_api.ui.vehicle.ItemPackEntry - **DECLARES_PROPERTY** -> web.web_client_api.ui.vehicle.ItemPackEntry.iconSource (Runtime property descriptor)
- web.web_client_api.ui.vehicle.ItemPackEntry - **DECLARES_PROPERTY** -> web.web_client_api.ui.vehicle.ItemPackEntry.compensation (Runtime property descriptor)
- web.web_client_api.ui.vehicle.ItemPackEntry - **DECLARES_PROPERTY** -> web.web_client_api.ui.vehicle.ItemPackEntry.type (Runtime property descriptor)
- web.web_client_api.ui.vehicle.ItemPackEntry - **DECLARES_PROPERTY** -> web.web_client_api.ui.vehicle.ItemPackEntry.groupID (Runtime property descriptor)
- web.web_client_api.ui.vehicle._VehicleOfferEntry - **INHERITS** -> web.web_client_api.common.VehicleOfferEntry (Runtime class __bases__)
- web.web_client_api.ui.vehicle._VehicleOfferEntry - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle._VehicleOfferEntry.replace (Runtime class dictionary)
- web.web_client_api.ui.vehicle._VehicleOffersPreviewSchema - **INHERITS** -> web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.ui.vehicle.ItemPackType - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- web.web_client_api.ui.vehicle._VehiclePackPreviewSchema - **INHERITS** -> web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.ui.vehicle._MarathonVehiclePackPreviewSchema - **INHERITS** -> web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.ui.vehicle.W2CSchema - **INHERITS** -> web.web_client_api.Schema (Runtime class __bases__)
- web.web_client_api.ui.vehicle.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- web.web_client_api.ui.vehicle.IItemsCache - **DECLARES_PROPERTY** -> web.web_client_api.ui.vehicle.IItemsCache.waitForSync (Runtime property descriptor)
- web.web_client_api.ui.vehicle.IItemsCache - **DECLARES_PROPERTY** -> web.web_client_api.ui.vehicle.IItemsCache.items (Runtime property descriptor)
- web.web_client_api.ui.vehicle.IItemsCache - **DECLARES_PROPERTY** -> web.web_client_api.ui.vehicle.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- web.web_client_api.ui.vehicle.IItemsCache - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.IItemsCache.update (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IItemsCache - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.IItemsCache.fini (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IItemsCache - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.IItemsCache.init (Runtime class dictionary)
- web.web_client_api.ui.vehicle.IItemsCache - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.IItemsCache.onDisconnected (Runtime class dictionary)
- web.web_client_api.ui.vehicle._VehicleStylePreviewWithTabsSchema - **INHERITS** -> web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.ui.vehicle.SoftException - **INHERITS** -> exceptions.Exception (Runtime class __bases__)
- web.web_client_api.ui.vehicle._ItemPackEntry - **INHERITS** -> web.web_client_api.common.ItemPackEntry (Runtime class __bases__)
- web.web_client_api.ui.vehicle._ItemPackEntry - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle._ItemPackEntry.replace (Runtime class dictionary)
- web.web_client_api.ui.vehicle.Money - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.ui.vehicle.Money - **DECLARES_PROPERTY** -> web.web_client_api.ui.vehicle.Money.gold (Runtime property descriptor)
- web.web_client_api.ui.vehicle.Money - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.Money.getShortage (Runtime class dictionary)
- web.web_client_api.ui.vehicle.Money - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.Money.replace (Runtime class dictionary)
- web.web_client_api.ui.vehicle.Money - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.Money._setValue (Runtime class dictionary)
- web.web_client_api.ui.vehicle.Money - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.Money.apply (Runtime class dictionary)
- web.web_client_api.ui.vehicle.Money - **DECLARES_PROPERTY** -> web.web_client_api.ui.vehicle.Money.eventCoin (Runtime property descriptor)
- web.web_client_api.ui.vehicle.Money - **DECLARES_PROPERTY** -> web.web_client_api.ui.vehicle.Money.equipCoin (Runtime property descriptor)
- web.web_client_api.ui.vehicle.Money - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.Money.iterallitems (Runtime class dictionary)
- web.web_client_api.ui.vehicle.Money - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.Money.getNegative (Runtime class dictionary)
- web.web_client_api.ui.vehicle.Money - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.Money.toMoneyTuple (Runtime class dictionary)
- web.web_client_api.ui.vehicle.Money - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.Money.hasMoney (Runtime class dictionary)
- web.web_client_api.ui.vehicle.Money - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.Money.get (Runtime class dictionary)
- web.web_client_api.ui.vehicle.Money - **DECLARES_PROPERTY** -> web.web_client_api.ui.vehicle.Money.bpcoin (Runtime property descriptor)
- web.web_client_api.ui.vehicle.Money - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.Money.replaceAll (Runtime class dictionary)
- web.web_client_api.ui.vehicle.Money - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.Money.iteritems (Runtime class dictionary)
- web.web_client_api.ui.vehicle.Money - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.Money.copy (Runtime class dictionary)
- web.web_client_api.ui.vehicle.Money - **DECLARES_PROPERTY** -> web.web_client_api.ui.vehicle.Money.crystal (Runtime property descriptor)
- web.web_client_api.ui.vehicle.Money - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.Money._Money__getCurrenciesIterator (Runtime class dictionary)
- web.web_client_api.ui.vehicle.Money - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.Money.getPositive (Runtime class dictionary)
- web.web_client_api.ui.vehicle.Money - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.Money.toAbs (Runtime class dictionary)
- web.web_client_api.ui.vehicle.Money - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.Money.getCurrency (Runtime class dictionary)
- web.web_client_api.ui.vehicle.Money - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.Money.isDefined (Runtime class dictionary)
- web.web_client_api.ui.vehicle.Money - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.Money.makeFromMoneyTuple (Runtime class dictionary)
- web.web_client_api.ui.vehicle.Money - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.Money.makeMoney (Runtime class dictionary)
- web.web_client_api.ui.vehicle.Money - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.Money.isCompound (Runtime class dictionary)
- web.web_client_api.ui.vehicle.Money - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.Money.extractMoneyDict (Runtime class dictionary)
- web.web_client_api.ui.vehicle.Money - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.Money._Money__convert (Runtime class dictionary)
- web.web_client_api.ui.vehicle.Money - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.Money.isSet (Runtime class dictionary)
- web.web_client_api.ui.vehicle.Money - **DECLARES_PROPERTY** -> web.web_client_api.ui.vehicle.Money.currencies (Runtime property descriptor)
- web.web_client_api.ui.vehicle.Money - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.Money.exchange (Runtime class dictionary)
- web.web_client_api.ui.vehicle.Money - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.Money.makeFrom (Runtime class dictionary)
- web.web_client_api.ui.vehicle.Money - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.Money.isCurrencyDefined (Runtime class dictionary)
- web.web_client_api.ui.vehicle.Money - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.Money._copy (Runtime class dictionary)
- web.web_client_api.ui.vehicle.Money - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.Money.toNonNegative (Runtime class dictionary)
- web.web_client_api.ui.vehicle.Money - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.Money.toDictsList (Runtime class dictionary)
- web.web_client_api.ui.vehicle.Money - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.Money.toSignDict (Runtime class dictionary)
- web.web_client_api.ui.vehicle.Money - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.Money.getSetCurrencies (Runtime class dictionary)
- web.web_client_api.ui.vehicle.Money - **DECLARES_PROPERTY** -> web.web_client_api.ui.vehicle.Money.credits (Runtime property descriptor)
- web.web_client_api.ui.vehicle.Money - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.Money.items (Runtime class dictionary)
- web.web_client_api.ui.vehicle.Money - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.Money.toDict (Runtime class dictionary)
- web.web_client_api.ui.vehicle.Money - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.Money.getSignValue (Runtime class dictionary)
- web.web_client_api.ui.vehicle - **IMPORTS** -> items.vehicles (Runtime module namespace reference)
- web.web_client_api.ui.vehicle._ItemPackValidationError - **INHERITS** -> soft_exception.SoftException (Runtime class __bases__)
- web.web_client_api.ui.vehicle._BPBitStylePreviewSchema - **INHERITS** -> web.web_client_api.W2CSchema (Runtime class __bases__)
- web.web_client_api.ui.vehicle - **EXPOSES_RUNTIME_INSTANCE** -> items.ITEM_TYPES (Instance found in module global namespace)
- web.web_client_api.ui.vehicle.ObtainingMethods - **INHERITS** -> gui.Scaleform.daapi.view.lobby.vehicle_preview.preview_bottom_panel_constants._Enum (Runtime class __bases__)
- web.web_client_api.ui.vehicle.ObtainingMethods - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.ObtainingMethods._member_type_ (Runtime class dictionary)
- web.web_client_api.ui.vehicle.groupby - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- web.web_client_api.ui.vehicle.groupby - **DECLARES_METHOD** -> web.web_client_api.ui.vehicle.groupby.next (Runtime class dictionary)
- web.web_client_api.ui.vehicle - **IMPORTS** -> gui.SystemMessages (Runtime module namespace reference)