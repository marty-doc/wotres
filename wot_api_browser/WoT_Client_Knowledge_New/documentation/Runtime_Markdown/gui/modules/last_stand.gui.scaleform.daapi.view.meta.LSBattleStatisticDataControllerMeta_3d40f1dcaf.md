# last_stand.gui.scaleform.daapi.view.meta.LSBattleStatisticDataControllerMeta

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/last_stand.gui.scaleform.daapi.view.meta.LSBattleStatisticDataControllerMeta
- **Objects:** 5
- **Updated:** 2026-12-02 11:21:30

## Objects

### last_stand.gui.scaleform.daapi.view.meta.LSBattleStatisticDataControllerMeta

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

last_stand/scripts/client/last_stand/gui/scaleform/daapi/view/meta/LSBattleStatisticDataControllerMeta.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "ClassicStatisticsDataController", 
    "LSBattleStatisticDataControllerMeta"
  ]
}

### last_stand.gui.scaleform.daapi.view.meta.LSBattleStatisticDataControllerMeta.ClassicStatisticsDataController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_createExchangeBroker", 
    "_createExchangeCollector"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController"
  ]
}

**Additional Topics:** Statistics and Analytics

### last_stand.gui.scaleform.daapi.view.meta.LSBattleStatisticDataControllerMeta.ClassicStatisticsDataController._createExchangeBroker

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, exchangeCtx)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.LSBattleStatisticDataControllerMeta.ClassicStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### last_stand.gui.scaleform.daapi.view.meta.LSBattleStatisticDataControllerMeta.ClassicStatisticsDataController._createExchangeCollector

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "last_stand.gui.scaleform.daapi.view.meta.LSBattleStatisticDataControllerMeta.ClassicStatisticsDataController"
}

**Additional Topics:** Statistics and Analytics

### last_stand.gui.scaleform.daapi.view.meta.LSBattleStatisticDataControllerMeta.LSBattleStatisticDataControllerMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 2, 
  "attribute_names": [], 
  "bases": [
    "gui.Scaleform.daapi.view.battle.classic.stats_exchange.ClassicStatisticsDataController"
  ]
}

## Relationships

- last_stand.gui.scaleform.daapi.view.meta.LSBattleStatisticDataControllerMeta.LSBattleStatisticDataControllerMeta - **INHERITS** -> gui.Scaleform.daapi.view.battle.classic.stats_exchange.ClassicStatisticsDataController (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.meta.LSBattleStatisticDataControllerMeta.ClassicStatisticsDataController - **INHERITS** -> gui.Scaleform.daapi.view.battle.shared.stats_exchange.stats_ctrl.BattleStatisticsDataController (Runtime class __bases__)
- last_stand.gui.scaleform.daapi.view.meta.LSBattleStatisticDataControllerMeta.ClassicStatisticsDataController - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.meta.LSBattleStatisticDataControllerMeta.ClassicStatisticsDataController._createExchangeCollector (Runtime class dictionary)
- last_stand.gui.scaleform.daapi.view.meta.LSBattleStatisticDataControllerMeta.ClassicStatisticsDataController - **DECLARES_METHOD** -> last_stand.gui.scaleform.daapi.view.meta.LSBattleStatisticDataControllerMeta.ClassicStatisticsDataController._createExchangeBroker (Runtime class dictionary)