# uilogging.shop.loggers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Logging and Diagnostics
- **Identifier:** REPL://module/uilogging.shop.loggers
- **Objects:** 59
- **Updated:** 2026-12-02 11:23:16

## Objects

### uilogging.shop.loggers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/uilogging/shop/loggers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "FEATURE", 
    "MetricsLogger", 
    "Set", 
    "ShopBundleVehiclePreviewFlowLogger", 
    "ShopBundleVehiclePreviewMetricsLogger", 
    "ShopBuyVehicleMetricsLogger", 
    "ShopCloseItemStates", 
    "ShopLogActions", 
    "ShopLogButtons", 
    "ShopLogItemStates", 
    "ShopLogKeys", 
    "ShopMetricsLogger", 
    "ShopPreviewFlowLogger", 
    "ShopPreviewMetricsLogger", 
    "ShopVehiclePreviewFlowLogger", 
    "ShopVehiclePreviewMetricsLogger", 
    "ShopVehicleStylePreviewFlowLogger", 
    "ShopVehicleStylePreviewMetricsLogger", 
    "TYPE_CHECKING", 
    "_logger", 
    "absolute_import", 
    "base64UrlDecode", 
    "getPreviewUILoggers", 
    "getProductCodeForPreviewLog", 
    "json", 
    "logging", 
    "noexcept"
  ]
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### uilogging.shop.loggers.FEATURE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

shop

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### uilogging.shop.loggers.MetricsLogger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "log", 
    "logOnce", 
    "stopAction"
  ], 
  "bases": [
    "uilogging.base.logger._BaseLogger"
  ]
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Store and Purchases

### uilogging.shop.loggers.MetricsLogger.log

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.shop.loggers.MetricsLogger"
}

### uilogging.shop.loggers.MetricsLogger.logOnce

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.shop.loggers.MetricsLogger"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Store and Purchases

### uilogging.shop.loggers.MetricsLogger.stopAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.shop.loggers.MetricsLogger"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Store and Purchases

### uilogging.shop.loggers.Set

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "_abc_cache", 
    "_abc_generic_negative_cache", 
    "_abc_generic_negative_cache_version", 
    "_abc_registry", 
    "_gorg"
  ], 
  "bases": [
    "__builtin__.set", 
    "typing.MutableSet"
  ]
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### uilogging.shop.loggers.Set._gorg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.shop.loggers.Set"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### uilogging.shop.loggers.ShopBundleVehiclePreviewFlowLogger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "logOpenPreview"
  ], 
  "bases": [
    "uilogging.shop.base_loggers.ShopPreviewFlowLogger"
  ]
}

**Additional Topics:** Store and Purchases, Equipment and Consumables, User Interface, Hangar and Garage

### uilogging.shop.loggers.ShopBundleVehiclePreviewFlowLogger.logOpenPreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.shop.loggers.ShopBundleVehiclePreviewFlowLogger"
}

**Additional Topics:** Store and Purchases, Equipment and Consumables, User Interface, Hangar and Garage

### uilogging.shop.loggers.ShopBundleVehiclePreviewMetricsLogger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "_uniqueItemCode", 
    "logBundlePurchased", 
    "logOpenPurchaseConfirmation", 
    "logPurchaseConfirmationClosed", 
    "onViewClosed", 
    "onViewOpen"
  ], 
  "bases": [
    "uilogging.shop.base_loggers.ShopPreviewMetricsLogger"
  ]
}

**Additional Topics:** Store and Purchases, Statistics and Analytics, Equipment and Consumables, User Interface

### uilogging.shop.loggers.ShopBundleVehiclePreviewMetricsLogger.logBundlePurchased

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.shop.loggers.ShopBundleVehiclePreviewMetricsLogger"
}

**Additional Topics:** Store and Purchases

### uilogging.shop.loggers.ShopBundleVehiclePreviewMetricsLogger.logOpenPurchaseConfirmation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.shop.loggers.ShopBundleVehiclePreviewMetricsLogger"
}

**Additional Topics:** Store and Purchases

### uilogging.shop.loggers.ShopBundleVehiclePreviewMetricsLogger.logPurchaseConfirmationClosed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.shop.loggers.ShopBundleVehiclePreviewMetricsLogger"
}

