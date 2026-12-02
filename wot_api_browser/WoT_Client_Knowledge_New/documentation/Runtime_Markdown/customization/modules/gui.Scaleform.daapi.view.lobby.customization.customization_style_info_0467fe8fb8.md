# gui.Scaleform.daapi.view.lobby.customization.customization_style_info

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Vehicle Customization
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.customization.customization_style_info
- **Objects:** 154
- **Updated:** 2026-12-02 11:01:12

## Objects

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/customization/customization_style_info.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 39, 
  "attribute_names": [
    "Area", 
    "BACKGROUND_ALPHA_DEFERRED", 
    "BACKGROUND_ALPHA_FORWARD", 
    "ButtonVO", 
    "C11nId", 
    "CachedBlur", 
    "CallbackDelayer", 
    "CustomizationStyleInfo", 
    "CustomizationStyleInfoMeta", 
    "GUI_ITEM_TYPE", 
    "ICustomizationService", 
    "IItemsCache", 
    "ITEM_PRICE_EMPTY", 
    "ParamVO", 
    "R", 
    "STYLE_INFO_BLUR_DELAY", 
    "SeasonType", 
    "StyleInfoVO", 
    "_INSERTION_CLOSE_TAG", 
    "_INSERTION_OPEN_TAG", 
    "_INSERTION_OPEN_TAG_BIG", 
    "absolute_import", 
    "backport", 
    "dependency", 
    "g_clientUpdateManager", 
    "g_currentVehicle", 
    "getSuitableText", 
    "getTotalPurchaseInfo", 
    "isRendererPipelineDeferred", 
    "makeHtmlString", 
    "namedtuple", 
    "round_py2_style", 
    "text_styles"
  ]
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.Area

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "ALL", 
    "MISC", 
    "TANK_PARTS"
  ], 
  "bases": [
    "vehicle_systems.tankStructure.TankPartIndexes"
  ]
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.BACKGROUND_ALPHA_DEFERRED

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.5

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.BACKGROUND_ALPHA_FORWARD

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

1.0

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ButtonVO

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

ButtonVO(enabled, label, disabledTooltip, visible)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "disabledTooltip", 
    "enabled", 
    "label", 
    "visible"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ButtonVO._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ButtonVO"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ButtonVO._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new ButtonVO object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ButtonVO"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ButtonVO._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new ButtonVO object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ButtonVO"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ButtonVO.disabledTooltip

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ButtonVO"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ButtonVO.enabled

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ButtonVO"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ButtonVO.label

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ButtonVO"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ButtonVO.visible

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ButtonVO"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.C11nId

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

