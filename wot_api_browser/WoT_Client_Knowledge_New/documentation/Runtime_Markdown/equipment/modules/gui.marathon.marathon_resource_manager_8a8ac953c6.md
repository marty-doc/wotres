# gui.marathon.marathon_resource_manager

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.marathon.marathon_resource_manager
- **Objects:** 75
- **Updated:** 2026-12-02 11:14:38

## Objects

### gui.marathon.marathon_resource_manager

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/marathon/marathon_resource_manager.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "BUYING_BUTTON_ICON_ALIGN", 
    "MarathonEventIconsData", 
    "MarathonEventTooltipData", 
    "MarathonFlagTooltip", 
    "MarathonResourceManager", 
    "MarathonState", 
    "ONE_DAY", 
    "ONE_HOUR", 
    "R", 
    "R_BUYING_PANEL", 
    "R_TITLE_TOOLTIP", 
    "backport", 
    "getTimeStructInLocal", 
    "makeTooltip", 
    "namedtuple", 
    "text_styles", 
    "time", 
    "typing"
  ]
}

**Additional Topics:** User Interface, Resources and Configuration

### gui.marathon.marathon_resource_manager.BUYING_BUTTON_ICON_ALIGN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

right

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Resources and Configuration

### gui.marathon.marathon_resource_manager.MarathonEventIconsData

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

MarathonEventIconsData(tooltipHeader, okIcon, timeIcon, timeIconGlow, alertIcon, iconFlag, saleIcon, mapFlagHeaderIcon)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 20, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "alertIcon", 
    "iconFlag", 
    "mapFlagHeaderIcon", 
    "okIcon", 
    "saleIcon", 
    "timeIcon", 
    "timeIconGlow", 
    "tooltipHeader"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration

### gui.marathon.marathon_resource_manager.MarathonEventIconsData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_resource_manager.MarathonEventIconsData"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration

### gui.marathon.marathon_resource_manager.MarathonEventIconsData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new MarathonEventIconsData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_resource_manager.MarathonEventIconsData"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration

### gui.marathon.marathon_resource_manager.MarathonEventIconsData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new MarathonEventIconsData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_resource_manager.MarathonEventIconsData"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration

### gui.marathon.marathon_resource_manager.MarathonEventIconsData.alertIcon

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_resource_manager.MarathonEventIconsData"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration

### gui.marathon.marathon_resource_manager.MarathonEventIconsData.iconFlag

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_resource_manager.MarathonEventIconsData"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration

### gui.marathon.marathon_resource_manager.MarathonEventIconsData.mapFlagHeaderIcon

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 7

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_resource_manager.MarathonEventIconsData"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration

### gui.marathon.marathon_resource_manager.MarathonEventIconsData.okIcon

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_resource_manager.MarathonEventIconsData"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration

### gui.marathon.marathon_resource_manager.MarathonEventIconsData.saleIcon

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 6

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_resource_manager.MarathonEventIconsData"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration

### gui.marathon.marathon_resource_manager.MarathonEventIconsData.timeIcon

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_resource_manager.MarathonEventIconsData"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration

### gui.marathon.marathon_resource_manager.MarathonEventIconsData.timeIconGlow

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_resource_manager.MarathonEventIconsData"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration

### gui.marathon.marathon_resource_manager.MarathonEventIconsData.tooltipHeader

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_resource_manager.MarathonEventIconsData"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration

### gui.marathon.marathon_resource_manager.MarathonEventTooltipData

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

MarathonEventTooltipData(header, body, bodyExtraVehicle, bodyExtraStyle, bodyExtraSmart, errorBattleType, errorVehType, extraStateSteps, extraStateDiscount, extraStateCompleted, stateStart, stateEnd, stateProgress, stateComplete, daysShort, hoursShort, minutesShort, previewAnnounce, previewInProgress)

**Attributes and Metadata (JSON):**

