# frontline.gui.impl.lobby.presenters.sub_presenters.financial_report

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/frontline.gui.impl.lobby.presenters.sub_presenters.financial_report
- **Objects:** 58
- **Updated:** 2026-12-02 10:59:13

## Objects

### frontline.gui.impl.lobby.presenters.sub_presenters.financial_report

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

frontline/scripts/client/frontline/gui/impl/lobby/presenters/sub_presenters/financial_report.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "BattleFinancialReportModel", 
    "BattleResultsSubPresenter", 
    "CurrencyRecordsItemModel", 
    "FrontlineCreditsStatisticsPacker", 
    "FrontlineCrystalsDetailsPacker", 
    "FrontlineFinancialReportSubPresenter", 
    "FrontlineFreeXpDetailsPacker", 
    "FrontlineGoldStatisticsPacker", 
    "FrontlineXpDetailsPacker", 
    "VEHICLE_TAGS", 
    "VehicleFinancialReportModel", 
    "absolute_import", 
    "events", 
    "fillVehicleModel", 
    "typing"
  ]
}

**Additional Topics:** User Interface

### frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.BattleFinancialReportModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "PLAYER_RANK_XP", 
    "_initialize", 
    "getHasAnyPremium", 
    "getHasWotPlus", 
    "getVehiclesFinancialStats", 
    "getVehiclesFinancialStatsType", 
    "setHasAnyPremium", 
    "setHasWotPlus", 
    "setVehiclesFinancialStats"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface

### frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.BattleFinancialReportModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.BattleFinancialReportModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface

### frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.BattleFinancialReportModel.getHasAnyPremium

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.BattleFinancialReportModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface, Store and Purchases

### frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.BattleFinancialReportModel.getHasWotPlus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.BattleFinancialReportModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface

### frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.BattleFinancialReportModel.getVehiclesFinancialStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.BattleFinancialReportModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface, Vehicles

### frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.BattleFinancialReportModel.getVehiclesFinancialStatsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.BattleFinancialReportModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface, Vehicles

### frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.BattleFinancialReportModel.setHasAnyPremium

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.BattleFinancialReportModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface, Store and Purchases

### frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.BattleFinancialReportModel.setHasWotPlus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.BattleFinancialReportModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface

### frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.BattleFinancialReportModel.setVehiclesFinancialStats

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.BattleFinancialReportModel"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface, Vehicles

### frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.BattleResultsSubPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "_battleResults", 
    "addSubPresenter", 
    "createContextMenu", 
    "createToolTipContent", 
    "finalize", 
    "getBattleResults", 
    "getViewModelType", 
    "initialize", 
    "packBattleResults", 
    "removeSubPacker"
  ], 
  "bases": [
    "frameworks.wulf.view.submodel_presenter.SubModelPresenter"
  ]
}

**Additional Topics:** Battle Logic, User Interface

### frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.BattleResultsSubPresenter.addSubPresenter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, subPacker)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.BattleResultsSubPresenter"
}

**Additional Topics:** Battle Logic, User Interface

### frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.BattleResultsSubPresenter.createContextMenu

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.BattleResultsSubPresenter"
}

**Additional Topics:** Battle Logic, User Interface, Localization and Text

### frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.BattleResultsSubPresenter.createToolTipContent

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, event, contentID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.BattleResultsSubPresenter"
}

**Additional Topics:** Battle Logic, User Interface

### frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.BattleResultsSubPresenter.finalize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.BattleResultsSubPresenter"
}

**Additional Topics:** Battle Logic, User Interface

### frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.BattleResultsSubPresenter.getBattleResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.BattleResultsSubPresenter"
}

**Additional Topics:** Battle Logic, User Interface

### frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.BattleResultsSubPresenter.getViewModelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.BattleResultsSubPresenter"
}

**Additional Topics:** User Interface, Battle Logic, Battle Modes and Scenarios

### frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.BattleResultsSubPresenter.initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, *args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.BattleResultsSubPresenter"
}

**Additional Topics:** Battle Logic, User Interface

### frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.BattleResultsSubPresenter.packBattleResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.BattleResultsSubPresenter"
}

**Additional Topics:** Battle Logic, User Interface

### frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.BattleResultsSubPresenter.removeSubPacker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, subPacker)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.BattleResultsSubPresenter"
}

**Additional Topics:** Battle Logic, User Interface

### frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.CurrencyRecordsItemModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 85, 
  "attribute_names": [
    "ACHIEVEMENT_CREDITS", 
    "ACHIEVEMENT_FREE_XP", 
    "ACHIEVEMENT_XP", 
    "ADDITIONAL_BONUS_FREE_XP", 
    "ADDITIONAL_BONUS_XP", 
    "AFK_VIOLATION", 
    "AOGAS_FACTOR", 
    "AUTO_EQUIP_CREDITS", 
    "AUTO_EQUIP_CRYSTALS", 
    "AUTO_LOAD_CREDITS", 
    "AUTO_REPAIR_CREDITS", 
    "BASE_EARNED_CREDITS", 
    "BATTLE_PAYMENTS_CREDITS", 
    "BOOSTERS_CREDITS", 
    "BOOSTERS_FREE_XP", 
    "BOOSTERS_XP", 
    "COMMON_CURRENCY", 
    "CREDITS", 
    "CRYSTAL", 
    "DESERTER_VIOLATION", 
    "EVENT_CRYSTALS", 
    "EVENT_FREE_XP", 
    "EVENT_PAYMENTS_CREDITS", 
    "EVENT_XP", 
    "FIRST_WIN_FREE_XP", 
    "FIRST_WIN_XP", 
    "FREE_XP", 
    "FREE_XP_PIGGY_BANK", 
    "FRIENDLY_FIRE_COMPENSATION_CREDITS", 
    "FRIENDLY_FIRE_PENALTY_CREDITS", 
    "FRIENDLY_FIRE_PENALTY_XP", 
    "GOLD", 
    "GOLD_EVENT_PAYMENTS", 
    "GOLD_PIGGY_BANK", 
    "HOLIDAY_OPS_CREDITS", 
    "HOLIDAY_OPS_FREE_XP", 
    "HOLIDAY_OPS_XP", 
    "IGR_BONUS_FREE_XP", 
    "IGR_BONUS_XP", 
    "INTERMEDIATE_TOTAL_CREDITS", 
    "INTERMEDIATE_TOTAL_GOLD", 
    "MILITARY_MANEUVERS_FREE_XP", 
    "ORIGINAL_CRYSTALS", 
    "ORIGINAL_FREE_XP", 
    "ORIGINAL_XP", 
    "PET_SYSTEM_BONUS_CREDITS", 
    "PET_SYSTEM_BONUS_XP", 
    "PIGGY_BANK_CREDITS", 
    "PREMIUM_VEHICLE_FREE_XP", 
    "PREMIUM_VEHICLE_XP", 
    "REFERRAL_BONUS_CREDITS", 
    "REFERRAL_BONUS_XP", 
    "SQUAD_BONUS_CREDITS", 
    "SQUAD_BONUS_XP", 
    "SQUAD_PENALTY_XP", 
    "SUICIDE_VIOLATION", 
    "TACTICAL_TRAINING_XP", 
    "TOTAL_CREDITS", 
    "TOTAL_CRYSTALS", 
    "TOTAL_FREE_XP", 
    "TOTAL_GOLD", 
    "TOTAL_XP", 
    "WOT_PLUS_BONUS_CREDITS", 
    "WOT_PLUS_BONUS_FREE_XP", 
    "WOT_PLUS_BONUS_XP", 
    "WOT_PLUS_PRO_BOOST_CREDITS", 
    "WOT_PLUS_PRO_BOOST_FREE_XP", 
    "WOT_PLUS_PRO_BOOST_XP", 
    "XP_COST", 
    "_initialize", 
    "getBaseValue", 
    "getCurrencyType", 
    "getDetailedItemRecords", 
    "getDetailedItemRecordsType", 
    "getParamName", 
    "getPremiumValue", 
    "setBaseValue", 
    "setCurrencyType", 
    "setDetailedItemRecords", 
    "setParamName", 
    "setPremiumValue"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.CurrencyRecordsItemModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.CurrencyRecordsItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.CurrencyRecordsItemModel.getBaseValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.CurrencyRecordsItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.CurrencyRecordsItemModel.getCurrencyType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.CurrencyRecordsItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.CurrencyRecordsItemModel.getDetailedItemRecords

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.CurrencyRecordsItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.CurrencyRecordsItemModel.getDetailedItemRecordsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.CurrencyRecordsItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.CurrencyRecordsItemModel.getParamName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.CurrencyRecordsItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.CurrencyRecordsItemModel.getPremiumValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.CurrencyRecordsItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Store and Purchases

### frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.CurrencyRecordsItemModel.setBaseValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.CurrencyRecordsItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.CurrencyRecordsItemModel.setCurrencyType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.CurrencyRecordsItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.CurrencyRecordsItemModel.setDetailedItemRecords

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.CurrencyRecordsItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.CurrencyRecordsItemModel.setParamName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.CurrencyRecordsItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.CurrencyRecordsItemModel.setPremiumValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.CurrencyRecordsItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy, Store and Purchases

### frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.FrontlineCreditsStatisticsPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_EARNED", 
    "_EXPENSES", 
    "_TOTAL", 
    "_getExtractors"
  ], 
  "bases": [
    "frontline.gui.financial_report_packers.FrontlineDetailedCurrencyPacker"
  ]
}

