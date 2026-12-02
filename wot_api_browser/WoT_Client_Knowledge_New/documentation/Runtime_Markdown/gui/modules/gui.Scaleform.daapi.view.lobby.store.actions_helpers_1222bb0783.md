# gui.Scaleform.daapi.view.lobby.store.actions_helpers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.store.actions_helpers
- **Objects:** 350
- **Updated:** 2026-12-02 11:02:09

## Objects

### gui.Scaleform.daapi.view.lobby.store.actions_helpers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/store/actions_helpers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 85, 
  "attribute_names": [
    "ActionData", 
    "ActionInfo", 
    "BoosterPriceActionInfo", 
    "C11nPriceGroupPriceActionInfo", 
    "CURRENCY_SETTINGS", 
    "ComingSoonActionInfo", 
    "CommonStatsBlockConstructor", 
    "Currency", 
    "DECORATION_SIZES", 
    "DISCOUNT_TYPE", 
    "EconomicsActionsInfo", 
    "EquipmentActionInfo", 
    "EventInfoModel", 
    "GUI_ITEM_TYPE_NAMES", 
    "IEventsCache", 
    "IItemsCache", 
    "IMarathonEventsController", 
    "MONEY_UNDEFINED", 
    "MarathonEventActionInfo", 
    "Money", 
    "OptDeviceActionInfo", 
    "QUESTS", 
    "R", 
    "RES_ICONS", 
    "SLOT_HIGHLIGHT_TYPES", 
    "ShellPriceActionInfo", 
    "TOOLTIPS", 
    "VehPriceActionInfo", 
    "VehRentActionInfo", 
    "_ALL", 
    "_DT", 
    "_MAX_ITEMS_IN_TABLE", 
    "_MODIFIERS_DICT", 
    "_MULTIPLIER", 
    "_PARAM_TO_IMG_DICT", 
    "_PREMIUM_PACKET", 
    "_PRIORITY_FOR_FUTURE_ACTION", 
    "_VEHICLE_NATION_ICON_PATH", 
    "_getCurrencySetting", 
    "_gold_bonus_list", 
    "_ms", 
    "_parseAction", 
    "absolute_import", 
    "backport", 
    "constants", 
    "contexts", 
    "dependency", 
    "division", 
    "formatCreditPrice", 
    "formatCreditPriceBig", 
    "formatCreditPriceNormalCard", 
    "formatGoldPrice", 
    "formatGoldPriceBig", 
    "formatGoldPriceNormalCard", 
    "formatMultiplierValue", 
    "formatPercentValue", 
    "formatStrDiscount", 
    "formatVehicleLevel", 
    "formatters", 
    "getActionInfoData", 
    "getAnnouncedActionInfo", 
    "getDecoration", 
    "getEconomicalStatsDict", 
    "getModifierObj", 
    "getTypeBigIconPath", 
    "getTypeSmallIconPath", 
    "i18n", 
    "icons", 
    "namedtuple", 
    "nations", 
    "operator", 
    "param_formatter", 
    "params_helper", 
    "quest_settings", 
    "text_styles", 
    "time", 
    "time_utils", 
    "viewitems", 
    "viewvalues"
  ]
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 45, 
  "attribute_names": [
    "_ActionInfo__modifyName", 
    "_formatFinishTime", 
    "_formatPriceIcon", 
    "_formatRentPriceIcon", 
    "_getActiveDateTimeString", 
    "_getActiveTimeDateText", 
    "_getAdditionalDescriptionData", 
    "_getAutoDescription", 
    "_getAutoDescriptionData", 
    "_getButtonName", 
    "_getFullDescription", 
    "_getMaxDiscount", 
    "_getPackedDiscounts", 
    "_getShortDescription", 
    "_showTimerIco", 
    "getActionBtnLabel", 
    "getActionTime", 
    "getAdditionalDescription", 
    "getAutoDescription", 
    "getBattleQuestsInfo", 
    "getComingSoonDescription", 
    "getDiscount", 
    "getExactFinishTime", 
    "getExactStartTime", 
    "getExtraData", 
    "getFinishTime", 
    "getID", 
    "getIsNew", 
    "getLinkBtnLabel", 
    "getMaxDiscountValue", 
    "getPicture", 
    "getStartTime", 
    "getTableData", 
    "getTitle", 
    "getTooltipInfo", 
    "getTriggerChainID", 
    "isAvailable", 
    "isCompleted", 
    "isDiscountVisible", 
    "isOutOfDate", 
    "setComposition", 
    "visualPriority"
  ], 
  "bases": [
    "gui.server_events.events_helpers.EventInfoModel"
  ]
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo._ActionInfo__modifyName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stepName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo._formatFinishTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo._formatPriceIcon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo._formatRentPriceIcon

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo._getActiveDateTimeString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo._getActiveTimeDateText

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo._getAdditionalDescriptionData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo._getAutoDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stepName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo._getAutoDescriptionData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo._getButtonName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, stepName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo._getFullDescription

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo._getMaxDiscount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo._getPackedDiscounts

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo._getShortDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, stepName, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo._showTimerIco

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo.getActionBtnLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo.getActionTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo.getAdditionalDescription

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo.getAutoDescription

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo.getBattleQuestsInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo.getComingSoonDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo.getDiscount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo.getExactFinishTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo.getExactStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo.getExtraData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo.getFinishTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo.getID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo.getIsNew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo.getLinkBtnLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo.getMaxDiscountValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo.getPicture

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo.getStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo.getTableData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo.getTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo.getTooltipInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo.getTriggerChainID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo.isAvailable

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo.isCompleted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo.isDiscountVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo.isOutOfDate

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo.setComposition

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, compositionType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo.visualPriority

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": true, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.BoosterPriceActionInfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_BoosterPriceActionInfo__sortBoosters", 
    "getAdditionalDescription", 
    "getTableData", 
    "getTriggerChainID"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.BoosterPriceActionInfo._BoosterPriceActionInfo__sortBoosters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.BoosterPriceActionInfo"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.BoosterPriceActionInfo.getAdditionalDescription

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.BoosterPriceActionInfo"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.BoosterPriceActionInfo.getTableData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.BoosterPriceActionInfo"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.BoosterPriceActionInfo.getTriggerChainID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.BoosterPriceActionInfo"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.C11nPriceGroupPriceActionInfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "getAdditionalDescription", 
    "getPicture", 
    "getTableData", 
    "getTriggerChainID"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo"
  ]
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.C11nPriceGroupPriceActionInfo.getAdditionalDescription

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.C11nPriceGroupPriceActionInfo"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.C11nPriceGroupPriceActionInfo.getPicture

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.C11nPriceGroupPriceActionInfo"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.C11nPriceGroupPriceActionInfo.getTableData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.C11nPriceGroupPriceActionInfo"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.C11nPriceGroupPriceActionInfo.getTriggerChainID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.C11nPriceGroupPriceActionInfo"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.ComingSoonActionInfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_getParamName", 
    "_getStartTime", 
    "getActionBtnLabel", 
    "getActionTime", 
    "getAdditionalDescription", 
    "getAutoDescription", 
    "getBattleQuestsInfo", 
    "getComingSoonDescription", 
    "getDiscount", 
    "getFinishTime", 
    "getID", 
    "getIsNew", 
    "getLinkBtnLabel", 
    "getPicture", 
    "getStartTime", 
    "getTitle", 
    "getTooltipInfo", 
    "getTriggerChainID"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo"
  ]
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.ComingSoonActionInfo._getParamName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.ComingSoonActionInfo"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.ComingSoonActionInfo._getStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.ComingSoonActionInfo"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.ComingSoonActionInfo.getActionBtnLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.ComingSoonActionInfo"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.ComingSoonActionInfo.getActionTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.ComingSoonActionInfo"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.ComingSoonActionInfo.getAdditionalDescription

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.ComingSoonActionInfo"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.ComingSoonActionInfo.getAutoDescription

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.ComingSoonActionInfo"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.ComingSoonActionInfo.getBattleQuestsInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.ComingSoonActionInfo"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.ComingSoonActionInfo.getComingSoonDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.ComingSoonActionInfo"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.ComingSoonActionInfo.getDiscount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.ComingSoonActionInfo"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.ComingSoonActionInfo.getFinishTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.ComingSoonActionInfo"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.ComingSoonActionInfo.getID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.ComingSoonActionInfo"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.ComingSoonActionInfo.getIsNew

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.ComingSoonActionInfo"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.ComingSoonActionInfo.getLinkBtnLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.ComingSoonActionInfo"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.ComingSoonActionInfo.getPicture

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.ComingSoonActionInfo"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.ComingSoonActionInfo.getStartTime

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.ComingSoonActionInfo"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.ComingSoonActionInfo.getTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.ComingSoonActionInfo"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.ComingSoonActionInfo.getTooltipInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.ComingSoonActionInfo"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.ComingSoonActionInfo.getTriggerChainID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.ComingSoonActionInfo"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.CommonStatsBlockConstructor

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "PARAMS", 
    "_CommonStatsBlockConstructor__CONDITIONAL_PARAMS", 
    "_CommonStatsBlockConstructor__OVERRIDED_PARAM_NAMES", 
    "_CommonStatsBlockConstructor__getHighlightedParams", 
    "_CommonStatsBlockConstructor__getShownParameters", 
    "construct"
  ], 
  "bases": [
    "gui.shared.tooltips.vehicle.VehicleTooltipBlockConstructor"
  ]
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.CommonStatsBlockConstructor._CommonStatsBlockConstructor__getHighlightedParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.CommonStatsBlockConstructor"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.CommonStatsBlockConstructor._CommonStatsBlockConstructor__getShownParameters

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, paramsDict)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.CommonStatsBlockConstructor"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.CommonStatsBlockConstructor.construct

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.CommonStatsBlockConstructor"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.DISCOUNT_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "CREDITS", 
    "CRYSTAL", 
    "EVENT_COIN", 
    "FREE_XP", 
    "GOLD", 
    "MULTIPLIER", 
    "PERCENT", 
    "TRADE_IN_PERCENT", 
    "XP"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.EconomicsActionsInfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_EconomicsActionsInfo__getExchangeRateBonusIco", 
    "_EconomicsActionsInfo__handleWinXPFactorMode", 
    "_getAdditionalDescriptionData", 
    "_getAutoDescriptionData", 
    "getActionBtnLabel", 
    "getDiscount", 
    "getLinkBtnLabel", 
    "getTriggerChainID", 
    "isDiscountVisible"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo"
  ]
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.EconomicsActionsInfo._EconomicsActionsInfo__getExchangeRateBonusIco

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.EconomicsActionsInfo"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.EconomicsActionsInfo._EconomicsActionsInfo__handleWinXPFactorMode

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.EconomicsActionsInfo"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.EconomicsActionsInfo._getAdditionalDescriptionData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.EconomicsActionsInfo"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.EconomicsActionsInfo._getAutoDescriptionData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.EconomicsActionsInfo"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.EconomicsActionsInfo.getActionBtnLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.EconomicsActionsInfo"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.EconomicsActionsInfo.getDiscount

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.EconomicsActionsInfo"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.EconomicsActionsInfo.getLinkBtnLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.EconomicsActionsInfo"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.EconomicsActionsInfo.getTriggerChainID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.EconomicsActionsInfo"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.EconomicsActionsInfo.isDiscountVisible

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.EconomicsActionsInfo"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.EquipmentActionInfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "getAdditionalDescription", 
    "getTableData", 
    "getTriggerChainID"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo"
  ]
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.EquipmentActionInfo.getAdditionalDescription

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.EquipmentActionInfo"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.EquipmentActionInfo.getTableData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.EquipmentActionInfo"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.EquipmentActionInfo.getTriggerChainID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.EquipmentActionInfo"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.EventInfoModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "NO_BONUS_COUNT", 
    "_getActiveDateTimeString", 
    "_getDailyProgressResetTimeUTC", 
    "_getDateTimeString", 
    "_getStatus", 
    "_getTillTimeString", 
    "_getWeeklyProgressResetTimeUTC", 
    "getDailyProgressResetTimeDelta", 
    "getTimerMsg"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.EventInfoModel._getActiveDateTimeString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.EventInfoModel"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.EventInfoModel._getDailyProgressResetTimeUTC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.EventInfoModel"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.EventInfoModel._getDateTimeString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, timeValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.EventInfoModel"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.EventInfoModel._getStatus

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.EventInfoModel"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.EventInfoModel._getTillTimeString

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, timeValue)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.EventInfoModel"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.EventInfoModel._getWeeklyProgressResetTimeUTC

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.EventInfoModel"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.EventInfoModel.getDailyProgressResetTimeDelta

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.EventInfoModel"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.EventInfoModel.getTimerMsg

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.EventInfoModel"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 67, 
  "attribute_names": [
    "clear", 
    "dailyQuests", 
    "fini", 
    "getActionEntities", 
    "getActions", 
    "getActiveQuests", 
    "getAdvisableQuests", 
    "getAffectedAction", 
    "getAllEvents", 
    "getAllQuests", 
    "getAnnouncedActions", 
    "getBalancedSquadBounds", 
    "getBattleQuests", 
    "getBoosterAction", 
    "getCompensation", 
    "getCurrentEvents", 
    "getDailyEpicQuest", 
    "getDailyQuests", 
    "getEconomicsAction", 
    "getEvents", 
    "getFutureEvents", 
    "getGroups", 
    "getHiddenQuests", 
    "getItemAction", 
    "getLobbyHeaderTabCounter", 
    "getLockedPersonalMissions", 
    "getLockedQuestTypes", 
    "getMotiveQuests", 
    "getPersonalMissions", 
    "getPremiumQuests", 
    "getProgressiveReward", 
    "getQuestByID", 
    "getQuests", 
    "getQuestsByIDs", 
    "getQuestsByTokenBonus", 
    "getQuestsByTokenRequirement", 
    "getQuestsDossierBonuses", 
    "getRankedQuests", 
    "getRentAction", 
    "getSquadBonusLevelDistance", 
    "getSquadPenaltyLevelDistance", 
    "getSquadXPFactor", 
    "getSquadZeroBonuses", 
    "getUngroupedBasicQuestByID", 
    "getWeeklyQuests", 
    "hasQuestDelayedRewards", 
    "init", 
    "isBalancedSquadEnabled", 
    "isSquadXpFactorsEnabled", 
    "isStarted", 
    "onEventsVisited", 
    "onPMSyncCompleted", 
    "onPersonalQuestsVisited", 
    "onProfileVisited", 
    "onProgressUpdated", 
    "onSyncCompleted", 
    "onSyncStarted", 
    "prefetcher", 
    "questsProgress", 
    "start", 
    "stop", 
    "update", 
    "waitForSync"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache"
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.IItemsCache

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

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.IItemsCache.compatVehiclesCache

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.IItemsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.IItemsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.IItemsCache.items

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.IItemsCache.onDisconnected

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.IItemsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.IItemsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.IItemsCache"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.IMarathonEventsController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "addMarathon", 
    "delMarathon", 
    "doesShowAnyMissionsTab", 
    "getFirstEnabledMarathon", 
    "getMarathon", 
    "getMarathons", 
    "getPrefix", 
    "getPrimaryMarathon", 
    "getQuestsData", 
    "getTokensData", 
    "getVisibleInPostBattleQuests", 
    "isAnyActive", 
    "onFlagUpdateNotify", 
    "onMarathonDataChanged", 
    "onVehicleReceived"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.IMarathonEventsController.addMarathon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.IMarathonEventsController"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.IMarathonEventsController.getFirstEnabledMarathon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.IMarathonEventsController"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.IMarathonEventsController.getMarathons

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.IMarathonEventsController"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.IMarathonEventsController.getTokensData

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.IMarathonEventsController"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.IMarathonEventsController.isAnyActive

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.IMarathonEventsController"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.R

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

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29672, 
  "attribute_names": [
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_BG", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_TOP_BG", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_CURTAIN_TOP_BG_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_RECTANGLE", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_RECTANGLE_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACK", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACKGROUND", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_BACK_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_LINES", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_LARGE", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_MEDIUM", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_REWARDS_RIBBONREGULAR_SMALL", 
    "MAPS_ICONS_ACCOUNT_COMPLETION_TOOLTIPS_RIBBON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_OVERLAY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_OVERLAY_HIGHLIGHTED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BADGE_PLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X1_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X1_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X2_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X2_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X3_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X3_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X4_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X4_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X5_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BACKGROUND_X5_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X1", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X3_WOTPLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X4", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_440_X5", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X1", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X4", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_600_X5", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_BONUS_DISABLED_340", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_BONUS_XP_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_CARDS_DISABLED_PATTERN", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_BACKGROUND", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_DIVIDERDOTTY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_ITEM_RECIEVED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_NOPREMIUM", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_PLUS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DAILY_EXPERIENCE_WOTPLUS_ACTIVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_DASHBOARD", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_BG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_BG_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_ICON_COOLDOWN_SLOT", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_LOCK_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_ACTIVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_CHANGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_COOLDOWN", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_DISABLED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_PREMIUM_LOCKED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_PREMIUM_LOCKED_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_WOTPLUS_LOCKED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_EXCLUDED_MAPS_SLOT_WOTPLUS_LOCKED_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_ICON_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PARENTAL_CONTROL_FLASH", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PARENTAL_CONTROL_PARENTAL_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_BACKGROUND_365", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_BACKGROUND_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_CHECK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PERSONAL_DOG_TAG_GLOW_ORANGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PLAYER_SUBSCRIPTIONS_BACKGROUND_250X65", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PLAYER_SUBSCRIPTIONS_BACKGROUND_360X80", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_CREDITS_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_CREDITS_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_EXP_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_EXP_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_SQUAD_32", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_ICON_SQUAD_48", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_366", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_GLOW_366", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BACKGROUND_GLOW_520", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_218X206", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_256X242", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_325X292", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_360X330", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_GLOW_325X292", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_BADGE_GLOW_360X330", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_PREMIUM_SEPARATOR", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_CREDIT_RESERVE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_EXCLUDE_MAP_SLOT", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_EXPERIENCE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_PLATOON_BONUS_CREDITS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_ACCOUNT_UPGRADE_PREMIUM_MISSIONS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_BACKGROUND_250", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_BACKGROUND_360", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_COMPLETED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_DISABLED", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_PREMIUM_MISSIONS_MISSION_INPROGRESS", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_BG_DEFAULT_LARGE", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_BG_DEFAULT_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_CARD_CORNER", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DISABLED_GLOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DIVIDER_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_DIVIDER_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ERROR_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_FREEXP_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_250X340_OFF02", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_250X340_OFF03", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_360X398_0FF2", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_GOLD_RESERVE_360X398_0FF3", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_HOVER_OVERLAY", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_CHECK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK_BIG", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_ICON_LOCK_SMALL", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_LOCKED_GLOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_WOTPLUS_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_RESERVE_STOCK_WOTPREMIUM_ICON", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SPINNER", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SUFFIX_SHADOW", 
    "MAPS_ICONS_ACCOUNT_DASHBOARD_SUFFIX_SHADOW_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_ACHIEVEMENTS_POINT", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_ACHIEVEMENTS_POINT_BIG", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_CUP_S580X800", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_CUP_S930X1280", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_MAINBACKGROUND", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_PARTICLES_CUP_LIGHT", 
    "MAPS_ICONS_ACHIEVEMENTS_ACHIEVEMENTSPAGE_PARTICLES_TEXT_GLOW", 
    "MAPS_ICONS_ACHIEVEMENTS_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_BG_SUMMARY", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_ARROW", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_CATALOGBACKGROUND", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_CHECK", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_CLOSE", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_CUP", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_PLUS", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_PLUS_EXTRA_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_PLUS_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_POINTS_REWARD_ICON_48", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_POINTS_REWARD_ICON_64", 
    "MAPS_ICONS_ACHIEVEMENTS_CATALOG_POINTS_REWARD_ICON_80", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_ARROW", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_ARROW_BIG", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_ARROW_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_SERIES", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_SIMPLE", 
    "MAPS_ICONS_ACHIEVEMENTS_COUNTER_STAGES", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_CONFIRM_ALERT_GLOW", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_CONFIRM_GLOW", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_CONFIRM_INFO_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_DASHED_BORDER_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_DASHED_BORDER_MEDIUM", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_DASHED_BORDER_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBON", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_BLACK_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_BLACK_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_BLACK_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GOLD_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GOLD_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GOLD_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GREEN_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GREEN_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_GREEN_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_PURPLE_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_PURPLE_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_PURPLE_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_RED_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_RED_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_RED_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_SILVER_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_SILVER_NORMAL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBONS_SILVER_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBON_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_RIBBON_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_TIP", 
    "MAPS_ICONS_ACHIEVEMENTS_EDIT_TIP_LARGE", 
    "MAPS_ICONS_ACHIEVEMENTS_INFO_ICON", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_BACKGROUND", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_EDITING", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_GODRAYS", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_POPUP_NOTIFICATION_ACHIEVEMENT_FIRST_ENTRY_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_POPUP_NOTIFICATION_ACHIEVEMENT_FIRST_ENTRY_WITHOUT_WTR_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_RATING_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_SYS_NOTIFICATION_ACHIEVEMENT_FIRST_ENTRY_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_MESSENGER_SYS_NOTIFICATION_ACHIEVEMENT_FIRST_ENTRY_WITHOUT_WTR_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_NOTIFICATION_BACKGROUND_TROPHY", 
    "MAPS_ICONS_ACHIEVEMENTS_NOTIFICATION_CLOSE", 
    "MAPS_ICONS_ACHIEVEMENTS_NOTIFICATION_CLOSE_HOVER", 
    "MAPS_ICONS_ACHIEVEMENTS_NOTIFICATION_PATTERN", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_0_0", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_180X180_WOTPR", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_24X24_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_0_0", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_280X280_WOTPR", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_0_0", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_360X360_WOTPR", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_0_0", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_1_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_1_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_1_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_2_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_2_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_2_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_3_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_3_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_3_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_4_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_4_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_4_3", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_5_1", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_5_2", 
    "MAPS_ICONS_ACHIEVEMENTS_RATING_80X80_RATING_5_3", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_BG", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_COLLECTOR20_WING_LEFT_MEDIUM", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_COLLECTOR20_WING_LEFT_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_COLLECTOR20_WING_RIGHT_MEDIUM", 
    "MAPS_ICONS_ACHIEVEMENTS_REWARDVIEW_COLLECTOR20_WING_RIGHT_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_ARROW_RIGHT", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_ARROW_RIGHT_ACTIVE", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_ARROW_RIGHT_HOVER", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_BACKGROUND_ICON", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_CHECKMARK_ICON", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_CUSTOMIZATION_ICON", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_CUSTOMIZATION_ICON_SMALL", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_DOG_TAG_FRAME_SEQUENCE_0", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_DOG_TAG_FRAME_SEQUENCE_1", 
    "MAPS_ICONS_ACHIEVEMENTS_SUMMARY_DOG_TAG_FRAME_SEQUENCE_2"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.boosterBigIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.boosterIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.boosterQualitySourcePath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.boosterTTBigIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS"
}

**Additional Topics:** Equipment and Consumables

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.get128ConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.get128DecorConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.get90ConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getAlliance17x19Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getAlliance32x32Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getAlliance32x32InactiveIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getAlliance54x54Icon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getAllianceGoldIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getAllianceIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getAwardBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getAwardsCarouselIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getBadgeHighlightIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getBadgeIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getBadgeStripIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getBlueprintFragment

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getBlueprintTooltipLayout

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, totalParts)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getBonusHighlight

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getBonusOverlay

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getBusterSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getColorSettingsFilterImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, filterName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getContactStatusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getCrewBookIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getCustomActionImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, itemTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getCustomizationIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getDefaultLeagueIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getEpicAchievementIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getEpicRandomBattleLoadingTipImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tipNum)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getEventBoardBadgesGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, groupNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getEventBoardBattleNum

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, cardinality)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getEventBoardBg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getEventBoardGroup

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, groupNumber)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getEventBoardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, icon)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getEventBoardNationFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getEventBoardNationTankFlagIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getEventBoardPlace

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, number)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getEventBoardRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getEventBoardSignificative

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, param, method)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getEventBoardTank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehicle)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getEventBoardVehicleClass

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getEventBoardVehicleLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getExchangeRateBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getFilterLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getFilterNation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getFilterVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, vehType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getFreesSheetImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchID, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getItemBonus16x16

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getItemBonus42x42

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getLevelIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, level)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getLootBoxBonusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, lootBoxType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getMapPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, geometryName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getMasteryLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, masteryLevel)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getNationEmblemIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getParamsTooltipIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, iconType, iconName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getPawnedSheetImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, branchID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getPersonalMissionOperation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getPersonalMissionOperationImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getPersonalMissionOperationState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getPersonalMissionOperationTile

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getPersonalMissionVehicleAwardImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getPersonalMissionVehicleImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getPersonalMissionVehiclePathsImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getPersonalMissionVehiclePathsSmallImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getPersonalMissionVehicleSmallImg

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, id)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS"
}