{
  "attribute_count": 31, 
  "attribute_names": [
    "_asdict", 
    "_fields", 
    "_make", 
    "_replace", 
    "body", 
    "bodyExtraSmart", 
    "bodyExtraStyle", 
    "bodyExtraVehicle", 
    "daysShort", 
    "errorBattleType", 
    "errorVehType", 
    "extraStateCompleted", 
    "extraStateDiscount", 
    "extraStateSteps", 
    "header", 
    "hoursShort", 
    "minutesShort", 
    "previewAnnounce", 
    "previewInProgress", 
    "stateComplete", 
    "stateEnd", 
    "stateProgress", 
    "stateStart"
  ], 
  "bases": [
    "__builtin__.tuple"
  ]
}

**Additional Topics:** User Interface, Battle Logic, Vehicle Customization, Events and Handlers

### gui.marathon.marathon_resource_manager.MarathonEventTooltipData._asdict

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (t)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_resource_manager.MarathonEventTooltipData"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration

### gui.marathon.marathon_resource_manager.MarathonEventTooltipData._make

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

Make a new MarathonEventTooltipData object from a sequence or iterable

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_resource_manager.MarathonEventTooltipData"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration

### gui.marathon.marathon_resource_manager.MarathonEventTooltipData._replace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (_self, **kwds)

**Documentation:**

Return a new MarathonEventTooltipData object replacing specified fields with new values

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_resource_manager.MarathonEventTooltipData"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration

### gui.marathon.marathon_resource_manager.MarathonEventTooltipData.body

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 1

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_resource_manager.MarathonEventTooltipData"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration

### gui.marathon.marathon_resource_manager.MarathonEventTooltipData.bodyExtraSmart

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 4

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_resource_manager.MarathonEventTooltipData"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration

### gui.marathon.marathon_resource_manager.MarathonEventTooltipData.bodyExtraStyle

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 3

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_resource_manager.MarathonEventTooltipData"
}

**Additional Topics:** Vehicle Customization, Events and Handlers, User Interface, Resources and Configuration

### gui.marathon.marathon_resource_manager.MarathonEventTooltipData.bodyExtraVehicle

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 2

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_resource_manager.MarathonEventTooltipData"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration, Vehicles

### gui.marathon.marathon_resource_manager.MarathonEventTooltipData.daysShort

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 14

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_resource_manager.MarathonEventTooltipData"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration

### gui.marathon.marathon_resource_manager.MarathonEventTooltipData.errorBattleType

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 5

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_resource_manager.MarathonEventTooltipData"
}

**Additional Topics:** Battle Logic, Events and Handlers, User Interface, Resources and Configuration

### gui.marathon.marathon_resource_manager.MarathonEventTooltipData.errorVehType

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 6

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_resource_manager.MarathonEventTooltipData"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration

### gui.marathon.marathon_resource_manager.MarathonEventTooltipData.extraStateCompleted

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 9

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_resource_manager.MarathonEventTooltipData"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration

### gui.marathon.marathon_resource_manager.MarathonEventTooltipData.extraStateDiscount

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 8

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_resource_manager.MarathonEventTooltipData"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration

### gui.marathon.marathon_resource_manager.MarathonEventTooltipData.extraStateSteps

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 7

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_resource_manager.MarathonEventTooltipData"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration

### gui.marathon.marathon_resource_manager.MarathonEventTooltipData.header

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 0

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_resource_manager.MarathonEventTooltipData"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration

### gui.marathon.marathon_resource_manager.MarathonEventTooltipData.hoursShort

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 15

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_resource_manager.MarathonEventTooltipData"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration

### gui.marathon.marathon_resource_manager.MarathonEventTooltipData.minutesShort

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 16

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_resource_manager.MarathonEventTooltipData"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration

### gui.marathon.marathon_resource_manager.MarathonEventTooltipData.previewAnnounce

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 17

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_resource_manager.MarathonEventTooltipData"
}

**Additional Topics:** User Interface, Events and Handlers, Resources and Configuration