**Additional Topics:** Statistics and Analytics, User Interface, Progression and Economy

### frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.FrontlineCreditsStatisticsPacker._getExtractors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.FrontlineCreditsStatisticsPacker"
}

**Additional Topics:** Statistics and Analytics, User Interface, Localization and Text, Progression and Economy

### frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.FrontlineCrystalsDetailsPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_EARNED", 
    "_EXPENSES", 
    "_TOTAL", 
    "_getExtractors"
  ], 
  "bases": [
    "frontline.gui.financial_report_packers.FrontlineDetailedCurrencyPacker"
  ]
}

**Additional Topics:** User Interface

### frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.FrontlineCrystalsDetailsPacker._getExtractors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.FrontlineCrystalsDetailsPacker"
}

**Additional Topics:** User Interface, Localization and Text

### frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.FrontlineFinancialReportSubPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_FrontlineFinancialReportSubPresenter__onXpBonusStatusChanged", 
    "_getCallbacks", 
    "_getListeners", 
    "getVehBattleResultsModel", 
    "getViewModelType", 
    "packBattleResults"
  ], 
  "bases": [
    "gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter"
  ]
}

**Additional Topics:** User Interface

### frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.FrontlineFinancialReportSubPresenter._FrontlineFinancialReportSubPresenter__onXpBonusStatusChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.FrontlineFinancialReportSubPresenter"
}

**Additional Topics:** User Interface

### frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.FrontlineFinancialReportSubPresenter._getCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.FrontlineFinancialReportSubPresenter"
}

**Additional Topics:** Client-Server Communication, Events and Handlers, User Interface

### frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.FrontlineFinancialReportSubPresenter._getListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.FrontlineFinancialReportSubPresenter"
}

**Additional Topics:** Events and Handlers, User Interface

### frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.FrontlineFinancialReportSubPresenter.getVehBattleResultsModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, vehicle, battleResults, vehIdx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.FrontlineFinancialReportSubPresenter"
}

**Additional Topics:** Battle Logic, Battle Modes and Scenarios, User Interface

### frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.FrontlineFinancialReportSubPresenter.getViewModelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.FrontlineFinancialReportSubPresenter"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios

### frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.FrontlineFinancialReportSubPresenter.packBattleResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.FrontlineFinancialReportSubPresenter"
}

**Additional Topics:** Battle Logic, User Interface

### frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.FrontlineFreeXpDetailsPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_EARNED", 
    "_EXPENSES", 
    "_TOTAL", 
    "_getExtractors"
  ], 
  "bases": [
    "frontline.gui.financial_report_packers.FrontlineDetailedCurrencyPacker"
  ]
}

**Additional Topics:** User Interface

### frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.FrontlineFreeXpDetailsPacker._getExtractors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.FrontlineFreeXpDetailsPacker"
}

**Additional Topics:** User Interface, Localization and Text

### frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.FrontlineGoldStatisticsPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_EARNED", 
    "_EXPENSES", 
    "_TOTAL", 
    "_getExtractors"
  ], 
  "bases": [
    "frontline.gui.financial_report_packers.FrontlineDetailedCurrencyPacker"
  ]
}

**Additional Topics:** Statistics and Analytics, User Interface

### frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.FrontlineGoldStatisticsPacker._getExtractors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.FrontlineGoldStatisticsPacker"
}

**Additional Topics:** Statistics and Analytics, User Interface, Localization and Text

### frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.FrontlineXpDetailsPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_EARNED", 
    "_EXPENSES", 
    "_TOTAL", 
    "_getExtractors"
  ], 
  "bases": [
    "frontline.gui.financial_report_packers.FrontlineDetailedCurrencyPacker"
  ]
}