C11nId(areaId, slotType, regionIdx)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "areaId", 
    "regionIdx", 
    "slotType"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.C11nId._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.C11nId"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.C11nId._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new C11nId object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.C11nId"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.C11nId._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new C11nId object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.C11nId"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.C11nId.areaId

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.C11nId"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.C11nId.regionIdx

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.C11nId"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.C11nId.slotType

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.C11nId"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CachedBlur

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_CachedBlur__updateRects", 
    "addRect", 
    "changeRect", 
    "config", 
    "disable", 
    "enable", 
    "enabled", 
    "fini", 
    "removeRect"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CachedBlur._CachedBlur__updateRects

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CachedBlur"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CachedBlur.addRect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, blurRect)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CachedBlur"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CachedBlur.changeRect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rectId, blurRect)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CachedBlur"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CachedBlur.config

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CachedBlur"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CachedBlur.disable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CachedBlur"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CachedBlur.enable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CachedBlur"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CachedBlur.enabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CachedBlur"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CachedBlur.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CachedBlur"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CachedBlur.removeRect

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, rectId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CachedBlur"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CallbackDelayer

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_CallbackDelayer__funcWrapper", 
    "clearCallbacks", 
    "delayCallback", 
    "destroy", 
    "hasDelayedCallback", 
    "stopCallback"
  ], 
  "bases": [
    "helpers.CallbackDelayer.ICallbackDelayer"
  ]
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CallbackDelayer._CallbackDelayer__funcWrapper

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CallbackDelayer"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CallbackDelayer.clearCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CallbackDelayer"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CallbackDelayer.delayCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, seconds, func, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CallbackDelayer"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CallbackDelayer.destroy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CallbackDelayer"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CallbackDelayer.hasDelayedCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CallbackDelayer"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CallbackDelayer.stopCallback

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, func)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CallbackDelayer"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "_CustomizationStyleInfo__enableBlur", 
    "_CustomizationStyleInfo__installStyle", 
    "_CustomizationStyleInfo__makeButtonVO", 
    "_CustomizationStyleInfo__makeParamsVO", 
    "_CustomizationStyleInfo__makeVO", 
    "_CustomizationStyleInfo__onCustomizationHelperRecreated", 
    "_CustomizationStyleInfo__onUpdateStyleInfoDOF", 
    "_CustomizationStyleInfo__onVehicleChangeStarted", 
    "_CustomizationStyleInfo__setBackgroundAlpha", 
    "_dispose", 
    "_populate", 
    "disableBlur", 
    "hide", 
    "itemsCache", 
    "onApply", 
    "onClose", 
    "onWidthUpdated", 
    "service", 
    "show", 
    "updateButton", 
    "visible"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.CustomizationStyleInfoMeta.CustomizationStyleInfoMeta", 
    "helpers.CallbackDelayer.CallbackDelayer"
  ]
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo._CustomizationStyleInfo__enableBlur

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo._CustomizationStyleInfo__installStyle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo._CustomizationStyleInfo__makeButtonVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo._CustomizationStyleInfo__makeParamsVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo._CustomizationStyleInfo__makeVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo._CustomizationStyleInfo__onCustomizationHelperRecreated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo._CustomizationStyleInfo__onUpdateStyleInfoDOF

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, paramsDOF)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo._CustomizationStyleInfo__onVehicleChangeStarted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo._CustomizationStyleInfo__setBackgroundAlpha

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo._dispose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo._populate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo.disableBlur

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo.hide

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo.onApply

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo.onClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo.onWidthUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, x, width, height)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo.show

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo.updateButton

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo.visible

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfoMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "as_buttonUpdateS", 
    "as_hideS", 
    "as_setBackgroundAlphaS", 
    "as_setDataS", 
    "as_showS", 
    "onApply", 
    "onClose", 
    "onWidthUpdated"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfoMeta.as_buttonUpdateS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfoMeta"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfoMeta.as_hideS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfoMeta"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfoMeta.as_setBackgroundAlphaS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, alpha)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfoMeta"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfoMeta.as_setDataS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfoMeta"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfoMeta.as_showS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfoMeta"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfoMeta.onApply

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfoMeta"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfoMeta.onClose

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfoMeta"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfoMeta.onWidthUpdated

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, x, width, height)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfoMeta"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.GUI_ITEM_TYPE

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

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService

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

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.buyItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.changeStyleProgressionLevelPreview

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.closeCustomization

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.createCtx

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.destroyCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.getAnchorParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId, slotId, regionId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.getCamouflages

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.getCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.getCurrentOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.getCurrentProgressionStyleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.getCurrentStyle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.getCustomOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.getEmptyOutfit

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.getEmptyOutfitWithNationalEmblems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicleCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.getHightlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.getItemByCD

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.getItemByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, itemID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.getItemCDByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.getItems

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.getPaints

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.getPointForRegionLeaderLine

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, areaId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.getQuestsForProgressionItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemCD)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.getSelectionMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.getStyleItemByQuestID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.getStyles

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.getTypedItemsByCDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, itemTypeID, itemCDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.highlightRegions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, regionsMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.isOver3dScene

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.isProgressionQuests

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, eventID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.isRegionSelected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.isStyleInstalled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.lastAppliedSeason

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.removeAdditionalProgressionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (outfit, style, vehCD, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.resetHighlighting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.resumeHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.saveLastWrittenDataFromCtx

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.selectRegions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, regionsMask)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.sellItem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.setDOFenabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.setDOFparams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, params)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.setSelectHighlighting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.setSelectingRegionEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, enable)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.showCustomization

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.startHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, mode)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.stopHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.suspendHighlighter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.tryOnOutfit

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, outfit)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.IItemsCache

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

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.IItemsCache"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.IItemsCache"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.IItemsCache"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.IItemsCache"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.IItemsCache"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.IItemsCache"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.IItemsCache"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ParamVO

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