**Additional Topics:** Store and Purchases

### uilogging.shop.loggers.ShopBundleVehiclePreviewMetricsLogger.onViewClosed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.shop.loggers.ShopBundleVehiclePreviewMetricsLogger"
}

**Additional Topics:** Store and Purchases, Statistics and Analytics, Equipment and Consumables, User Interface

### uilogging.shop.loggers.ShopBundleVehiclePreviewMetricsLogger.onViewOpen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.shop.loggers.ShopBundleVehiclePreviewMetricsLogger"
}

**Additional Topics:** Store and Purchases, Statistics and Analytics, Equipment and Consumables, User Interface

### uilogging.shop.loggers.ShopBuyVehicleMetricsLogger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "_itemStates", 
    "_uniqueItemCode", 
    "addItemState", 
    "clearItemStates", 
    "logVehiclePurchaseButtonClicked", 
    "onViewClosed", 
    "onViewOpen", 
    "reset"
  ], 
  "bases": [
    "uilogging.base.logger.MetricsLogger"
  ]
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Store and Purchases, Vehicles

### uilogging.shop.loggers.ShopBuyVehicleMetricsLogger.addItemState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemState)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.shop.loggers.ShopBuyVehicleMetricsLogger"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Store and Purchases, Vehicles

### uilogging.shop.loggers.ShopBuyVehicleMetricsLogger.clearItemStates

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.shop.loggers.ShopBuyVehicleMetricsLogger"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Store and Purchases, Vehicles

### uilogging.shop.loggers.ShopBuyVehicleMetricsLogger.logVehiclePurchaseButtonClicked

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.shop.loggers.ShopBuyVehicleMetricsLogger"
}

**Additional Topics:** Store and Purchases, Statistics and Analytics, Equipment and Consumables, Vehicles

### uilogging.shop.loggers.ShopBuyVehicleMetricsLogger.onViewClosed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.shop.loggers.ShopBuyVehicleMetricsLogger"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Store and Purchases

### uilogging.shop.loggers.ShopBuyVehicleMetricsLogger.onViewOpen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.shop.loggers.ShopBuyVehicleMetricsLogger"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Store and Purchases

### uilogging.shop.loggers.ShopBuyVehicleMetricsLogger.reset

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.shop.loggers.ShopBuyVehicleMetricsLogger"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Store and Purchases, Vehicles

### uilogging.shop.loggers.ShopCloseItemStates

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "BACK_BUTTON", 
    "CLOSE_BUTTON", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### uilogging.shop.loggers.ShopCloseItemStates._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.shop.loggers.ShopCloseItemStates"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### uilogging.shop.loggers.ShopLogActions

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "CLOSED", 
    "DISPLAYED", 
    "VEHICLE_BUY_VIEW_PURCHASE_BUTTON_CLICKED", 
    "VEHICLE_PACK_PURCHASE_CONFIRMATION_ACCEPTED", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### uilogging.shop.loggers.ShopLogActions._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.shop.loggers.ShopLogActions"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### uilogging.shop.loggers.ShopLogButtons

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "TO_PREVIEW_BUTTON", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### uilogging.shop.loggers.ShopLogButtons._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.shop.loggers.ShopLogButtons"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### uilogging.shop.loggers.ShopLogItemStates

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "CLIENT_PRODUCT", 
    "PLATFORM_PRODUCT", 
    "WITHOUT_CREW", 
    "WITH_AMMO", 
    "WITH_EQUIPMENT", 
    "WITH_SLOT", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### uilogging.shop.loggers.ShopLogItemStates._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.shop.loggers.ShopLogItemStates"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### uilogging.shop.loggers.ShopLogKeys

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 19, 
  "attribute_names": [
    "SHOP", 
    "SHOP_OVERLAY", 
    "SHOP_VIEW", 
    "STYLE_PREVIEW", 
    "VEHICLE_BUY_VIEW", 
    "VEHICLE_PACK_PREVIEW", 
    "VEHICLE_PACK_PURCHASE_CONFIRMATION", 
    "VEHICLE_PREVIEW", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### uilogging.shop.loggers.ShopLogKeys._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.shop.loggers.ShopLogKeys"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### uilogging.shop.loggers.ShopMetricsLogger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_item", 
    "onViewClosed"
  ], 
  "bases": [
    "uilogging.base.logger.MetricsLogger"
  ]
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, Store and Purchases