### gui.marathon.marathon_resource_manager.MarathonEventTooltipData.previewInProgress

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 18

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_resource_manager.MarathonEventTooltipData"
}

**Additional Topics:** User Interface, Events and Handlers, Resources and Configuration

### gui.marathon.marathon_resource_manager.MarathonEventTooltipData.stateComplete

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 13

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_resource_manager.MarathonEventTooltipData"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration

### gui.marathon.marathon_resource_manager.MarathonEventTooltipData.stateEnd

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 11

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_resource_manager.MarathonEventTooltipData"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration

### gui.marathon.marathon_resource_manager.MarathonEventTooltipData.stateProgress

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 12

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_resource_manager.MarathonEventTooltipData"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration

### gui.marathon.marathon_resource_manager.MarathonEventTooltipData.stateStart

- Type: property
- Evidence Levels: CONFIRMED

**Documentation:**

Alias for field number 10

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.marathon.marathon_resource_manager.MarathonEventTooltipData"
}

**Additional Topics:** Events and Handlers, User Interface, Resources and Configuration

### gui.marathon.marathon_resource_manager.MarathonFlagTooltip

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "BASE", 
    "BaseTooltip", 
    "COUNTDOWN", 
    "CountdownHeaderTooltip", 
    "PROGRESS", 
    "ProgressHeaderTooltip", 
    "SimpleTextHeaderTooltip", 
    "TEXT"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** User Interface, Resources and Configuration

### gui.marathon.marathon_resource_manager.MarathonFlagTooltip.BASE

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_resource_manager.MarathonFlagTooltip"
}

**Additional Topics:** User Interface, Resources and Configuration

### gui.marathon.marathon_resource_manager.MarathonFlagTooltip.BaseTooltip

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_resource_manager.MarathonFlagTooltip"
}

**Additional Topics:** User Interface, Resources and Configuration

### gui.marathon.marathon_resource_manager.MarathonFlagTooltip.COUNTDOWN

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_resource_manager.MarathonFlagTooltip"
}

**Additional Topics:** User Interface, Resources and Configuration

### gui.marathon.marathon_resource_manager.MarathonFlagTooltip.CountdownHeaderTooltip

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_resource_manager.MarathonFlagTooltip"
}

**Additional Topics:** User Interface, Resources and Configuration

### gui.marathon.marathon_resource_manager.MarathonFlagTooltip.PROGRESS

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_resource_manager.MarathonFlagTooltip"
}

**Additional Topics:** User Interface, Resources and Configuration

### gui.marathon.marathon_resource_manager.MarathonFlagTooltip.ProgressHeaderTooltip

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_resource_manager.MarathonFlagTooltip"
}

**Additional Topics:** User Interface, Resources and Configuration

### gui.marathon.marathon_resource_manager.MarathonFlagTooltip.SimpleTextHeaderTooltip

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_resource_manager.MarathonFlagTooltip"
}

**Additional Topics:** User Interface, Localization and Text, Resources and Configuration

### gui.marathon.marathon_resource_manager.MarathonFlagTooltip.TEXT

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_resource_manager.MarathonFlagTooltip"
}

**Additional Topics:** User Interface, Localization and Text, Resources and Configuration

### gui.marathon.marathon_resource_manager.MarathonResourceManager

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "_getDateTimeText", 
    "_getIcons", 
    "_getIconsResource", 
    "_getLabelObject", 
    "_getResouce", 
    "_getTitleMakeTooltip", 
    "_getTooltipString", 
    "_getTooltips", 
    "_getVehiclePreviewBodyString", 
    "_initialize", 
    "getBuyBtnDisabledData", 
    "getBuyBtnDiscountData", 
    "getBuyBtnEnabledData", 
    "getEmptyTooltip", 
    "getExtraTimeToBuy", 
    "getHangarFlag", 
    "getHangarFlagTooltip", 
    "getTitleNotStartedTooltip", 
    "getTitleTooltip"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Resources and Configuration