**Additional Topics:** Missions and Objectives

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getPrebattleConditionIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, conditionName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getPremiumBonusesSmallIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS"
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getPremiumDaysAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, type, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS"
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getQuestDecoration

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, decorationId)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getRentVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getResource

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getSeasonBGImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getSeasonImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getSeasonShineImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, season)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getSpecialIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getTokenImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, style)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getTokenUndefinedImage

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getTooltipFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getTradeInNationFlag

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, nation)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getUniqueVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, vehName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getVehicleAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getVehicleTypeBigIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type, isElite)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getVehicleTypeVPanelIconPath

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, type)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.hasPremiumDaysAwardIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, size, type, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS"
}

**Additional Topics:** Store and Purchases

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.maps_icons_battleloading_tips

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.maps_icons_quests_tiles

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.maps_icons_vehicletypes_all_png

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.maps_icons_vehicletypes_elite_all_png

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.maps_icons_vehicletypes_gold

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.pingStatusIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, status, color_blind)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.questsStateIconOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, state)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.vehicleTypeInactiveOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.vehicleTypeOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.vehicleTypeSilverOutline

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.SLOT_HIGHLIGHT_TYPES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "BATTLE_BOOSTER", 
    "BATTLE_BOOSTER_BIG", 
    "BATTLE_BOOSTER_CREW_REPLACE", 
    "BATTLE_BOOSTER_CREW_REPLACE_BIG", 
    "BATTLE_BOOSTER_NAME", 
    "BUILT_IN_EQUIPMENT", 
    "BUILT_IN_EQUIPMENT_BIG", 
    "EQUIPMENT_MODERNIZED", 
    "EQUIPMENT_MODERNIZED_BIG", 
    "EQUIPMENT_PLUS", 
    "EQUIPMENT_PLUS_BIG", 
    "EQUIPMENT_TROPHY", 
    "EQUIPMENT_TROPHY_BASIC", 
    "EQUIPMENT_TROPHY_BASIC_BIG", 
    "EQUIPMENT_TROPHY_BIG", 
    "EQUIPMENT_TROPHY_UPGRADED", 
    "EQUIPMENT_TROPHY_UPGRADED_BIG", 
    "NO_HIGHLIGHT", 
    "OPTIONAL_DEVICE_NAME", 
    "TOOLTIP_BIG_HIGHLIGHT_PADDING_LEFT", 
    "TOOLTIP_BIG_HIGHLIGHT_PADDING_TOP", 
    "TOOLTIP_BIG_OVERLAY_PADDING_LEFT", 
    "TOOLTIP_BIG_OVERLAY_PADDING_TOP", 
    "TOOLTIP_BUILD_IN_180_X_135_OVERLAY_PADDING_LEFT", 
    "TOOLTIP_BUILD_IN_180_X_135_OVERLAY_PADDING_TOP", 
    "TOOLTIP_HIGHLIGHT_PADDING_LEFT", 
    "TOOLTIP_HIGHLIGHT_PADDING_TOP", 
    "TOOLTIP_OVERLAY_PADDING_LEFT", 
    "TOOLTIP_OVERLAY_PADDING_TOP"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4800, 
  "attribute_names": [
    "ACCOUNTCOMPLETIONHANGAR_SIMPLE_TEXT", 
    "ACCOUNTCOMPLETIONHANGAR_SIMPLE_TITLE", 
    "ACCOUNTCOMPLETION_EMAIL_TITLETOOLTIP", 
    "ACHIEVEMENT_ACHIEVEDON", 
    "ACHIEVEMENT_ACTION_UNAVAILABLE_DESCR", 
    "ACHIEVEMENT_ACTION_UNAVAILABLE_TITLE", 
    "ACHIEVEMENT_ALLACHIEVEMENTS", 
    "ACHIEVEMENT_ATTR_COUNTER_HEADER", 
    "ACHIEVEMENT_ATTR_DEGREE_HEADER", 
    "ACHIEVEMENT_ATTR_RECORD_HEADER", 
    "ACHIEVEMENT_ATTR_SMALL_HEADER", 
    "ACHIEVEMENT_ATTR_VEHICLERECORD_HEADER", 
    "ACHIEVEMENT_CLOSETORECORD", 
    "ACHIEVEMENT_CURRENTDEGREE", 
    "ACHIEVEMENT_CUSTOM_NOTENOUGH", 
    "ACHIEVEMENT_HISTORYDESCRIPTIONHEADER", 
    "ACHIEVEMENT_ISNOTINDOSSIER", 
    "ACHIEVEMENT_MARKSONGUNCOUNT", 
    "ACHIEVEMENT_MARKSONGUN_NOTINDOSSIER", 
    "ACHIEVEMENT_NEWRECORD", 
    "ACHIEVEMENT_PARAMS_ACHIEVESLEFT", 
    "ACHIEVEMENT_PARAMS_BATTLESLEFT", 
    "ACHIEVEMENT_PARAMS_CAPTUREPOINTSLEFT", 
    "ACHIEVEMENT_PARAMS_DAMAGELEFT", 
    "ACHIEVEMENT_PARAMS_DROPPOINTSLEFT", 
    "ACHIEVEMENT_PARAMS_FORTDEFRESLEFT", 
    "ACHIEVEMENT_PARAMS_HEROESLEFT", 
    "ACHIEVEMENT_PARAMS_LEFT1", 
    "ACHIEVEMENT_PARAMS_LEFT2", 
    "ACHIEVEMENT_PARAMS_LEFT3", 
    "ACHIEVEMENT_PARAMS_LEFT4", 
    "ACHIEVEMENT_PARAMS_MAXAIMERSERIES", 
    "ACHIEVEMENT_PARAMS_MAXDEATHTRACKWINSERIES", 
    "ACHIEVEMENT_PARAMS_MAXDIEHARDSERIES", 
    "ACHIEVEMENT_PARAMS_MAXEFC2016WINSERIES", 
    "ACHIEVEMENT_PARAMS_MAXINVINCIBLESERIES", 
    "ACHIEVEMENT_PARAMS_MAXKILLINGSERIES", 
    "ACHIEVEMENT_PARAMS_MAXPIERCINGSERIES", 
    "ACHIEVEMENT_PARAMS_MAXRELIABLECOMRADESERIES", 
    "ACHIEVEMENT_PARAMS_MAXSNIPERSERIES", 
    "ACHIEVEMENT_PARAMS_MAXTACTICALBREAKTHROUGHSERIES", 
    "ACHIEVEMENT_PARAMS_MAXVICTORYMARCHSERIES", 
    "ACHIEVEMENT_PARAMS_MAXWFC2014WINSERIES", 
    "ACHIEVEMENT_PARAMS_NO_CLASS_ACHIEVEMENT_LEFT", 
    "ACHIEVEMENT_PARAMS_PAIRWINSLEFT", 
    "ACHIEVEMENT_PARAMS_QUESTSLEFT", 
    "ACHIEVEMENT_PARAMS_RECRUITSLEFT", 
    "ACHIEVEMENT_PARAMS_STEPSLEFT", 
    "ACHIEVEMENT_PARAMS_TANKWOMENLEFT", 
    "ACHIEVEMENT_PARAMS_VEHICLES", 
    "ACHIEVEMENT_PARAMS_VEHICLESLEFT", 
    "ACHIEVEMENT_PARAMS_VEHICLESTAKEPART", 
    "ACHIEVEMENT_PARAMS_VEHICLESTOBUY", 
    "ACHIEVEMENT_PARAMS_VEHICLESTOHAVEINGARAGE", 
    "ACHIEVEMENT_PARAMS_VEHICLESTOKILL", 
    "ACHIEVEMENT_PARAMS_VEHICLESTORESEARCH", 
    "ACHIEVEMENT_PARAMS_WINPOINTSLEFT", 
    "ACHIEVEMENT_PARAMS_WINSLEFT", 
    "ACHIEVEMENT_RECORDONVEHICLE", 
    "ACTIONPRICE_ACTIONNAME", 
    "ACTIONPRICE_ACTIONNAMESLOT", 
    "ACTIONPRICE_BODY", 
    "ACTIONPRICE_BODY_FRONTLINE", 
    "ACTIONPRICE_BODY_FRONTLINE_WITH_SSE", 
    "ACTIONPRICE_BODY_SLOT", 
    "ACTIONPRICE_BUYPRICE_ACTIONPRICE", 
    "ACTIONPRICE_BUYPRICE_DEFAULTPRICE", 
    "ACTIONPRICE_CHANGEPRICE_BODY", 
    "ACTIONPRICE_CHANGEPRICE_HEADER", 
    "ACTIONPRICE_EXCHANGE_BODY", 
    "ACTIONPRICE_EXCHANGE_CURRENCYOR", 
    "ACTIONPRICE_EXCHANGE_HEADER", 
    "ACTIONPRICE_FORACTION", 
    "ACTIONPRICE_HEADER", 
    "ACTIONPRICE_RENTCOMPENSATION", 
    "ACTIONPRICE_RENTPRICE_1DAY", 
    "ACTIONPRICE_RENTPRICE_3DAY", 
    "ACTIONPRICE_RENTPRICE_DAYS", 
    "ACTIONPRICE_RENTPRICE_DEFAULTPRICE", 
    "ACTIONPRICE_SELL_BODY", 
    "ACTIONPRICE_SELL_BODY_SIMPLE", 
    "ACTIONPRICE_SELL_HEADER", 
    "ACTIONPRICE_SELL_TYPE_BOOSTERS", 
    "ACTIONPRICE_SELL_TYPE_EQUIPMENT", 
    "ACTIONPRICE_SELL_TYPE_MODULE", 
    "ACTIONPRICE_SELL_TYPE_OPTIONALDEVICE", 
    "ACTIONPRICE_SELL_TYPE_SHELL", 
    "ACTIONPRICE_SELL_TYPE_VEHICLE", 
    "ACTIONPRICE_SEVERALACTIONS", 
    "ACTIONPRICE_SEVERALACTIONS_ACTION", 
    "ACTIONPRICE_SEVERALACTIONS_PERSONAL", 
    "ADDITIONALREWARDS_CREDITS", 
    "ADDITIONALREWARDS_CRYSTAL", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_3D_STYLE", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_ATTACHMENT", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_CAMOUFLAGE", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_DECAL", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_EMBLEM", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_INSCRIPTION", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_MODIFICATION", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_PAINT", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_PROGRESSIONSTYLE", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_PROJECTIONDECAL", 
    "ADDITIONALREWARDS_CUSTOMIZATIONS_STYLE", 
    "ADDITIONALREWARDS_DOSSIER_ACHIEVEMENT", 
    "ADDITIONALREWARDS_DOSSIER_BADGE", 
    "ADDITIONALREWARDS_FREEXP", 
    "ADDITIONALREWARDS_GOLD", 
    "ADDITIONALREWARDS_LEVELHEADER", 
    "ADDITIONALREWARDS_PREMIUM", 
    "ADDITIONALREWARDS_PREMIUM_PLUS", 
    "ADDITIONALREWARDS_TANKMENXP", 
    "ADDITIONALREWARDS_XP", 
    "ADVANCED_ADDITIONALINVISIBILITYDEVICE", 
    "ADVANCED_AIMINGSTABILIZER", 
    "ADVANCED_ANTIFRAGMENTATIONLINING", 
    "ADVANCED_ARMOR_PIERCING", 
    "ADVANCED_ARMOR_PIERCING_CR", 
    "ADVANCED_ARMOR_PIERCING_CR_NOT_PIERCING_DAMAGE", 
    "ADVANCED_ARMOR_PIERCING_CR_TRAY", 
    "ADVANCED_ARMOR_PIERCING_NOT_PIERCING_DAMAGE", 
    "ADVANCED_ARMOR_PIERCING_TRAY", 
    "ADVANCED_AUTOEXTINGUISHERS", 
    "ADVANCED_CAMOUFLAGENET", 
    "ADVANCED_COATEDOPTICS", 
    "ADVANCED_COMMANDER", 
    "ADVANCED_COMMANDERSVIEW", 
    "ADVANCED_DEMOUNTKIT_COMMON", 
    "ADVANCED_DRIVER", 
    "ADVANCED_ECONOMYBONDS", 
    "ADVANCED_ECONOMYCONVERTEXP", 
    "ADVANCED_ECONOMYCREDITS", 
    "ADVANCED_ECONOMYGOLD", 
    "ADVANCED_ECONOMYPREMIUM", 
    "ADVANCED_ECONOMYPREMIUM_HEADER", 
    "ADVANCED_ECONOMYTANKEXPERIENCE", 
    "ADVANCED_ENHANCEDAIMDRIVES", 
    "ADVANCED_ENUM", 
    "ADVANCED_EQUIPMENT", 
    "ADVANCED_EXCELLENTFUEL", 
    "ADVANCED_EXTRAHEALTHRESERVE", 
    "ADVANCED_GAMEMODERANDOM", 
    "ADVANCED_GAMEMODESPECIAL", 
    "ADVANCED_GAMEMODESTRONGHOLD", 
    "ADVANCED_GAMEMODETEAM", 
    "ADVANCED_GAMEMODETRAINING", 
    "ADVANCED_GROUSERS", 
    "ADVANCED_GUNNER", 
    "ADVANCED_HANDEXTINGUISHERS", 
    "ADVANCED_HEADER_SHELLTYPE_ARMOR_PIERCING", 
    "ADVANCED_HEADER_SHELLTYPE_ARMOR_PIERCING_CR", 
    "ADVANCED_HEADER_SHELLTYPE_ENUM", 
    "ADVANCED_HEADER_SHELLTYPE_HIGH_EXPLOSIVE", 
    "ADVANCED_HEADER_SHELLTYPE_HOLLOW_CHARGE", 
    "ADVANCED_HIGH_EXPLOSIVE", 
    "ADVANCED_HIGH_EXPLOSIVE_MODERN", 
    "ADVANCED_HOLLOW_CHARGE", 
    "ADVANCED_IMPROVEDCONFIGURATION", 
    "ADVANCED_IMPROVEDRADIOCOMMUNICATION", 
    "ADVANCED_IMPROVEDROTATIONMECHANISM", 
    "ADVANCED_IMPROVEDSIGHTS", 
    "ADVANCED_IMPROVEDVENTILATION", 
    "ADVANCED_INFO", 
    "ADVANCED_INSTRUCTIONS", 
    "ADVANCED_LARGEMEDKIT", 
    "ADVANCED_LARGEREPAIRKIT", 
    "ADVANCED_LOADER", 
    "ADVANCED_LOW_CHARGE_SHOT_FIREMODE", 
    "ADVANCED_LOW_CHARGE_SHOT_FIRERATE", 
    "ADVANCED_LOW_CHARGE_SHOT_FOOTER", 
    "ADVANCED_MODERNIZEDAIMDRIVESAIMINGSTABILIZER", 
    "ADVANCED_MODERNIZEDEXTRAHEALTHRESERVEANTIFRAGMENTATIONLINING", 
    "ADVANCED_MODERNIZEDIMPROVEDSIGHTSENHANCEDAIMDRIVES", 
    "ADVANCED_MODERNIZEDTURBOCHARGERROTATIONMECHANISM", 
    "ADVANCED_QUALITYFUEL", 
    "ADVANCED_RADIOMAN", 
    "ADVANCED_RAMMER", 
    "ADVANCED_RANKED", 
    "ADVANCED_RATION", 
    "ADVANCED_RECERTIFICATIONFORM_DESCRIPTION", 
    "ADVANCED_RELATIVEARMOR", 
    "ADVANCED_RELATIVECAMOUFLAGE", 
    "ADVANCED_RELATIVEMOBILITY", 
    "ADVANCED_RELATIVEPOWER", 
    "ADVANCED_RELATIVEVISIBILITY", 
    "ADVANCED_REMOVEDRPMLIMITER", 
    "ADVANCED_SERVICE", 
    "ADVANCED_SMALLMEDKIT", 
    "ADVANCED_SMALLREPAIRKIT", 
    "ADVANCED_STEREOSCOPE", 
    "ADVANCED_TURBOCHARGER", 
    "ADVANCED_VEHICLECHASSIS", 
    "ADVANCED_VEHICLEDUALGUN", 
    "ADVANCED_VEHICLEENGINE", 
    "ADVANCED_VEHICLEGUN", 
    "ADVANCED_VEHICLERADIO", 
    "ADVANCED_VEHICLETRACKWITHINTRACKCHASSIS", 
    "ADVANCED_VEHICLETURRET", 
    "ADVANCED_VEHICLEWHEELEDCHASSIS", 
    "AMMO_AUTO_BODY", 
    "AMMO_AUTO_HEADER", 
    "ANONYMIZER_BATTLE_TEAMLIST_CLAN", 
    "ANONYMIZER_BATTLE_TEAMLIST_NOCLAN", 
    "ANONYMIZER_BODYFOOTER_DEFAULT", 
    "ANONYMIZER_BODYFOOTER_INBATTLE", 
    "ANONYMIZER_BODYFOOTER_RESTRICTED", 
    "ANONYMIZER_BODY_CLAN", 
    "ANONYMIZER_BODY_NOCLAN", 
    "ANONYMIZER_HEADER", 
    "ANONYMIZER_TEAMSTATS_BODY", 
    "ANONYMIZER_TEAMSTATS_HEADER", 
    "ARMORFLASHLIGHT_PERFORMANCEIMPACTINFO_ATTENTION", 
    "ARMORFLASHLIGHT_PERFORMANCEIMPACTINFO_BODY", 
    "ARMORFLASHLIGHT_PERFORMANCEIMPACTINFO_HEADER", 
    "ARMORFLASHLIGHT_RESOLUTIONSCALINGINFO_ATTENTION", 
    "ARMORFLASHLIGHT_RESOLUTIONSCALINGINFO_BODY", 
    "ARMORFLASHLIGHT_RESOLUTIONSCALINGINFO_HEADER", 
    "AWARDITEM_ABILITYTOKEN_BODY", 
    "AWARDITEM_ABILITYTOKEN_HEADER", 
    "AWARDITEM_ADDITIONAL_BONUSES_BODY", 
    "AWARDITEM_ADDITIONAL_BONUSES_HEADER", 
    "AWARDITEM_ALL_BODY_ENUM", 
    "AWARDITEM_ALL_HEADER_ENUM", 
    "AWARDITEM_ATTENDANCE_REWARD_BODY", 
    "AWARDITEM_ATTENDANCE_REWARD_HEADER", 
    "AWARDITEM_BADGES_BODY", 
    "AWARDITEM_BADGES_HEADER", 
    "AWARDITEM_BATTLETOKEN_DESCRIPTION", 
    "AWARDITEM_BATTLETOKEN_ONE_BODY", 
    "AWARDITEM_BATTLETOKEN_ONE_HEADER", 
    "AWARDITEM_BATTLETOKEN_SEVERAL_BODY", 
    "AWARDITEM_BATTLETOKEN_SEVERAL_HEADER", 
    "AWARDITEM_BATTLETOKEN_SEVERAL_LINE", 
    "AWARDITEM_BATTLE_BONUSES_BODY", 
    "AWARDITEM_BATTLE_BONUSES_HEADER", 
    "AWARDITEM_BERTHS_BODY", 
    "AWARDITEM_BERTHS_HEADER", 
    "AWARDITEM_BPCOIN", 
    "AWARDITEM_BPCOIN_BODY", 
    "AWARDITEM_BPCOIN_HEADER", 
    "AWARDITEM_BPTALER_BODY", 
    "AWARDITEM_BPTALER_HEADER", 
    "AWARDITEM_BRCOIN_BODY", 
    "AWARDITEM_BRCOIN_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_1_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_1_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_1_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_1_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_1_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_1_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_1_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_1_4_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_1_5_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_1_5_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_2_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_2_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_2_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_2_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_2_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_2_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_2_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_2_4_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_2_5_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_2_5_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_3_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_3_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_3_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_3_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_3_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_3_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_3_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_3_4_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_3_5_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_3_5_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_4_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_4_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_4_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_4_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_4_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_4_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_4_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_4_4_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_4_5_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_4_5_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_5_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_5_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_5_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_5_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_5_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_5_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_5_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_5_4_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_6_1_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_6_1_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_6_2_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_6_2_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_6_3_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_6_3_HEADER", 
    "AWARDITEM_COMPLETIONTOKENS_6_4_BODY", 
    "AWARDITEM_COMPLETIONTOKENS_6_4_HEADER"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS.battleresults_efficiencyheader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS.contact_status_inbattle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS.crewRole

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS.customizationDisabledItemTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, typeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS.customizationItemTab

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, typeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS.elen_excel_addparam_all_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS.elen_excel_addparam_all_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS.elen_excel_infoparam_wins_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS.elen_excel_objparam_all_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS.elen_excel_objparam_all_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS.elen_summary_battles_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS.elen_summary_param_all_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS.elen_summary_param_all_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, key1)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS.elen_summary_rank

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS.elen_summary_table_all_body

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS.elen_summary_table_all_header

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS.elen_task_eventtype_full

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS.elen_task_eventtype_notfull

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS.elen_task_selection

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS.getAdvancedDescription

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS.getAdvancedHeaderShellType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS.getAvgParameterCommentKey

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS.getAwardBody

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS.getAwardHeader

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS.getHeaderBtnClickDesc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, btnType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS.getHeaderBtnDesc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, btnType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS.getHeaderBtnTitle

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, btnType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS.getItemBoxTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, itemTypeName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS.getNotRecruitedTankmanEventDesc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS.getNotRecruitedTankmanEventGetInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS.getNotRecruitedTankmanEventLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS.getNotRecruitedTankmanEventName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS.getRentLeftTypeLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, rentType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS.hasNotRecruitedTankmanEventGetInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, eventName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS.level

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS.roleForSkill

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, role)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS.tank_params_desc

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS.tankcaruseltooltip_vehicletype_elite

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS.tankcaruseltooltip_vehicletype_normal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS.template_all_short

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS.vehicleparams_bonus_extra

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS.vehicleparams_bonus_tankmanlevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS"
}