ParamVO(iconSrc, paramText)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "iconSrc", 
    "paramText"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ParamVO._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ParamVO"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ParamVO._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new ParamVO object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ParamVO"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ParamVO._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new ParamVO object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ParamVO"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ParamVO.iconSrc

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ParamVO"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ParamVO.paramText

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ParamVO"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.R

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

**Additional Topics:** User Interface, XML and Game Configuration

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.STYLE_INFO_BLUR_DELAY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

0.2

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.float"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.SeasonType

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "ALL", 
    "COMMON_SEASONS", 
    "DESERT", 
    "EVENT", 
    "RANGE", 
    "REGULAR", 
    "SEASONS", 
    "SUMMER", 
    "UNDEFINED", 
    "WINTER", 
    "fromArenaKind"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.SeasonType.fromArenaKind

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (arenaKind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.SeasonType"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.StyleInfoVO

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

StyleInfoVO(styleName, styleInfo, styleInfoBig, suitableBlock, styleParams)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "styleInfo", 
    "styleInfoBig", 
    "styleName", 
    "styleParams", 
    "suitableBlock"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.StyleInfoVO._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.StyleInfoVO"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.StyleInfoVO._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new StyleInfoVO object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.StyleInfoVO"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.StyleInfoVO._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new StyleInfoVO object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.StyleInfoVO"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.StyleInfoVO.styleInfo

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.StyleInfoVO"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.StyleInfoVO.styleInfoBig

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.StyleInfoVO"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.StyleInfoVO.styleName

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.StyleInfoVO"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.StyleInfoVO.styleParams

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.StyleInfoVO"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.StyleInfoVO.suitableBlock

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.customization.customization_style_info.StyleInfoVO"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info._INSERTION_CLOSE_TAG

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

</font>

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info._INSERTION_OPEN_TAG

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

<font size='16' face='$FieldFont' color='#E9E2BF'>

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info._INSERTION_OPEN_TAG_BIG

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

<font size='18' face='$TitleFont' color='#E9E2BF'>

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.g_clientUpdateManager

- Type: runtime_instance
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [
    {
      "name": "_ClientUpdateManager__handlers", 
      "type": "__builtin__.dict"
    }, 
    {
      "name": "_ClientUpdateManager__removedHandlers", 
      "type": "__builtin__.set"
    }
  ], 
  "class": "gui.ClientUpdateManager._ClientUpdateManager"
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.g_currentVehicle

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

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.getSuitableText

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.getTotalPurchaseInfo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (purchaseItems)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.isRendererPipelineDeferred

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Graphics and Rendering

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.makeHtmlString

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### gui.Scaleform.daapi.view.lobby.customization.customization_style_info.round_py2_style

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (number)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

## Relationships

- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.buyItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.getTypedItemsByCDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.saveLastWrittenDataFromCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.changeStyleProgressionLevelPreview (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.setDOFenabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.getCurrentStyle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.createCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.isStyleInstalled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.destroyCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.getCamouflages (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.resetHighlighting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.closeCustomization (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.getCustomOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.getStyles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.getCurrentProgressionStyleLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.setSelectingRegionEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.getStyleItemByQuestID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.setSelectHighlighting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.showCustomization (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.getPaints (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.getItemCDByQuestID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.isProgressionQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.selectRegions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.tryOnOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.getItems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.getQuestsForProgressionItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.stopHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.isOver3dScene (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.getHightlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.getEmptyOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.getAnchorParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.resumeHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.removeAdditionalProgressionData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.startHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.getSelectionMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.setDOFparams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.getEmptyOutfitWithNationalEmblems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.lastAppliedSeason (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.getItemByID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.isRegionSelected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.getPointForRegionLeaderLine (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.suspendHighlighter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.getCtx (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.getCurrentOutfit (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.highlightRegions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.getItemByCD (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ICustomizationService.sellItem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfoMeta - **INHERITS** -> gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfoMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfoMeta.onWidthUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfoMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfoMeta.onClose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfoMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfoMeta.as_buttonUpdateS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfoMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfoMeta.onApply (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfoMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfoMeta.as_hideS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfoMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfoMeta.as_showS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfoMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfoMeta.as_setDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfoMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfoMeta.as_setBackgroundAlphaS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CallbackDelayer - **INHERITS** -> helpers.CallbackDelayer.ICallbackDelayer (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CallbackDelayer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CallbackDelayer.hasDelayedCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CallbackDelayer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CallbackDelayer.delayCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CallbackDelayer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CallbackDelayer.clearCallbacks (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CallbackDelayer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CallbackDelayer._CallbackDelayer__funcWrapper (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CallbackDelayer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CallbackDelayer.destroy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CallbackDelayer - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CallbackDelayer.stopCallback (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ButtonVO - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ButtonVO - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ButtonVO._make (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ButtonVO - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ButtonVO.visible (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ButtonVO - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ButtonVO._asdict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ButtonVO - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ButtonVO._replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ButtonVO - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ButtonVO.enabled (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ButtonVO - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ButtonVO.label (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ButtonVO - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ButtonVO.disabledTooltip (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.customization_style_info.IItemsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.customization_style_info.IItemsCache.items (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.customization_style_info.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_style_info.IItemsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_style_info.IItemsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_style_info.IItemsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_style_info.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.SeasonType - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.SeasonType - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_style_info.SeasonType.fromArenaKind (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info - **EXPOSES_RUNTIME_INSTANCE** -> CurrentVehicle._CurrentVehicle (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CachedBlur - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CachedBlur - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CachedBlur.addRect (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CachedBlur - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CachedBlur.enable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CachedBlur - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CachedBlur._CachedBlur__updateRects (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CachedBlur - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CachedBlur.removeRect (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CachedBlur - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CachedBlur.enabled (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CachedBlur - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CachedBlur.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CachedBlur - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CachedBlur.disable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CachedBlur - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CachedBlur.changeRect (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CachedBlur - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CachedBlur.config (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.StyleInfoVO - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.StyleInfoVO - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_style_info.StyleInfoVO._make (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.StyleInfoVO - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_style_info.StyleInfoVO._replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.StyleInfoVO - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_style_info.StyleInfoVO._asdict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.StyleInfoVO - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.customization_style_info.StyleInfoVO.styleInfo (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.StyleInfoVO - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.customization_style_info.StyleInfoVO.styleInfoBig (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.StyleInfoVO - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.customization_style_info.StyleInfoVO.suitableBlock (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.StyleInfoVO - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.customization_style_info.StyleInfoVO.styleParams (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.StyleInfoVO - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.customization_style_info.StyleInfoVO.styleName (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.GUI_ITEM_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.Area - **INHERITS** -> vehicle_systems.tankStructure.TankPartIndexes (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ParamVO - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ParamVO - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ParamVO._make (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ParamVO - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ParamVO._replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ParamVO - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ParamVO._asdict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ParamVO - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ParamVO.iconSrc (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ParamVO - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.customization_style_info.ParamVO.paramText (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info - **EXPOSES_RUNTIME_INSTANCE** -> gui.ClientUpdateManager._ClientUpdateManager (Instance found in module global namespace)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.C11nId - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.C11nId - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.customization_style_info.C11nId.slotType (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.C11nId - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_style_info.C11nId._make (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.C11nId - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.customization_style_info.C11nId.areaId (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.C11nId - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_style_info.C11nId._replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.C11nId - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_style_info.C11nId._asdict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.C11nId - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.customization_style_info.C11nId.regionIdx (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo - **INHERITS** -> gui.Scaleform.daapi.view.meta.CustomizationStyleInfoMeta.CustomizationStyleInfoMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo - **INHERITS** -> helpers.CallbackDelayer.CallbackDelayer (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo._CustomizationStyleInfo__setBackgroundAlpha (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo._CustomizationStyleInfo__enableBlur (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo.show (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo.onClose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo.onApply (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo._populate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo.visible (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo._dispose (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo._CustomizationStyleInfo__makeVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo._CustomizationStyleInfo__makeButtonVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo._CustomizationStyleInfo__installStyle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo.updateButton (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo.hide (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo.onWidthUpdated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo.disableBlur (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo._CustomizationStyleInfo__onCustomizationHelperRecreated (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo._CustomizationStyleInfo__onUpdateStyleInfoDOF (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo._CustomizationStyleInfo__onVehicleChangeStarted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.customization.customization_style_info.CustomizationStyleInfo._CustomizationStyleInfo__makeParamsVO (Runtime class dictionary)