### gui.marathon.marathon_resource_manager.MarathonResourceManager._getDateTimeText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, timestamp)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_resource_manager.MarathonResourceManager"
}

**Additional Topics:** User Interface, Localization and Text, Resources and Configuration

### gui.marathon.marathon_resource_manager.MarathonResourceManager._getIcons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_resource_manager.MarathonResourceManager"
}

**Additional Topics:** User Interface, Resources and Configuration

### gui.marathon.marathon_resource_manager.MarathonResourceManager._getIconsResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_resource_manager.MarathonResourceManager"
}

**Additional Topics:** User Interface, Resources and Configuration

### gui.marathon.marathon_resource_manager.MarathonResourceManager._getLabelObject

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, obj)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_resource_manager.MarathonResourceManager"
}

**Additional Topics:** User Interface, Resources and Configuration

### gui.marathon.marathon_resource_manager.MarathonResourceManager._getResouce

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, obj, attr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_resource_manager.MarathonResourceManager"
}

**Additional Topics:** User Interface, Resources and Configuration

### gui.marathon.marathon_resource_manager.MarathonResourceManager._getTitleMakeTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tooltipBody, addInfo)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_resource_manager.MarathonResourceManager"
}

**Additional Topics:** User Interface, Resources and Configuration

### gui.marathon.marathon_resource_manager.MarathonResourceManager._getTooltipString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_resource_manager.MarathonResourceManager"
}

**Additional Topics:** User Interface, Resources and Configuration

### gui.marathon.marathon_resource_manager.MarathonResourceManager._getTooltips

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_resource_manager.MarathonResourceManager"
}

**Additional Topics:** User Interface, Resources and Configuration

### gui.marathon.marathon_resource_manager.MarathonResourceManager._getVehiclePreviewBodyString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, attr)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_resource_manager.MarathonResourceManager"
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration, Vehicles

### gui.marathon.marathon_resource_manager.MarathonResourceManager._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_resource_manager.MarathonResourceManager"
}

**Additional Topics:** User Interface, Resources and Configuration

### gui.marathon.marathon_resource_manager.MarathonResourceManager.getBuyBtnDisabledData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hasIgbLink)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_resource_manager.MarathonResourceManager"
}

**Additional Topics:** User Interface, Resources and Configuration

### gui.marathon.marathon_resource_manager.MarathonResourceManager.getBuyBtnDiscountData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, discount, hasIgbLink)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_resource_manager.MarathonResourceManager"
}

**Additional Topics:** User Interface, Resources and Configuration

### gui.marathon.marathon_resource_manager.MarathonResourceManager.getBuyBtnEnabledData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, hasIgbLink)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_resource_manager.MarathonResourceManager"
}

**Additional Topics:** User Interface, Resources and Configuration

### gui.marathon.marathon_resource_manager.MarathonResourceManager.getEmptyTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_resource_manager.MarathonResourceManager"
}

**Additional Topics:** User Interface, Resources and Configuration

### gui.marathon.marathon_resource_manager.MarathonResourceManager.getExtraTimeToBuy

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_resource_manager.MarathonResourceManager"
}

**Additional Topics:** User Interface, Localization and Text, Resources and Configuration

### gui.marathon.marathon_resource_manager.MarathonResourceManager.getHangarFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_resource_manager.MarathonResourceManager"
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration

### gui.marathon.marathon_resource_manager.MarathonResourceManager.getHangarFlagTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_resource_manager.MarathonResourceManager"
}

**Additional Topics:** User Interface, Hangar and Garage, Resources and Configuration

### gui.marathon.marathon_resource_manager.MarathonResourceManager.getTitleNotStartedTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_resource_manager.MarathonResourceManager"
}

**Additional Topics:** User Interface, Resources and Configuration

### gui.marathon.marathon_resource_manager.MarathonResourceManager.getTitleTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, finishSaleTime, discount)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.marathon.marathon_resource_manager.MarathonResourceManager"
}

