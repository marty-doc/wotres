# comp7.gui.impl.lobby.battle_results.submodel_presenters.financial_report

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/comp7.gui.impl.lobby.battle_results.submodel_presenters.financial_report
- **Objects:** 29
- **Updated:** 2026-12-02 10:58:15

## Objects

### comp7.gui.impl.lobby.battle_results.submodel_presenters.financial_report

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7/scripts/client/comp7/gui/impl/lobby/battle_results/submodel_presenters/financial_report.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 15, 
  "attribute_names": [
    "Comp7CreditsStatisticsPacker", 
    "Comp7FinancialReportSubPresenter", 
    "Comp7FreeXpDetailsPacker", 
    "Comp7XpDetailsPacker", 
    "CrystalsDetailsPacker", 
    "CurrencyRecordsItemModel", 
    "FinancialReportSubPresenter", 
    "GoldStatisticsPacker", 
    "absolute_import"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.submodel_presenters.financial_report.Comp7CreditsStatisticsPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_EARNED"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.economics.financial_report_packers.CreditsStatisticsPacker"
  ]
}

**Additional Topics:** Statistics and Analytics, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.submodel_presenters.financial_report.Comp7FinancialReportSubPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "packBattleResults"
  ], 
  "bases": [
    "gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportSubPresenter"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.submodel_presenters.financial_report.Comp7FinancialReportSubPresenter.packBattleResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.financial_report.Comp7FinancialReportSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.submodel_presenters.financial_report.Comp7FreeXpDetailsPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_EARNED"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.economics.financial_report_packers.FreeXpDetailsPacker"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.submodel_presenters.financial_report.Comp7XpDetailsPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_EARNED"
  ], 
  "bases": [
    "gui.battle_results.presenters.packers.economics.financial_report_packers.XpDetailsPacker"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.submodel_presenters.financial_report.CrystalsDetailsPacker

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
    "gui.battle_results.presenters.packers.economics.currency_packers.DetailedCurrencyPacker"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.submodel_presenters.financial_report.CrystalsDetailsPacker._getExtractors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.financial_report.CrystalsDetailsPacker"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Localization and Text

### comp7.gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel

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

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### comp7.gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### comp7.gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel.getBaseValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### comp7.gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel.getCurrencyType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### comp7.gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel.getDetailedItemRecords

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### comp7.gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel.getDetailedItemRecordsType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### comp7.gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel.getParamName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### comp7.gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel.getPremiumValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### comp7.gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel.setBaseValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### comp7.gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel.setCurrencyType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### comp7.gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel.setDetailedItemRecords

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### comp7.gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel.setParamName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### comp7.gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel.setPremiumValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface, Progression and Economy

### comp7.gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportSubPresenter

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_FinancialReportSubPresenter__onXpBonusStatusChanged", 
    "_getCallbacks", 
    "_getListeners", 
    "getViewModelType", 
    "packBattleResults"
  ], 
  "bases": [
    "gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter"
  ]
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportSubPresenter._FinancialReportSubPresenter__onXpBonusStatusChanged

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportSubPresenter._getCallbacks

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Client-Server Communication, Equipment and Consumables, Events and Handlers

### comp7.gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportSubPresenter._getListeners

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers, User Interface

### comp7.gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportSubPresenter.getViewModelType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportSubPresenter"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### comp7.gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportSubPresenter.packBattleResults

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportSubPresenter"
}

**Additional Topics:** Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.submodel_presenters.financial_report.GoldStatisticsPacker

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
    "gui.battle_results.presenters.packers.economics.currency_packers.DetailedCurrencyPacker"
  ]
}

**Additional Topics:** Statistics and Analytics, Battle Modes and Scenarios, Equipment and Consumables, User Interface

### comp7.gui.impl.lobby.battle_results.submodel_presenters.financial_report.GoldStatisticsPacker._getExtractors

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, battleResults)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.battle_results.submodel_presenters.financial_report.GoldStatisticsPacker"
}

**Additional Topics:** Statistics and Analytics, Battle Modes and Scenarios, Equipment and Consumables, User Interface

## Relationships

- comp7.gui.impl.lobby.battle_results.submodel_presenters.financial_report.Comp7XpDetailsPacker - **INHERITS** -> gui.battle_results.presenters.packers.economics.financial_report_packers.XpDetailsPacker (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.financial_report.Comp7CreditsStatisticsPacker - **INHERITS** -> gui.battle_results.presenters.packers.economics.financial_report_packers.CreditsStatisticsPacker (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.financial_report.Comp7FreeXpDetailsPacker - **INHERITS** -> gui.battle_results.presenters.packers.economics.financial_report_packers.FreeXpDetailsPacker (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.financial_report.Comp7FinancialReportSubPresenter - **INHERITS** -> gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportSubPresenter (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.financial_report.Comp7FinancialReportSubPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.financial_report.Comp7FinancialReportSubPresenter.packBattleResults (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.financial_report.CrystalsDetailsPacker - **INHERITS** -> gui.battle_results.presenters.packers.economics.currency_packers.DetailedCurrencyPacker (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.financial_report.CrystalsDetailsPacker - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.financial_report.CrystalsDetailsPacker._getExtractors (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel.setBaseValue (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel.setDetailedItemRecords (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel.getParamName (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel.getCurrencyType (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel.getPremiumValue (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel.setCurrencyType (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel._initialize (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel.setPremiumValue (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel.getDetailedItemRecords (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel.setParamName (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel.getDetailedItemRecordsType (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.financial_report.CurrencyRecordsItemModel.getBaseValue (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.financial_report.GoldStatisticsPacker - **INHERITS** -> gui.battle_results.presenters.packers.economics.currency_packers.DetailedCurrencyPacker (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.financial_report.GoldStatisticsPacker - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.financial_report.GoldStatisticsPacker._getExtractors (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportSubPresenter - **INHERITS** -> gui.battle_results.presenters.battle_results_sub_presenter.BattleResultsSubPresenter (Runtime class __bases__)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportSubPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportSubPresenter._getListeners (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportSubPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportSubPresenter._getCallbacks (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportSubPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportSubPresenter.packBattleResults (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportSubPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportSubPresenter._FinancialReportSubPresenter__onXpBonusStatusChanged (Runtime class dictionary)
- comp7.gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportSubPresenter - **DECLARES_METHOD** -> comp7.gui.impl.lobby.battle_results.submodel_presenters.financial_report.FinancialReportSubPresenter.getViewModelType (Runtime class dictionary)