**Additional Topics:** User Interface

### frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.FrontlineXpDetailsPacker._getExtractors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.FrontlineXpDetailsPacker"
}

**Additional Topics:** User Interface, Localization and Text

### frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.VEHICLE_TAGS

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 33, 
  "attribute_names": [
    "BATTLE_ROYALE", 
    "CANNOT_BE_SOLD", 
    "CLAN_WARS_BATTLES", 
    "COMP7_BATTLES", 
    "CREW_HIDDEN", 
    "CREW_LOCKED", 
    "DISABLED_IN_ROAMING", 
    "EARN_CRYSTALS", 
    "EPIC_BATTLES", 
    "EQUIPMENT_LOCKED", 
    "EVENT", 
    "EXCLUDED_FROM_SANDBOX", 
    "FREE_XP_RESERVE", 
    "FUN_RANDOM", 
    "MAPS_TRAINING", 
    "MODE_HIDDEN", 
    "NO_CREW_TRANSFER_PENALTY_TAG", 
    "OBSERVER", 
    "OPTIONAL_DEVICES_LOCKED", 
    "OUTFIT_LOCKED", 
    "PREMIUM", 
    "PREMIUM_IGR", 
    "PROGRESSION_DECALS_ONLY", 
    "RENT_PROMOTION", 
    "SECRET", 
    "SPECIAL", 
    "STORAGE_HIDDEN", 
    "T34_DISCLAIMER", 
    "TELECOM", 
    "UNRECOVERABLE", 
    "WOT_PLUS"
  ], 
  "bases": [
    "shared_utils.CONST_CONTAINER"
  ]
}

**Additional Topics:** User Interface, Vehicles

### frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.VehicleFinancialReportModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "_initialize", 
    "getIsGeneralInfo", 
    "getVehicleType", 
    "setIsGeneralInfo", 
    "vehicle"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.battle_results.financial_report_model.FinancialReportModel"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.VehicleFinancialReportModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.VehicleFinancialReportModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.VehicleFinancialReportModel.getIsGeneralInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.VehicleFinancialReportModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.VehicleFinancialReportModel.getVehicleType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.VehicleFinancialReportModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.VehicleFinancialReportModel.setIsGeneralInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.VehicleFinancialReportModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.VehicleFinancialReportModel.vehicle

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.VehicleFinancialReportModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

### frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.fillVehicleModel

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Vehicles

## Relationships

- frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.FrontlineGoldStatisticsPacker - **INHERITS** -> frontline.gui.financial_report_packers.FrontlineDetailedCurrencyPacker (Runtime class __bases__)
- frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.FrontlineGoldStatisticsPacker - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.FrontlineGoldStatisticsPacker._getExtractors (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.FrontlineCreditsStatisticsPacker - **INHERITS** -> frontline.gui.financial_report_packers.FrontlineDetailedCurrencyPacker (Runtime class __bases__)
- frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.FrontlineCreditsStatisticsPacker - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.FrontlineCreditsStatisticsPacker._getExtractors (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.BattleResultsSubPresenter - **INHERITS** -> frameworks.wulf.view.submodel_presenter.SubModelPresenter (Runtime class __bases__)
- frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.BattleResultsSubPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.BattleResultsSubPresenter.finalize (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.BattleResultsSubPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.BattleResultsSubPresenter.packBattleResults (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.BattleResultsSubPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.BattleResultsSubPresenter.getBattleResults (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.BattleResultsSubPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.BattleResultsSubPresenter.createToolTipContent (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.BattleResultsSubPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.BattleResultsSubPresenter.addSubPresenter (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.BattleResultsSubPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.BattleResultsSubPresenter.initialize (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.BattleResultsSubPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.BattleResultsSubPresenter.createContextMenu (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.BattleResultsSubPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.BattleResultsSubPresenter.getViewModelType (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.BattleResultsSubPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.BattleResultsSubPresenter.removeSubPacker (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.FrontlineXpDetailsPacker - **INHERITS** -> frontline.gui.financial_report_packers.FrontlineDetailedCurrencyPacker (Runtime class __bases__)
- frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.FrontlineXpDetailsPacker - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.FrontlineXpDetailsPacker._getExtractors (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.FrontlineFreeXpDetailsPacker - **INHERITS** -> frontline.gui.financial_report_packers.FrontlineDetailedCurrencyPacker (Runtime class __bases__)
- frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.FrontlineFreeXpDetailsPacker - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.FrontlineFreeXpDetailsPacker._getExtractors (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.BattleFinancialReportModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.BattleFinancialReportModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.BattleFinancialReportModel.setHasWotPlus (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.BattleFinancialReportModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.BattleFinancialReportModel.getVehiclesFinancialStats (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.BattleFinancialReportModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.BattleFinancialReportModel._initialize (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.BattleFinancialReportModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.BattleFinancialReportModel.setVehiclesFinancialStats (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.BattleFinancialReportModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.BattleFinancialReportModel.setHasAnyPremium (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.BattleFinancialReportModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.BattleFinancialReportModel.getHasAnyPremium (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.BattleFinancialReportModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.BattleFinancialReportModel.getHasWotPlus (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.BattleFinancialReportModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.BattleFinancialReportModel.getVehiclesFinancialStatsType (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.CurrencyRecordsItemModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.CurrencyRecordsItemModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.CurrencyRecordsItemModel.setBaseValue (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.CurrencyRecordsItemModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.CurrencyRecordsItemModel.setDetailedItemRecords (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.CurrencyRecordsItemModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.CurrencyRecordsItemModel.getParamName (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.CurrencyRecordsItemModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.CurrencyRecordsItemModel.getCurrencyType (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.CurrencyRecordsItemModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.CurrencyRecordsItemModel.getPremiumValue (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.CurrencyRecordsItemModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.CurrencyRecordsItemModel.setCurrencyType (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.CurrencyRecordsItemModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.CurrencyRecordsItemModel._initialize (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.CurrencyRecordsItemModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.CurrencyRecordsItemModel.setPremiumValue (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.CurrencyRecordsItemModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.CurrencyRecordsItemModel.getDetailedItemRecords (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.CurrencyRecordsItemModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.CurrencyRecordsItemModel.setParamName (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.CurrencyRecordsItemModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.CurrencyRecordsItemModel.getDetailedItemRecordsType (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.CurrencyRecordsItemModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.CurrencyRecordsItemModel.getBaseValue (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.FrontlineCrystalsDetailsPacker - **INHERITS** -> frontline.gui.financial_report_packers.FrontlineDetailedCurrencyPacker (Runtime class __bases__)
- frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.FrontlineCrystalsDetailsPacker - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.FrontlineCrystalsDetailsPacker._getExtractors (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.VehicleFinancialReportModel - **INHERITS** -> gui.impl.gen.view_models.views.lobby.battle_results.financial_report_model.FinancialReportModel (Runtime class __bases__)
- frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.VehicleFinancialReportModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.VehicleFinancialReportModel._initialize (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.VehicleFinancialReportModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.VehicleFinancialReportModel.getIsGeneralInfo (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.VehicleFinancialReportModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.VehicleFinancialReportModel.setIsGeneralInfo (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.VehicleFinancialReportModel - **DECLARES_PROPERTY** -> frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.VehicleFinancialReportModel.vehicle (Runtime property descriptor)
- frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.VehicleFinancialReportModel - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.VehicleFinancialReportModel.getVehicleType (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.VEHICLE_TAGS - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- frontline.gui.impl.lobby.presenters.sub_presenters.financial_report - **IMPORTS** -> typing (Runtime module namespace reference)
- frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.FrontlineFinancialReportSubPresenter - **INHERITS** -> gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter (Runtime class __bases__)
- frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.FrontlineFinancialReportSubPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.FrontlineFinancialReportSubPresenter._getListeners (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.FrontlineFinancialReportSubPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.FrontlineFinancialReportSubPresenter._getCallbacks (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.FrontlineFinancialReportSubPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.FrontlineFinancialReportSubPresenter.packBattleResults (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.FrontlineFinancialReportSubPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.FrontlineFinancialReportSubPresenter._FrontlineFinancialReportSubPresenter__onXpBonusStatusChanged (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.FrontlineFinancialReportSubPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.FrontlineFinancialReportSubPresenter.getVehBattleResultsModel (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.FrontlineFinancialReportSubPresenter - **DECLARES_METHOD** -> frontline.gui.impl.lobby.presenters.sub_presenters.financial_report.FrontlineFinancialReportSubPresenter.getViewModelType (Runtime class dictionary)
- frontline.gui.impl.lobby.presenters.sub_presenters.financial_report - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)