**Additional Topics:** Vehicles

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS.vehiclepreview_buybutton_all

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, key0, part)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.VehRentActionInfo

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_VehRentActionInfo__makeRentBlock", 
    "_calcDiscountValue", 
    "_getDefaultPriceLabelConst", 
    "_getPrice", 
    "_getPriceBlock", 
    "_sortByVehicleParams", 
    "getAdditionalDescription", 
    "getTableData", 
    "getTriggerChainID"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.lobby.store.actions_helpers.VehPriceActionInfo"
  ]
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.VehRentActionInfo._VehRentActionInfo__makeRentBlock

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.VehRentActionInfo"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.VehRentActionInfo._calcDiscountValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value, default)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.VehRentActionInfo"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.VehRentActionInfo._getDefaultPriceLabelConst

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.VehRentActionInfo"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.VehRentActionInfo._getPrice

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.VehRentActionInfo"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.VehRentActionInfo._getPriceBlock

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, configuration, valueWidth)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.VehRentActionInfo"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.VehRentActionInfo._sortByVehicleParams

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.VehRentActionInfo"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.VehRentActionInfo.getAdditionalDescription

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.VehRentActionInfo"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.VehRentActionInfo.getTableData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.VehRentActionInfo"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.VehRentActionInfo.getTriggerChainID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.store.actions_helpers.VehRentActionInfo"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers._ALL

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