**Additional Topics:** User Interface, Resources and Configuration

### gui.marathon.marathon_resource_manager.MarathonState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 10, 
  "attribute_names": [
    "DISABLED", 
    "DISABLED_STATE", 
    "ENABLED_STATE", 
    "FINISHED", 
    "IN_PROGRESS", 
    "NOT_STARTED", 
    "SUSPENDED", 
    "UNKNOWN"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** User Interface, Resources and Configuration

### gui.marathon.marathon_resource_manager.ONE_DAY

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

86400

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface, Resources and Configuration

### gui.marathon.marathon_resource_manager.ONE_HOUR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

3600

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

**Additional Topics:** User Interface, Resources and Configuration

### gui.marathon.marathon_resource_manager.R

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

**Additional Topics:** XML and Game Configuration, User Interface, Resources and Configuration

### gui.marathon.marathon_resource_manager.R_BUYING_PANEL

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

**Additional Topics:** User Interface, XML and Game Configuration, Resources and Configuration

### gui.marathon.marathon_resource_manager.R_TITLE_TOOLTIP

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

**Additional Topics:** XML and Game Configuration, User Interface, Resources and Configuration

### gui.marathon.marathon_resource_manager.getTimeStructInLocal

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (timestamp)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Resources and Configuration

### gui.marathon.marathon_resource_manager.makeTooltip

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (header=, body=, note=, attention=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Resources and Configuration

### gui.marathon.marathon_resource_manager.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Resources and Configuration

## Relationships

- gui.marathon.marathon_resource_manager.MarathonEventIconsData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.marathon.marathon_resource_manager.MarathonEventIconsData - **DECLARES_METHOD** -> gui.marathon.marathon_resource_manager.MarathonEventIconsData._make (Runtime class dictionary)
- gui.marathon.marathon_resource_manager.MarathonEventIconsData - **DECLARES_METHOD** -> gui.marathon.marathon_resource_manager.MarathonEventIconsData._replace (Runtime class dictionary)
- gui.marathon.marathon_resource_manager.MarathonEventIconsData - **DECLARES_PROPERTY** -> gui.marathon.marathon_resource_manager.MarathonEventIconsData.okIcon (Runtime property descriptor)
- gui.marathon.marathon_resource_manager.MarathonEventIconsData - **DECLARES_METHOD** -> gui.marathon.marathon_resource_manager.MarathonEventIconsData._asdict (Runtime class dictionary)
- gui.marathon.marathon_resource_manager.MarathonEventIconsData - **DECLARES_PROPERTY** -> gui.marathon.marathon_resource_manager.MarathonEventIconsData.mapFlagHeaderIcon (Runtime property descriptor)
- gui.marathon.marathon_resource_manager.MarathonEventIconsData - **DECLARES_PROPERTY** -> gui.marathon.marathon_resource_manager.MarathonEventIconsData.iconFlag (Runtime property descriptor)
- gui.marathon.marathon_resource_manager.MarathonEventIconsData - **DECLARES_PROPERTY** -> gui.marathon.marathon_resource_manager.MarathonEventIconsData.tooltipHeader (Runtime property descriptor)
- gui.marathon.marathon_resource_manager.MarathonEventIconsData - **DECLARES_PROPERTY** -> gui.marathon.marathon_resource_manager.MarathonEventIconsData.timeIcon (Runtime property descriptor)
- gui.marathon.marathon_resource_manager.MarathonEventIconsData - **DECLARES_PROPERTY** -> gui.marathon.marathon_resource_manager.MarathonEventIconsData.alertIcon (Runtime property descriptor)
- gui.marathon.marathon_resource_manager.MarathonEventIconsData - **DECLARES_PROPERTY** -> gui.marathon.marathon_resource_manager.MarathonEventIconsData.saleIcon (Runtime property descriptor)
- gui.marathon.marathon_resource_manager.MarathonEventIconsData - **DECLARES_PROPERTY** -> gui.marathon.marathon_resource_manager.MarathonEventIconsData.timeIconGlow (Runtime property descriptor)
- gui.marathon.marathon_resource_manager - **IMPORTS** -> typing (Runtime module namespace reference)
- gui.marathon.marathon_resource_manager.MarathonState - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.marathon.marathon_resource_manager - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.marathon.marathon_resource_manager - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.marathon.marathon_resource_manager - **IMPORTS** -> time (Runtime module namespace reference)
- gui.marathon.marathon_resource_manager.MarathonEventTooltipData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.marathon.marathon_resource_manager.MarathonEventTooltipData - **DECLARES_PROPERTY** -> gui.marathon.marathon_resource_manager.MarathonEventTooltipData.body (Runtime property descriptor)
- gui.marathon.marathon_resource_manager.MarathonEventTooltipData - **DECLARES_PROPERTY** -> gui.marathon.marathon_resource_manager.MarathonEventTooltipData.extraStateDiscount (Runtime property descriptor)
- gui.marathon.marathon_resource_manager.MarathonEventTooltipData - **DECLARES_PROPERTY** -> gui.marathon.marathon_resource_manager.MarathonEventTooltipData.stateEnd (Runtime property descriptor)
- gui.marathon.marathon_resource_manager.MarathonEventTooltipData - **DECLARES_METHOD** -> gui.marathon.marathon_resource_manager.MarathonEventTooltipData._make (Runtime class dictionary)
- gui.marathon.marathon_resource_manager.MarathonEventTooltipData - **DECLARES_PROPERTY** -> gui.marathon.marathon_resource_manager.MarathonEventTooltipData.stateComplete (Runtime property descriptor)
- gui.marathon.marathon_resource_manager.MarathonEventTooltipData - **DECLARES_PROPERTY** -> gui.marathon.marathon_resource_manager.MarathonEventTooltipData.minutesShort (Runtime property descriptor)
- gui.marathon.marathon_resource_manager.MarathonEventTooltipData - **DECLARES_PROPERTY** -> gui.marathon.marathon_resource_manager.MarathonEventTooltipData.header (Runtime property descriptor)
- gui.marathon.marathon_resource_manager.MarathonEventTooltipData - **DECLARES_PROPERTY** -> gui.marathon.marathon_resource_manager.MarathonEventTooltipData.bodyExtraVehicle (Runtime property descriptor)
- gui.marathon.marathon_resource_manager.MarathonEventTooltipData - **DECLARES_METHOD** -> gui.marathon.marathon_resource_manager.MarathonEventTooltipData._asdict (Runtime class dictionary)
- gui.marathon.marathon_resource_manager.MarathonEventTooltipData - **DECLARES_PROPERTY** -> gui.marathon.marathon_resource_manager.MarathonEventTooltipData.extraStateSteps (Runtime property descriptor)
- gui.marathon.marathon_resource_manager.MarathonEventTooltipData - **DECLARES_PROPERTY** -> gui.marathon.marathon_resource_manager.MarathonEventTooltipData.previewInProgress (Runtime property descriptor)
- gui.marathon.marathon_resource_manager.MarathonEventTooltipData - **DECLARES_PROPERTY** -> gui.marathon.marathon_resource_manager.MarathonEventTooltipData.extraStateCompleted (Runtime property descriptor)
- gui.marathon.marathon_resource_manager.MarathonEventTooltipData - **DECLARES_PROPERTY** -> gui.marathon.marathon_resource_manager.MarathonEventTooltipData.bodyExtraSmart (Runtime property descriptor)
- gui.marathon.marathon_resource_manager.MarathonEventTooltipData - **DECLARES_PROPERTY** -> gui.marathon.marathon_resource_manager.MarathonEventTooltipData.hoursShort (Runtime property descriptor)
- gui.marathon.marathon_resource_manager.MarathonEventTooltipData - **DECLARES_PROPERTY** -> gui.marathon.marathon_resource_manager.MarathonEventTooltipData.bodyExtraStyle (Runtime property descriptor)
- gui.marathon.marathon_resource_manager.MarathonEventTooltipData - **DECLARES_PROPERTY** -> gui.marathon.marathon_resource_manager.MarathonEventTooltipData.previewAnnounce (Runtime property descriptor)
- gui.marathon.marathon_resource_manager.MarathonEventTooltipData - **DECLARES_METHOD** -> gui.marathon.marathon_resource_manager.MarathonEventTooltipData._replace (Runtime class dictionary)
- gui.marathon.marathon_resource_manager.MarathonEventTooltipData - **DECLARES_PROPERTY** -> gui.marathon.marathon_resource_manager.MarathonEventTooltipData.stateStart (Runtime property descriptor)
- gui.marathon.marathon_resource_manager.MarathonEventTooltipData - **DECLARES_PROPERTY** -> gui.marathon.marathon_resource_manager.MarathonEventTooltipData.daysShort (Runtime property descriptor)
- gui.marathon.marathon_resource_manager.MarathonEventTooltipData - **DECLARES_PROPERTY** -> gui.marathon.marathon_resource_manager.MarathonEventTooltipData.errorVehType (Runtime property descriptor)
- gui.marathon.marathon_resource_manager.MarathonEventTooltipData - **DECLARES_PROPERTY** -> gui.marathon.marathon_resource_manager.MarathonEventTooltipData.errorBattleType (Runtime property descriptor)
- gui.marathon.marathon_resource_manager.MarathonEventTooltipData - **DECLARES_PROPERTY** -> gui.marathon.marathon_resource_manager.MarathonEventTooltipData.stateProgress (Runtime property descriptor)
- gui.marathon.marathon_resource_manager.MarathonResourceManager - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.marathon.marathon_resource_manager.MarathonResourceManager - **DECLARES_METHOD** -> gui.marathon.marathon_resource_manager.MarathonResourceManager._getTooltips (Runtime class dictionary)
- gui.marathon.marathon_resource_manager.MarathonResourceManager - **DECLARES_METHOD** -> gui.marathon.marathon_resource_manager.MarathonResourceManager._getLabelObject (Runtime class dictionary)
- gui.marathon.marathon_resource_manager.MarathonResourceManager - **DECLARES_METHOD** -> gui.marathon.marathon_resource_manager.MarathonResourceManager._getTitleMakeTooltip (Runtime class dictionary)
- gui.marathon.marathon_resource_manager.MarathonResourceManager - **DECLARES_METHOD** -> gui.marathon.marathon_resource_manager.MarathonResourceManager._getIconsResource (Runtime class dictionary)
- gui.marathon.marathon_resource_manager.MarathonResourceManager - **DECLARES_METHOD** -> gui.marathon.marathon_resource_manager.MarathonResourceManager.getBuyBtnDiscountData (Runtime class dictionary)
- gui.marathon.marathon_resource_manager.MarathonResourceManager - **DECLARES_METHOD** -> gui.marathon.marathon_resource_manager.MarathonResourceManager._getVehiclePreviewBodyString (Runtime class dictionary)
- gui.marathon.marathon_resource_manager.MarathonResourceManager - **DECLARES_METHOD** -> gui.marathon.marathon_resource_manager.MarathonResourceManager._getDateTimeText (Runtime class dictionary)
- gui.marathon.marathon_resource_manager.MarathonResourceManager - **DECLARES_METHOD** -> gui.marathon.marathon_resource_manager.MarathonResourceManager.getHangarFlagTooltip (Runtime class dictionary)
- gui.marathon.marathon_resource_manager.MarathonResourceManager - **DECLARES_METHOD** -> gui.marathon.marathon_resource_manager.MarathonResourceManager._getIcons (Runtime class dictionary)
- gui.marathon.marathon_resource_manager.MarathonResourceManager - **DECLARES_METHOD** -> gui.marathon.marathon_resource_manager.MarathonResourceManager.getEmptyTooltip (Runtime class dictionary)
- gui.marathon.marathon_resource_manager.MarathonResourceManager - **DECLARES_METHOD** -> gui.marathon.marathon_resource_manager.MarathonResourceManager._initialize (Runtime class dictionary)
- gui.marathon.marathon_resource_manager.MarathonResourceManager - **DECLARES_METHOD** -> gui.marathon.marathon_resource_manager.MarathonResourceManager.getHangarFlag (Runtime class dictionary)
- gui.marathon.marathon_resource_manager.MarathonResourceManager - **DECLARES_METHOD** -> gui.marathon.marathon_resource_manager.MarathonResourceManager.getBuyBtnDisabledData (Runtime class dictionary)
- gui.marathon.marathon_resource_manager.MarathonResourceManager - **DECLARES_METHOD** -> gui.marathon.marathon_resource_manager.MarathonResourceManager.getExtraTimeToBuy (Runtime class dictionary)
- gui.marathon.marathon_resource_manager.MarathonResourceManager - **DECLARES_METHOD** -> gui.marathon.marathon_resource_manager.MarathonResourceManager._getTooltipString (Runtime class dictionary)
- gui.marathon.marathon_resource_manager.MarathonResourceManager - **DECLARES_METHOD** -> gui.marathon.marathon_resource_manager.MarathonResourceManager.getTitleTooltip (Runtime class dictionary)
- gui.marathon.marathon_resource_manager.MarathonResourceManager - **DECLARES_METHOD** -> gui.marathon.marathon_resource_manager.MarathonResourceManager.getBuyBtnEnabledData (Runtime class dictionary)
- gui.marathon.marathon_resource_manager.MarathonResourceManager - **DECLARES_METHOD** -> gui.marathon.marathon_resource_manager.MarathonResourceManager.getTitleNotStartedTooltip (Runtime class dictionary)
- gui.marathon.marathon_resource_manager.MarathonResourceManager - **DECLARES_METHOD** -> gui.marathon.marathon_resource_manager.MarathonResourceManager._getResouce (Runtime class dictionary)
- gui.marathon.marathon_resource_manager.MarathonFlagTooltip - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.marathon.marathon_resource_manager.MarathonFlagTooltip - **DECLARES_METHOD** -> gui.marathon.marathon_resource_manager.MarathonFlagTooltip.ProgressHeaderTooltip (Runtime class dictionary)
- gui.marathon.marathon_resource_manager.MarathonFlagTooltip - **DECLARES_METHOD** -> gui.marathon.marathon_resource_manager.MarathonFlagTooltip.TEXT (Runtime class dictionary)
- gui.marathon.marathon_resource_manager.MarathonFlagTooltip - **DECLARES_METHOD** -> gui.marathon.marathon_resource_manager.MarathonFlagTooltip.CountdownHeaderTooltip (Runtime class dictionary)
- gui.marathon.marathon_resource_manager.MarathonFlagTooltip - **DECLARES_METHOD** -> gui.marathon.marathon_resource_manager.MarathonFlagTooltip.COUNTDOWN (Runtime class dictionary)
- gui.marathon.marathon_resource_manager.MarathonFlagTooltip - **DECLARES_METHOD** -> gui.marathon.marathon_resource_manager.MarathonFlagTooltip.SimpleTextHeaderTooltip (Runtime class dictionary)
- gui.marathon.marathon_resource_manager.MarathonFlagTooltip - **DECLARES_METHOD** -> gui.marathon.marathon_resource_manager.MarathonFlagTooltip.BASE (Runtime class dictionary)
- gui.marathon.marathon_resource_manager.MarathonFlagTooltip - **DECLARES_METHOD** -> gui.marathon.marathon_resource_manager.MarathonFlagTooltip.PROGRESS (Runtime class dictionary)
- gui.marathon.marathon_resource_manager.MarathonFlagTooltip - **DECLARES_METHOD** -> gui.marathon.marathon_resource_manager.MarathonFlagTooltip.BaseTooltip (Runtime class dictionary)