### uilogging.shop.loggers.ShopMetricsLogger.onViewClosed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.shop.loggers.ShopMetricsLogger"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Store and Purchases

### uilogging.shop.loggers.ShopPreviewFlowLogger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "logOpenPreview"
  ], 
  "bases": [
    "uilogging.base.logger.FlowLogger"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### uilogging.shop.loggers.ShopPreviewFlowLogger.logOpenPreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.shop.loggers.ShopPreviewFlowLogger"
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### uilogging.shop.loggers.ShopPreviewMetricsLogger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "logBundlePurchased", 
    "logOpenPurchaseConfirmation", 
    "logPurchaseConfirmationClosed", 
    "onViewClosed", 
    "onViewOpen"
  ], 
  "bases": [
    "uilogging.base.logger.MetricsLogger"
  ]
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Store and Purchases

### uilogging.shop.loggers.ShopPreviewMetricsLogger.logBundlePurchased

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.shop.loggers.ShopPreviewMetricsLogger"
}

**Additional Topics:** Store and Purchases

### uilogging.shop.loggers.ShopPreviewMetricsLogger.logOpenPurchaseConfirmation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.shop.loggers.ShopPreviewMetricsLogger"
}

**Additional Topics:** Store and Purchases, Statistics and Analytics, Equipment and Consumables, User Interface

### uilogging.shop.loggers.ShopPreviewMetricsLogger.logPurchaseConfirmationClosed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.shop.loggers.ShopPreviewMetricsLogger"
}

**Additional Topics:** Store and Purchases, Statistics and Analytics, Equipment and Consumables, User Interface

### uilogging.shop.loggers.ShopPreviewMetricsLogger.onViewClosed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.shop.loggers.ShopPreviewMetricsLogger"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Store and Purchases

### uilogging.shop.loggers.ShopPreviewMetricsLogger.onViewOpen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.shop.loggers.ShopPreviewMetricsLogger"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Store and Purchases

### uilogging.shop.loggers.ShopVehiclePreviewFlowLogger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "logOpenPreview"
  ], 
  "bases": [
    "uilogging.shop.base_loggers.ShopPreviewFlowLogger"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Store and Purchases

### uilogging.shop.loggers.ShopVehiclePreviewFlowLogger.logOpenPreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.shop.loggers.ShopVehiclePreviewFlowLogger"
}

**Additional Topics:** Equipment and Consumables, User Interface, Hangar and Garage, Store and Purchases

### uilogging.shop.loggers.ShopVehiclePreviewMetricsLogger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_uniqueItemCode", 
    "onViewClosed", 
    "onViewOpen"
  ], 
  "bases": [
    "uilogging.shop.base_loggers.ShopPreviewMetricsLogger"
  ]
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Hangar and Garage

### uilogging.shop.loggers.ShopVehiclePreviewMetricsLogger.onViewClosed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.shop.loggers.ShopVehiclePreviewMetricsLogger"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Hangar and Garage

### uilogging.shop.loggers.ShopVehiclePreviewMetricsLogger.onViewOpen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.shop.loggers.ShopVehiclePreviewMetricsLogger"
}

**Additional Topics:** Statistics and Analytics, Equipment and Consumables, User Interface, Hangar and Garage

### uilogging.shop.loggers.ShopVehicleStylePreviewFlowLogger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "logOpenPreview"
  ], 
  "bases": [
    "uilogging.shop.base_loggers.ShopPreviewFlowLogger"
  ]
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Store and Purchases

### uilogging.shop.loggers.ShopVehicleStylePreviewFlowLogger.logOpenPreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.shop.loggers.ShopVehicleStylePreviewFlowLogger"
}

**Additional Topics:** Vehicle Customization, Equipment and Consumables, User Interface, Store and Purchases