All

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers._DT

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "CREDITS", 
    "CRYSTAL", 
    "EVENT_COIN", 
    "FREE_XP", 
    "GOLD", 
    "MULTIPLIER", 
    "PERCENT", 
    "TRADE_IN_PERCENT", 
    "XP"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers._MAX_ITEMS_IN_TABLE

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

3

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers._MULTIPLIER

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

Multiplier

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers._PRIORITY_FOR_FUTURE_ACTION

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

4

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.int"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers._VEHICLE_NATION_ICON_PATH

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

../maps/icons/filters/nations/%s.png

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers._parseAction

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (event)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.formatCreditPrice

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.formatCreditPriceBig

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.formatCreditPriceNormalCard

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.formatGoldPrice

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.formatGoldPriceBig

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.formatMultiplierValue

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.formatPercentValue

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.formatVehicleLevel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (value)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.getActionInfoData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (event)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.getAnnouncedActionInfo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (info)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.getDecoration

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (uiDecoration)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.getEconomicalStatsDict

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.getTypeBigIconPath

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.getTypeSmallIconPath

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.namedtuple

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

### gui.Scaleform.daapi.view.lobby.store.actions_helpers.viewitems

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (obj, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS.getNotRecruitedTankmanEventDesc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS.getHeaderBtnTitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS.roleForSkill (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS.elen_excel_objparam_all_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS.getAdvancedHeaderShellType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS.getNotRecruitedTankmanEventName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS.tankcaruseltooltip_vehicletype_elite (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS.elen_summary_param_all_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS.elen_task_eventtype_notfull (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS.elen_excel_infoparam_wins_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS.getAvgParameterCommentKey (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS.elen_excel_addparam_all_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS.vehicleparams_bonus_tankmanlevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS.battleresults_efficiencyheader (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS.elen_excel_objparam_all_all_header (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS.elen_summary_battles_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS.customizationItemTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS.getNotRecruitedTankmanEventLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS.getAwardBody (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS.elen_task_selection (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS.getRentLeftTypeLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS.elen_summary_rank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS.elen_summary_table_all_header (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS.elen_task_eventtype_full (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS.level (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS.contact_status_inbattle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS.hasNotRecruitedTankmanEventGetInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS.getAwardHeader (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS.getNotRecruitedTankmanEventGetInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS.getHeaderBtnClickDesc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS.vehiclepreview_buybutton_all (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS.elen_summary_param_all_all_header (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS.elen_summary_table_all_body (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS.getHeaderBtnDesc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS.getItemBoxTooltip (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS.tankcaruseltooltip_vehicletype_normal (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS.crewRole (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS.vehicleparams_bonus_extra (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS.elen_excel_addparam_all_all_header (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS.getAdvancedDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS.customizationDisabledItemTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS.tank_params_desc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.TOOLTIPS.template_all_short (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.EventInfoModel - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.EventInfoModel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.EventInfoModel._getDateTimeString (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.EventInfoModel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.EventInfoModel.getTimerMsg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.EventInfoModel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.EventInfoModel._getActiveDateTimeString (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.EventInfoModel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.EventInfoModel._getTillTimeString (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.EventInfoModel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.EventInfoModel._getWeeklyProgressResetTimeUTC (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.EventInfoModel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.EventInfoModel._getDailyProgressResetTimeUTC (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.EventInfoModel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.EventInfoModel._getStatus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.EventInfoModel - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.EventInfoModel.getDailyProgressResetTimeDelta (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getBonusHighlight (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getTooltipFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getEpicRandomBattleLoadingTipImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getEventBoardNationTankFlagIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getEventBoardRating (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getEventBoardVehicleLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getSeasonBGImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getEpicAchievementIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.boosterIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getResource (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.maps_icons_battleloading_tips (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.maps_icons_vehicletypes_gold (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getItemBonus42x42 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getPersonalMissionVehiclePathsSmallImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getAlliance54x54Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getEventBoardBg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getColorSettingsFilterImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getUniqueVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getFilterNation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getBusterSmallIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getParamsTooltipIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getEventBoardSignificative (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getAllianceGoldIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getEventBoardPlace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getAlliance32x32InactiveIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getVehicleTypeVPanelIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getBlueprintFragment (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getEventBoardVehicleClass (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getPawnedSheetImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getRentVehicleAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getTokenImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getPersonalMissionOperationTile (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getMasteryLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getPersonalMissionVehicleAwardImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.vehicleTypeInactiveOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getMapPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getVehicleTypeBigIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getPersonalMissionVehicleSmallImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.vehicleTypeOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.vehicleTypeSilverOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getEventBoardBattleNum (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.boosterQualitySourcePath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getPrebattleConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getNationEmblemIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getBlueprintTooltipLayout (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getFreesSheetImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getExchangeRateBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getAwardsCarouselIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getQuestDecoration (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getAwardBadgeIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getLootBoxBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.maps_icons_vehicletypes_elite_all_png (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getSeasonImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getDefaultLeagueIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getCustomActionImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getBadgeHighlightIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getLevelIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getTradeInNationFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getFilterVehicleType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getFilterLevel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.hasPremiumDaysAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getNationFlag (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getContactStatusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.maps_icons_quests_tiles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.boosterBigIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.get128ConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getBadgeStripIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.get128DecorConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getCustomizationIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getPremiumBonusesSmallIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.get90ConditionIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.maps_icons_vehicletypes_all_png (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getPersonalMissionVehicleImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getPersonalMissionOperationState (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getSpecialIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getAllianceIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getItemBonus16x16 (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getPersonalMissionOperation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getAlliance32x32Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getAlliance17x19Icon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getEventBoardNationFlagIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getTokenUndefinedImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.questsStateIconOutline (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getSeasonShineImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getBonusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getEventBoardTank (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getPersonalMissionOperationImage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getPremiumDaysAwardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getEventBoardGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.boosterTTBigIconPath (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getEventBoardIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getPersonalMissionVehiclePathsImg (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getCrewBookIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getEventBoardBadgesGroup (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getBonusOverlay (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.getBadgeIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.RES_ICONS.pingStatusIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.EconomicsActionsInfo - **INHERITS** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.EconomicsActionsInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.EconomicsActionsInfo.getActionBtnLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.EconomicsActionsInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.EconomicsActionsInfo.getTriggerChainID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.EconomicsActionsInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.EconomicsActionsInfo._EconomicsActionsInfo__getExchangeRateBonusIco (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.EconomicsActionsInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.EconomicsActionsInfo._EconomicsActionsInfo__handleWinXPFactorMode (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.EconomicsActionsInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.EconomicsActionsInfo.getLinkBtnLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.EconomicsActionsInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.EconomicsActionsInfo._getAutoDescriptionData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.EconomicsActionsInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.EconomicsActionsInfo.getDiscount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.EconomicsActionsInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.EconomicsActionsInfo.isDiscountVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.EconomicsActionsInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.EconomicsActionsInfo._getAdditionalDescriptionData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.EquipmentActionInfo - **INHERITS** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.EquipmentActionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.EquipmentActionInfo.getTableData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.EquipmentActionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.EquipmentActionInfo.getTriggerChainID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.EquipmentActionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.EquipmentActionInfo.getAdditionalDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers - **IMPORTS** -> helpers.time_utils (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers - **IMPORTS** -> gui.shared.items_parameters.params_helper (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.C11nPriceGroupPriceActionInfo - **INHERITS** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.C11nPriceGroupPriceActionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.C11nPriceGroupPriceActionInfo.getPicture (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.C11nPriceGroupPriceActionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.C11nPriceGroupPriceActionInfo.getTableData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.C11nPriceGroupPriceActionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.C11nPriceGroupPriceActionInfo.getTriggerChainID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.C11nPriceGroupPriceActionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.C11nPriceGroupPriceActionInfo.getAdditionalDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers - **IMPORTS** -> operator (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers - **IMPORTS** -> nations (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.SLOT_HIGHLIGHT_TYPES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers - **IMPORTS** -> gui.shared.formatters.icons (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache.dailyQuests (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache.getGroups (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache.prefetcher (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache.getActiveQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache.getAllQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache.questsProgress (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache.getCompensation (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache.getBattleQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache.isStarted (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache.getCurrentEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache.start (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache.getQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache.getPremiumQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache.getMotiveQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache.getDailyQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache.stop (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache.getActionEntities (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache.getRankedQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache.getAllEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache.getHiddenQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache.getQuestByID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache.getAffectedAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache.getProgressiveReward (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache.getRentAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache.getEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache.getEconomicsAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache.getActions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache.getPersonalMissions (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache.getItemAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache.getBoosterAction (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.IEventsCache.getFutureEvents (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers._DT - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.VehRentActionInfo - **INHERITS** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.VehPriceActionInfo (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.VehRentActionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.VehRentActionInfo.getTableData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.VehRentActionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.VehRentActionInfo.getTriggerChainID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.VehRentActionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.VehRentActionInfo._getDefaultPriceLabelConst (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.VehRentActionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.VehRentActionInfo._VehRentActionInfo__makeRentBlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.VehRentActionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.VehRentActionInfo._getPrice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.VehRentActionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.VehRentActionInfo._calcDiscountValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.VehRentActionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.VehRentActionInfo.getAdditionalDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.VehRentActionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.VehRentActionInfo._getPriceBlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.VehRentActionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.VehRentActionInfo._sortByVehicleParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.CommonStatsBlockConstructor - **INHERITS** -> gui.shared.tooltips.vehicle.VehicleTooltipBlockConstructor (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.CommonStatsBlockConstructor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.CommonStatsBlockConstructor.construct (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.CommonStatsBlockConstructor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.CommonStatsBlockConstructor._CommonStatsBlockConstructor__getHighlightedParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.CommonStatsBlockConstructor - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.CommonStatsBlockConstructor._CommonStatsBlockConstructor__getShownParameters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers - **IMPORTS** -> constants (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.ComingSoonActionInfo - **INHERITS** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.ComingSoonActionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.ComingSoonActionInfo._getParamName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.ComingSoonActionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.ComingSoonActionInfo.getActionBtnLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.ComingSoonActionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.ComingSoonActionInfo.getTriggerChainID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.ComingSoonActionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.ComingSoonActionInfo._getStartTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.ComingSoonActionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.ComingSoonActionInfo.getDiscount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.ComingSoonActionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.ComingSoonActionInfo.getActionTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.ComingSoonActionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.ComingSoonActionInfo.getLinkBtnLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.ComingSoonActionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.ComingSoonActionInfo.getID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.ComingSoonActionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.ComingSoonActionInfo.getTitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.ComingSoonActionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.ComingSoonActionInfo.getAdditionalDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.ComingSoonActionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.ComingSoonActionInfo.getBattleQuestsInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.ComingSoonActionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.ComingSoonActionInfo.getIsNew (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.ComingSoonActionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.ComingSoonActionInfo.getTooltipInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.ComingSoonActionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.ComingSoonActionInfo.getComingSoonDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.ComingSoonActionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.ComingSoonActionInfo.getFinishTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.ComingSoonActionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.ComingSoonActionInfo.getPicture (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.ComingSoonActionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.ComingSoonActionInfo.getAutoDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.ComingSoonActionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.ComingSoonActionInfo.getStartTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo - **INHERITS** -> gui.server_events.events_helpers.EventInfoModel (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo.isOutOfDate (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo.getActionBtnLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo.getTriggerChainID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo._formatRentPriceIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo._formatFinishTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo.getID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo._getMaxDiscount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo.getActionTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo.getLinkBtnLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo._getAutoDescriptionData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo.getAdditionalDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo.setComposition (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo.isDiscountVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo._getShortDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo.getStartTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo.getMaxDiscountValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo.getComingSoonDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo.visualPriority (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo._getActiveTimeDateText (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo.getPicture (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo.getIsNew (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo._formatPriceIcon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo._getActiveDateTimeString (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo.isCompleted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo._ActionInfo__modifyName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo.getAutoDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo.getDiscount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo.getTitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo._showTimerIco (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo.getBattleQuestsInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo.getExactFinishTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo._getButtonName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo.getTooltipInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo.getTableData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo._getAdditionalDescriptionData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo.getFinishTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo._getPackedDiscounts (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo.getExactStartTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo._getAutoDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo.getExtraData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo._getFullDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo.isAvailable (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers - **IMPORTS** -> time (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers - **IMPORTS** -> gui.shared.items_parameters.formatters (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.BoosterPriceActionInfo - **INHERITS** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.BoosterPriceActionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.BoosterPriceActionInfo.getTableData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.BoosterPriceActionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.BoosterPriceActionInfo.getTriggerChainID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.BoosterPriceActionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.BoosterPriceActionInfo.getAdditionalDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.BoosterPriceActionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.BoosterPriceActionInfo._BoosterPriceActionInfo__sortBoosters (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.DISCOUNT_TYPE - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.IItemsCache - **INHERITS** -> skeletons.gui.shared.utils.requesters.IRequester (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.IItemsCache.waitForSync (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.IItemsCache.items (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.IItemsCache - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.IItemsCache.compatVehiclesCache (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.IItemsCache.update (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.IItemsCache.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.IItemsCache.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.IItemsCache - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.IItemsCache.onDisconnected (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.IMarathonEventsController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.IMarathonEventsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.IMarathonEventsController.getMarathons (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.IMarathonEventsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.IMarathonEventsController.addMarathon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.IMarathonEventsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.IMarathonEventsController.getTokensData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.IMarathonEventsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.IMarathonEventsController.isAnyActive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.IMarathonEventsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.IMarathonEventsController.getFirstEnabledMarathon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.IMarathonEventsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.IMarathonEventsController.doesShowAnyMissionsTab (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.IMarathonEventsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.IMarathonEventsController.getMarathon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.IMarathonEventsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.IMarathonEventsController.delMarathon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.IMarathonEventsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.IMarathonEventsController.getPrefix (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.IMarathonEventsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.IMarathonEventsController.getPrimaryMarathon (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.IMarathonEventsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.IMarathonEventsController.getVisibleInPostBattleQuests (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.IMarathonEventsController - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.IMarathonEventsController.getQuestsData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.ShellPriceActionInfo - **INHERITS** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.ShellPriceActionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.ShellPriceActionInfo.getTriggerChainID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers - **IMPORTS** -> helpers.i18n (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.CURRENCY_SETTINGS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.CURRENCY_SETTINGS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.CURRENCY_SETTINGS.getBuySetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.CURRENCY_SETTINGS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.CURRENCY_SETTINGS.getRentSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.CURRENCY_SETTINGS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.CURRENCY_SETTINGS.getRemovalSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.CURRENCY_SETTINGS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.CURRENCY_SETTINGS.getUpgradableSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.CURRENCY_SETTINGS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.CURRENCY_SETTINGS.getDeconstracutSetting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.DECORATION_SIZES - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.MarathonEventActionInfo - **INHERITS** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.MarathonEventActionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.MarathonEventActionInfo.getTriggerChainID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.MarathonEventActionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.MarathonEventActionInfo._getActiveDateTimeString (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.MarathonEventActionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.MarathonEventActionInfo._formatFinishTime (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.MarathonEventActionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.MarathonEventActionInfo.getDiscount (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.MarathonEventActionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.MarathonEventActionInfo._showTimerIco (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.MarathonEventActionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.MarathonEventActionInfo.getTitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.MarathonEventActionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.MarathonEventActionInfo._getFullDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.MarathonEventActionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.MarathonEventActionInfo.getAutoDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.MarathonEventActionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.MarathonEventActionInfo._MarathonEventActionInfo__getPrefix (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.MarathonEventActionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.MarathonEventActionInfo.isDiscountVisible (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionData - **INHERITS** -> __builtin__.tuple (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionData - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionData.uiDecoration (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionData._make (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionData - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionData.discountObj (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionData - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionData.priority (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionData._replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionData - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionData._asdict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers - **IMPORTS** -> gui.shared.tooltips.contexts (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.Money - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.Money - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.Money.gold (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.Money.getShortage (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.Money.replace (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.Money._setValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.Money.apply (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.Money - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.Money.eventCoin (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.Money - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.Money.equipCoin (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.Money.iterallitems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.Money.getNegative (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.Money.toMoneyTuple (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.Money.hasMoney (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.Money.get (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.Money - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.Money.bpcoin (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.Money.replaceAll (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.Money.iteritems (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.Money.copy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.Money - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.Money.crystal (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.Money._Money__getCurrenciesIterator (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.Money.getPositive (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.Money.toAbs (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.Money.getCurrency (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.Money.isDefined (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.Money.makeFromMoneyTuple (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.Money.makeMoney (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.Money.isCompound (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.Money.extractMoneyDict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.Money._Money__convert (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.Money.isSet (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.Money - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.Money.currencies (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.Money.exchange (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.Money.makeFrom (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.Money.isCurrencyDefined (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.Money._copy (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.Money.toNonNegative (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.Money.toDictsList (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.Money.toSignDict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.Money.getSetCurrencies (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.Money - **DECLARES_PROPERTY** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.Money.credits (Runtime property descriptor)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.Money.items (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.Money.toDict (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.Money - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.Money.getSignValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers - **IMPORTS** -> gui.shared.tooltips.formatters (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.Currency - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.Currency - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.Currency.currencyExternalName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.Currency - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.Currency.currencyInternalName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.Currency - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.Currency.convertExternal (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.QUESTS - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.QUESTS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.QUESTS.getDetailsDossier (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.QUESTS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.QUESTS.getTokenTitle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.QUESTS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.QUESTS.getBonusName (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.QUESTS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.QUESTS.getActionDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.QUESTS - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.QUESTS.getAddBottomVehType (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.VehPriceActionInfo - **INHERITS** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.VehPriceActionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.VehPriceActionInfo.getActionBtnLabel (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.VehPriceActionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.VehPriceActionInfo._makePriceBlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.VehPriceActionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.VehPriceActionInfo._sortVehicles (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.VehPriceActionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.VehPriceActionInfo._VehPriceActionInfo__getCommonStatsBlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.VehPriceActionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.VehPriceActionInfo._getDefaultPriceLabelConst (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.VehPriceActionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.VehPriceActionInfo._VehPriceActionInfo__getHeaderBlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.VehPriceActionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.VehPriceActionInfo.getAdditionalDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.VehPriceActionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.VehPriceActionInfo._sortByNameFunc (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.VehPriceActionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.VehPriceActionInfo._getPriceBlock (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.VehPriceActionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.VehPriceActionInfo.getTriggerChainID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.VehPriceActionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.VehPriceActionInfo.getTableData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.VehPriceActionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.VehPriceActionInfo._getAdditionalDescriptionData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.VehPriceActionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.VehPriceActionInfo.getPicture (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.VehPriceActionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.VehPriceActionInfo._getPrice (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.VehPriceActionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.VehPriceActionInfo.getExtraData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.VehPriceActionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.VehPriceActionInfo._VehPriceActionInfo__getCardWithTTCForVehicle (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.VehPriceActionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.VehPriceActionInfo.getAutoDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.VehPriceActionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.VehPriceActionInfo._sortByVehicleParams (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.OptDeviceActionInfo - **INHERITS** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.ActionInfo (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.OptDeviceActionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.OptDeviceActionInfo.getTableData (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.OptDeviceActionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.OptDeviceActionInfo.getTriggerChainID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers.OptDeviceActionInfo - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.store.actions_helpers.OptDeviceActionInfo.getAdditionalDescription (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.store.actions_helpers - **IMPORTS** -> gui.server_events.settings (Runtime module namespace reference)