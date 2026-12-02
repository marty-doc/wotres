# gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view
- **Objects:** 32
- **Updated:** 2026-12-02 11:01:18

## Objects

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/Scaleform/daapi/view/lobby/epicBattle/epic_quest_progress_view.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "EpicQuestProgressInfoMeta", 
    "EpicQuestProgressView", 
    "IBattleResultsComponent", 
    "IBattleResultsService", 
    "absolute_import", 
    "dependency", 
    "events", 
    "g_eventBus"
  ]
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.EpicQuestProgressInfoMeta

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "as_updateDataS", 
    "showQuestById"
  ], 
  "bases": [
    "gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent"
  ]
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.EpicQuestProgressInfoMeta.as_updateDataS

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, data)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.EpicQuestProgressInfoMeta"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.EpicQuestProgressInfoMeta.showQuestById

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, id, eventType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.EpicQuestProgressInfoMeta"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.EpicQuestProgressView

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_EpicQuestProgressView__battleResults", 
    "_EpicQuestProgressView__getRewards", 
    "setArenaUniqueID", 
    "showQuestById", 
    "updateQuestsInfo"
  ], 
  "bases": [
    "gui.Scaleform.daapi.view.meta.EpicQuestProgressInfoMeta.EpicQuestProgressInfoMeta", 
    "gui.Scaleform.daapi.view.battle_results_window.IBattleResultsComponent"
  ]
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.EpicQuestProgressView._EpicQuestProgressView__getRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (quest)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.EpicQuestProgressView"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.EpicQuestProgressView.setArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.EpicQuestProgressView"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.EpicQuestProgressView.showQuestById

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questId, eventType)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.EpicQuestProgressView"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.EpicQuestProgressView.updateQuestsInfo

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.EpicQuestProgressView"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsComponent

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "setArenaUniqueID"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsComponent.setArenaUniqueID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsComponent"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 24, 
  "attribute_names": [
    "applyAdditionalBonus", 
    "areResultsPosted", 
    "clear", 
    "fini", 
    "getAdditionalXPValue", 
    "getPlayerSatisfactionRating", 
    "getResultsVO", 
    "getStatsCtrl", 
    "getVehicleForArena", 
    "init", 
    "isAddXPBonusApplied", 
    "isAddXPBonusEnabled", 
    "isCrewSameForArena", 
    "isXPToTManSameForArena", 
    "notifyBattleResultsPosted", 
    "onResultPosted", 
    "postResult", 
    "requestEmblem", 
    "requestResults", 
    "saveStatsSorting", 
    "submitPlayerSatisfactionRating"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService.applyAdditionalBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService.areResultsPosted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService.getAdditionalXPValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService.getPlayerSatisfactionRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService.getResultsVO

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService.getStatsCtrl

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService.getVehicleForArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService.isAddXPBonusApplied

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService.isAddXPBonusEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService.isCrewSameForArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService.isXPToTManSameForArena

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService"
}

**Additional Topics:** Battle Logic

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService.notifyBattleResultsPosted

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService.postResult

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService.requestEmblem

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService.requestResults

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService.saveStatsSorting

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, bonusType, iconType, sortDirection)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService"
}

### gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService.submitPlayerSatisfactionRating

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, arenaUniqueID, rating)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService"
}

## Relationships

- gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.EpicQuestProgressView - **INHERITS** -> gui.Scaleform.daapi.view.meta.EpicQuestProgressInfoMeta.EpicQuestProgressInfoMeta (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.EpicQuestProgressView - **INHERITS** -> gui.Scaleform.daapi.view.battle_results_window.IBattleResultsComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.EpicQuestProgressView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.EpicQuestProgressView.showQuestById (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.EpicQuestProgressView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.EpicQuestProgressView.updateQuestsInfo (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.EpicQuestProgressView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.EpicQuestProgressView.setArenaUniqueID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.EpicQuestProgressView - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.EpicQuestProgressView._EpicQuestProgressView__getRewards (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService.getPlayerSatisfactionRating (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService.isAddXPBonusEnabled (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService.notifyBattleResultsPosted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService.getResultsVO (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService.fini (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService.isCrewSameForArena (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService.requestResults (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService.requestEmblem (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService.isAddXPBonusApplied (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService.areResultsPosted (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService.applyAdditionalBonus (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService.getAdditionalXPValue (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService.saveStatsSorting (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService.clear (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService.postResult (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService.init (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService.getVehicleForArena (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService.getStatsCtrl (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService.isXPToTManSameForArena (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsService.submitPlayerSatisfactionRating (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.EpicQuestProgressInfoMeta - **INHERITS** -> gui.Scaleform.framework.entities.BaseDAAPIComponent.BaseDAAPIComponent (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.EpicQuestProgressInfoMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.EpicQuestProgressInfoMeta.as_updateDataS (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.EpicQuestProgressInfoMeta - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.EpicQuestProgressInfoMeta.showQuestById (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsComponent - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsComponent - **DECLARES_METHOD** -> gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view.IBattleResultsComponent.setArenaUniqueID (Runtime class dictionary)
- gui.Scaleform.daapi.view.lobby.epicBattle.epic_quest_progress_view - **IMPORTS** -> gui.shared.events (Runtime module namespace reference)