### uilogging.shop.loggers.ShopVehicleStylePreviewMetricsLogger

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_uniqueItemCode", 
    "onViewClosed", 
    "onViewOpen"
  ], 
  "bases": [
    "uilogging.shop.base_loggers.ShopPreviewMetricsLogger"
  ]
}

**Additional Topics:** Statistics and Analytics, Vehicle Customization, Equipment and Consumables, User Interface

### uilogging.shop.loggers.ShopVehicleStylePreviewMetricsLogger.onViewClosed

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.shop.loggers.ShopVehicleStylePreviewMetricsLogger"
}

**Additional Topics:** Statistics and Analytics, Vehicle Customization, Equipment and Consumables, User Interface

### uilogging.shop.loggers.ShopVehicleStylePreviewMetricsLogger.onViewOpen

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "uilogging.shop.loggers.ShopVehicleStylePreviewMetricsLogger"
}

**Additional Topics:** Statistics and Analytics, Vehicle Customization, Equipment and Consumables, User Interface

### uilogging.shop.loggers.TYPE_CHECKING

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

False

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.bool"
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### uilogging.shop.loggers._logger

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

**Additional Topics:** Equipment and Consumables, Store and Purchases

### uilogging.shop.loggers.base64UrlDecode

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (encodedValue)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

### uilogging.shop.loggers.getPreviewUILoggers

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (isBundlePack, vehicleCD, buyParams)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Store and Purchases

### uilogging.shop.loggers.getProductCodeForPreviewLog

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwArgs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Store and Purchases, Equipment and Consumables, User Interface

### uilogging.shop.loggers.noexcept

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (func)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, Store and Purchases

## Relationships

- uilogging.shop.loggers.ShopBundleVehiclePreviewMetricsLogger - **INHERITS** -> uilogging.shop.base_loggers.ShopPreviewMetricsLogger (Runtime class __bases__)
- uilogging.shop.loggers.ShopBundleVehiclePreviewMetricsLogger - **DECLARES_METHOD** -> uilogging.shop.loggers.ShopBundleVehiclePreviewMetricsLogger.logOpenPurchaseConfirmation (Runtime class dictionary)
- uilogging.shop.loggers.ShopBundleVehiclePreviewMetricsLogger - **DECLARES_METHOD** -> uilogging.shop.loggers.ShopBundleVehiclePreviewMetricsLogger.logPurchaseConfirmationClosed (Runtime class dictionary)
- uilogging.shop.loggers.ShopBundleVehiclePreviewMetricsLogger - **DECLARES_METHOD** -> uilogging.shop.loggers.ShopBundleVehiclePreviewMetricsLogger.onViewClosed (Runtime class dictionary)
- uilogging.shop.loggers.ShopBundleVehiclePreviewMetricsLogger - **DECLARES_METHOD** -> uilogging.shop.loggers.ShopBundleVehiclePreviewMetricsLogger.onViewOpen (Runtime class dictionary)
- uilogging.shop.loggers.ShopBundleVehiclePreviewMetricsLogger - **DECLARES_METHOD** -> uilogging.shop.loggers.ShopBundleVehiclePreviewMetricsLogger.logBundlePurchased (Runtime class dictionary)
- uilogging.shop.loggers.ShopBuyVehicleMetricsLogger - **INHERITS** -> uilogging.base.logger.MetricsLogger (Runtime class __bases__)
- uilogging.shop.loggers.ShopBuyVehicleMetricsLogger - **DECLARES_METHOD** -> uilogging.shop.loggers.ShopBuyVehicleMetricsLogger.reset (Runtime class dictionary)
- uilogging.shop.loggers.ShopBuyVehicleMetricsLogger - **DECLARES_METHOD** -> uilogging.shop.loggers.ShopBuyVehicleMetricsLogger.logVehiclePurchaseButtonClicked (Runtime class dictionary)
- uilogging.shop.loggers.ShopBuyVehicleMetricsLogger - **DECLARES_METHOD** -> uilogging.shop.loggers.ShopBuyVehicleMetricsLogger.addItemState (Runtime class dictionary)
- uilogging.shop.loggers.ShopBuyVehicleMetricsLogger - **DECLARES_METHOD** -> uilogging.shop.loggers.ShopBuyVehicleMetricsLogger.onViewClosed (Runtime class dictionary)
- uilogging.shop.loggers.ShopBuyVehicleMetricsLogger - **DECLARES_METHOD** -> uilogging.shop.loggers.ShopBuyVehicleMetricsLogger.onViewOpen (Runtime class dictionary)
- uilogging.shop.loggers.ShopBuyVehicleMetricsLogger - **DECLARES_METHOD** -> uilogging.shop.loggers.ShopBuyVehicleMetricsLogger.clearItemStates (Runtime class dictionary)
- uilogging.shop.loggers.ShopVehicleStylePreviewFlowLogger - **INHERITS** -> uilogging.shop.base_loggers.ShopPreviewFlowLogger (Runtime class __bases__)
- uilogging.shop.loggers.ShopVehicleStylePreviewFlowLogger - **DECLARES_METHOD** -> uilogging.shop.loggers.ShopVehicleStylePreviewFlowLogger.logOpenPreview (Runtime class dictionary)
- uilogging.shop.loggers.ShopPreviewFlowLogger - **INHERITS** -> uilogging.base.logger.FlowLogger (Runtime class __bases__)
- uilogging.shop.loggers.ShopPreviewFlowLogger - **DECLARES_METHOD** -> uilogging.shop.loggers.ShopPreviewFlowLogger.logOpenPreview (Runtime class dictionary)
- uilogging.shop.loggers.ShopVehiclePreviewFlowLogger - **INHERITS** -> uilogging.shop.base_loggers.ShopPreviewFlowLogger (Runtime class __bases__)
- uilogging.shop.loggers.ShopVehiclePreviewFlowLogger - **DECLARES_METHOD** -> uilogging.shop.loggers.ShopVehiclePreviewFlowLogger.logOpenPreview (Runtime class dictionary)
- uilogging.shop.loggers.ShopLogKeys - **INHERITS** -> enum.Enum (Runtime class __bases__)
- uilogging.shop.loggers.ShopLogKeys - **DECLARES_METHOD** -> uilogging.shop.loggers.ShopLogKeys._member_type_ (Runtime class dictionary)
- uilogging.shop.loggers.Set - **INHERITS** -> __builtin__.set (Runtime class __bases__)
- uilogging.shop.loggers.Set - **INHERITS** -> typing.MutableSet (Runtime class __bases__)
- uilogging.shop.loggers.Set - **DECLARES_METHOD** -> uilogging.shop.loggers.Set._gorg (Runtime class dictionary)
- uilogging.shop.loggers - **IMPORTS** -> logging (Runtime module namespace reference)
- uilogging.shop.loggers.ShopPreviewMetricsLogger - **INHERITS** -> uilogging.base.logger.MetricsLogger (Runtime class __bases__)
- uilogging.shop.loggers.ShopPreviewMetricsLogger - **DECLARES_METHOD** -> uilogging.shop.loggers.ShopPreviewMetricsLogger.logOpenPurchaseConfirmation (Runtime class dictionary)
- uilogging.shop.loggers.ShopPreviewMetricsLogger - **DECLARES_METHOD** -> uilogging.shop.loggers.ShopPreviewMetricsLogger.logPurchaseConfirmationClosed (Runtime class dictionary)
- uilogging.shop.loggers.ShopPreviewMetricsLogger - **DECLARES_METHOD** -> uilogging.shop.loggers.ShopPreviewMetricsLogger.onViewClosed (Runtime class dictionary)
- uilogging.shop.loggers.ShopPreviewMetricsLogger - **DECLARES_METHOD** -> uilogging.shop.loggers.ShopPreviewMetricsLogger.onViewOpen (Runtime class dictionary)
- uilogging.shop.loggers.ShopPreviewMetricsLogger - **DECLARES_METHOD** -> uilogging.shop.loggers.ShopPreviewMetricsLogger.logBundlePurchased (Runtime class dictionary)
- uilogging.shop.loggers.ShopLogActions - **INHERITS** -> enum.Enum (Runtime class __bases__)
- uilogging.shop.loggers.ShopLogActions - **DECLARES_METHOD** -> uilogging.shop.loggers.ShopLogActions._member_type_ (Runtime class dictionary)
- uilogging.shop.loggers.ShopLogItemStates - **INHERITS** -> enum.Enum (Runtime class __bases__)
- uilogging.shop.loggers.ShopLogItemStates - **DECLARES_METHOD** -> uilogging.shop.loggers.ShopLogItemStates._member_type_ (Runtime class dictionary)
- uilogging.shop.loggers.ShopMetricsLogger - **INHERITS** -> uilogging.base.logger.MetricsLogger (Runtime class __bases__)
- uilogging.shop.loggers.ShopMetricsLogger - **DECLARES_METHOD** -> uilogging.shop.loggers.ShopMetricsLogger.onViewClosed (Runtime class dictionary)
- uilogging.shop.loggers.ShopCloseItemStates - **INHERITS** -> enum.Enum (Runtime class __bases__)
- uilogging.shop.loggers.ShopCloseItemStates - **DECLARES_METHOD** -> uilogging.shop.loggers.ShopCloseItemStates._member_type_ (Runtime class dictionary)
- uilogging.shop.loggers - **EXPOSES_RUNTIME_INSTANCE** -> BWLogging.BWLogger (Instance found in module global namespace)
- uilogging.shop.loggers - **IMPORTS** -> json (Runtime module namespace reference)
- uilogging.shop.loggers.ShopLogButtons - **INHERITS** -> enum.Enum (Runtime class __bases__)
- uilogging.shop.loggers.ShopLogButtons - **DECLARES_METHOD** -> uilogging.shop.loggers.ShopLogButtons._member_type_ (Runtime class dictionary)
- uilogging.shop.loggers.ShopVehicleStylePreviewMetricsLogger - **INHERITS** -> uilogging.shop.base_loggers.ShopPreviewMetricsLogger (Runtime class __bases__)
- uilogging.shop.loggers.ShopVehicleStylePreviewMetricsLogger - **DECLARES_METHOD** -> uilogging.shop.loggers.ShopVehicleStylePreviewMetricsLogger.onViewClosed (Runtime class dictionary)
- uilogging.shop.loggers.ShopVehicleStylePreviewMetricsLogger - **DECLARES_METHOD** -> uilogging.shop.loggers.ShopVehicleStylePreviewMetricsLogger.onViewOpen (Runtime class dictionary)
- uilogging.shop.loggers.ShopBundleVehiclePreviewFlowLogger - **INHERITS** -> uilogging.shop.base_loggers.ShopPreviewFlowLogger (Runtime class __bases__)
- uilogging.shop.loggers.ShopBundleVehiclePreviewFlowLogger - **DECLARES_METHOD** -> uilogging.shop.loggers.ShopBundleVehiclePreviewFlowLogger.logOpenPreview (Runtime class dictionary)
- uilogging.shop.loggers.MetricsLogger - **INHERITS** -> uilogging.base.logger._BaseLogger (Runtime class __bases__)
- uilogging.shop.loggers.MetricsLogger - **DECLARES_METHOD** -> uilogging.shop.loggers.MetricsLogger.log (Runtime class dictionary)
- uilogging.shop.loggers.MetricsLogger - **DECLARES_METHOD** -> uilogging.shop.loggers.MetricsLogger.logOnce (Runtime class dictionary)
- uilogging.shop.loggers.MetricsLogger - **DECLARES_METHOD** -> uilogging.shop.loggers.MetricsLogger.stopAction (Runtime class dictionary)
- uilogging.shop.loggers.ShopVehiclePreviewMetricsLogger - **INHERITS** -> uilogging.shop.base_loggers.ShopPreviewMetricsLogger (Runtime class __bases__)
- uilogging.shop.loggers.ShopVehiclePreviewMetricsLogger - **DECLARES_METHOD** -> uilogging.shop.loggers.ShopVehiclePreviewMetricsLogger.onViewClosed (Runtime class dictionary)
- uilogging.shop.loggers.ShopVehiclePreviewMetricsLogger - **DECLARES_METHOD** -> uilogging.shop.loggers.ShopVehiclePreviewMetricsLogger.onViewOpen (Runtime class dictionary)