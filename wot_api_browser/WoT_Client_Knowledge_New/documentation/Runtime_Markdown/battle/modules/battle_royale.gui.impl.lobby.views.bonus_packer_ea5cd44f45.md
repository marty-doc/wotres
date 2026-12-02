# battle_royale.gui.impl.lobby.views.bonus_packer

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Battle Logic
- **Identifier:** REPL://module/battle_royale.gui.impl.lobby.views.bonus_packer
- **Objects:** 181
- **Updated:** 2026-12-02 10:57:43

## Objects

### battle_royale.gui.impl.lobby.views.bonus_packer

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

battle_royale/scripts/client/battle_royale/gui/impl/lobby/views/bonus_packer.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 44, 
  "attribute_names": [
    "BRBattlePassPointsBonusPacker", 
    "BRTokenBonusUIPacker", 
    "BR_PROGRESSION_TOKEN", 
    "BattlePassPointsBonusPacker", 
    "BonusModel", 
    "COMPLEX_TOKEN", 
    "CONDITION_GROUP_AND", 
    "CONDITION_GROUP_OR", 
    "ConditionGroupModel", 
    "CurrenciesBonusUIPacker", 
    "Currency", 
    "ExtendedCurrencyBonusUIPacker", 
    "IBRProgressionOnTokensController", 
    "IEventsCache", 
    "MISSIONS_STATES", 
    "R", 
    "RewardItemModel", 
    "STP_COIN", 
    "SimpleBonusUIPacker", 
    "TokenBonusUIPacker", 
    "_buildDescription", 
    "_getSortKey", 
    "absolute_import", 
    "backport", 
    "createTooltipData", 
    "dependency", 
    "findFirstConditionModel", 
    "getBattlePassBonusPacker", 
    "getBonusPacker", 
    "getEventUIDataPacker", 
    "getFirstConditionModelFromQuestModel", 
    "getLocalizedBonusName", 
    "makeTooltip", 
    "mergeBonuses", 
    "packMissionItem", 
    "packQuestBonuses", 
    "splitBonuses", 
    "typing"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.bonus_packer.BRBattlePassPointsBonusPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getBonusModel", 
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BattlePassPointsBonusPacker"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.bonus_packer.BRBattlePassPointsBonusPacker._getBonusModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.BRBattlePassPointsBonusPacker"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.bonus_packer.BRBattlePassPointsBonusPacker._packSingleBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.BRBattlePassPointsBonusPacker"
}

**Additional Topics:** User Interface, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.bonus_packer.BRTokenBonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_BRTokenBonusUIPacker__getBRProgressionTooltip", 
    "_brProgressionController", 
    "_getTokenBonusPackers", 
    "_getTokenBonusType", 
    "_getTooltipsPackers"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.TokenBonusUIPacker"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.bonus_packer.BRTokenBonusUIPacker._BRTokenBonusUIPacker__getBRProgressionTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.BRTokenBonusUIPacker"
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.bonus_packer.BRTokenBonusUIPacker._getTokenBonusPackers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.BRTokenBonusUIPacker"
}

**Additional Topics:** User Interface, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.bonus_packer.BRTokenBonusUIPacker._getTokenBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tokenID, complexToken)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.BRTokenBonusUIPacker"
}

**Additional Topics:** User Interface, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.bonus_packer.BRTokenBonusUIPacker._getTooltipsPackers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.BRTokenBonusUIPacker"
}

**Additional Topics:** User Interface, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.bonus_packer.BR_PROGRESSION_TOKEN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

BRProgressionToken

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.bonus_packer.BattlePassPointsBonusPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getToolTip", 
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.SimpleBonusUIPacker"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.bonus_packer.BattlePassPointsBonusPacker._getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.BattlePassPointsBonusPacker"
}

**Additional Topics:** User Interface, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.bonus_packer.BattlePassPointsBonusPacker._packSingleBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.BattlePassPointsBonusPacker"
}

**Additional Topics:** User Interface, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.bonus_packer.BonusModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 21, 
  "attribute_names": [
    "_initialize", 
    "getIndex", 
    "getIsCompensation", 
    "getLabel", 
    "getName", 
    "getProbability", 
    "getTooltipContentId", 
    "getTooltipId", 
    "getValue", 
    "setIndex", 
    "setIsCompensation", 
    "setLabel", 
    "setName", 
    "setProbability", 
    "setTooltipContentId", 
    "setTooltipId", 
    "setValue"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.bonus_packer.BonusModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.BonusModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.bonus_packer.BonusModel.getIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.BonusModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.bonus_packer.BonusModel.getIsCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.BonusModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.bonus_packer.BonusModel.getLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.BonusModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.bonus_packer.BonusModel.getName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.BonusModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.bonus_packer.BonusModel.getProbability

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.BonusModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.bonus_packer.BonusModel.getTooltipContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.BonusModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.bonus_packer.BonusModel.getTooltipId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.BonusModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.bonus_packer.BonusModel.getValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.BonusModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.bonus_packer.BonusModel.setIndex

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.BonusModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.bonus_packer.BonusModel.setIsCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.BonusModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.bonus_packer.BonusModel.setLabel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.BonusModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.bonus_packer.BonusModel.setName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.BonusModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.bonus_packer.BonusModel.setProbability

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.BonusModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.bonus_packer.BonusModel.setTooltipContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.BonusModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.bonus_packer.BonusModel.setTooltipId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.BonusModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.bonus_packer.BonusModel.setValue

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.BonusModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.bonus_packer.COMPLEX_TOKEN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

complex_token

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.bonus_packer.CONDITION_GROUP_AND

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

and

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.bonus_packer.CONDITION_GROUP_OR

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

or

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.bonus_packer.ConditionGroupModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_initialize", 
    "getItems", 
    "setItems"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.missions.conditions.condition_base_model.ConditionBaseModel"
  ]
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.bonus_packer.ConditionGroupModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.ConditionGroupModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.bonus_packer.ConditionGroupModel.getItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.ConditionGroupModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.bonus_packer.ConditionGroupModel.setItems

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.ConditionGroupModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.bonus_packer.CurrenciesBonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "_getBonusModel", 
    "_getContentId", 
    "_pack", 
    "_packCommon", 
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.SimpleBonusUIPacker"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.bonus_packer.CurrenciesBonusUIPacker._getBonusModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.CurrenciesBonusUIPacker"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.bonus_packer.CurrenciesBonusUIPacker._getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.CurrenciesBonusUIPacker"
}

**Additional Topics:** User Interface, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.bonus_packer.CurrenciesBonusUIPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.CurrenciesBonusUIPacker"
}

**Additional Topics:** User Interface, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.bonus_packer.CurrenciesBonusUIPacker._packCommon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.CurrenciesBonusUIPacker"
}

**Additional Topics:** User Interface, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.bonus_packer.CurrenciesBonusUIPacker._packSingleBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.CurrenciesBonusUIPacker"
}

**Additional Topics:** User Interface, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.bonus_packer.Currency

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

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.bonus_packer.Currency.convertExternal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.Currency"
}

**Additional Topics:** User Interface, Equipment and Consumables, Localization and Text, Progression and Economy

### battle_royale.gui.impl.lobby.views.bonus_packer.Currency.currencyExternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.Currency"
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.bonus_packer.Currency.currencyInternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.Currency"
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.bonus_packer.ExtendedCurrencyBonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_getBonusModel", 
    "_pack", 
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.SimpleBonusUIPacker"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.bonus_packer.ExtendedCurrencyBonusUIPacker._getBonusModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.ExtendedCurrencyBonusUIPacker"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.bonus_packer.ExtendedCurrencyBonusUIPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.ExtendedCurrencyBonusUIPacker"
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.bonus_packer.ExtendedCurrencyBonusUIPacker._packSingleBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.ExtendedCurrencyBonusUIPacker"
}

**Additional Topics:** User Interface, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.bonus_packer.IBRProgressionOnTokensController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "PROGRESSION_COMPLETE_TOKEN", 
    "fini", 
    "getCurPoints", 
    "getPrevPoints", 
    "getProgessionPointsData", 
    "getProgressionData", 
    "init", 
    "isEnabled", 
    "isFinished", 
    "onProgressPointsUpdated", 
    "onSettingsChanged", 
    "progressionToken", 
    "saveCurPoints", 
    "setSettings"
  ], 
  "bases": [
    "skeletons.gui.game_control.IGameController"
  ]
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.bonus_packer.IBRProgressionOnTokensController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.IBRProgressionOnTokensController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.bonus_packer.IBRProgressionOnTokensController.getCurPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.IBRProgressionOnTokensController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.bonus_packer.IBRProgressionOnTokensController.getPrevPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.IBRProgressionOnTokensController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.bonus_packer.IBRProgressionOnTokensController.getProgessionPointsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.IBRProgressionOnTokensController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.bonus_packer.IBRProgressionOnTokensController.getProgressionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.IBRProgressionOnTokensController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.bonus_packer.IBRProgressionOnTokensController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.IBRProgressionOnTokensController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.bonus_packer.IBRProgressionOnTokensController.isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.IBRProgressionOnTokensController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.bonus_packer.IBRProgressionOnTokensController.isFinished

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.IBRProgressionOnTokensController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.bonus_packer.IBRProgressionOnTokensController.saveCurPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.IBRProgressionOnTokensController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.bonus_packer.IBRProgressionOnTokensController.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.IBRProgressionOnTokensController"
}

**Additional Topics:** User Interface, Entities and Components, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache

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

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.clear

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.dailyQuests

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, Missions and Objectives

### battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getActionEntities

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getActions

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getActiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, Missions and Objectives

### battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getAdvisableQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, Missions and Objectives

### battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getAffectedAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getAllEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getAllQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, Missions and Objectives

### battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getAnnouncedActions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getBalancedSquadBounds

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getBattleQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, Missions and Objectives

### battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getBoosterAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache"
}

**Additional Topics:** Equipment and Consumables, User Interface, Events and Handlers

### battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getCompensation

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getCurrentEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getDailyEpicQuest

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, Missions and Objectives

### battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getDailyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, Missions and Objectives

### battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getEconomicsAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getEvents

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getFutureEvents

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getGroups

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getHiddenQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, Missions and Objectives

### battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getItemAction

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getLobbyHeaderTabCounter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache"
}

**Additional Topics:** User Interface, Statistics and Analytics, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getLockedPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache"
}

**Additional Topics:** User Interface, Missions and Objectives, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getLockedQuestTypes

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, branch)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, Missions and Objectives

### battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getMotiveQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, Missions and Objectives

### battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getPersonalMissions

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache"
}

**Additional Topics:** User Interface, Missions and Objectives, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getPremiumQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, Missions and Objectives

### battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getProgressiveReward

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, Progression and Economy

### battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, Missions and Objectives

### battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, Missions and Objectives

### battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getQuestsByIDs

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qIDs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, Missions and Objectives

### battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getQuestsByTokenBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, Missions and Objectives

### battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getQuestsByTokenRequirement

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, Missions and Objectives

### battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getQuestsDossierBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, Missions and Objectives

### battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getRankedQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getRentAction

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, item, rentPackage)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getSquadBonusLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getSquadPenaltyLevelDistance

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getSquadXPFactor

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getSquadZeroBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getUngroupedBasicQuestByID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, qID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, Missions and Objectives

### battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getWeeklyQuests

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, Missions and Objectives

### battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.hasQuestDelayedRewards

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, questID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, Missions and Objectives

### battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.isBalancedSquadEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.isSquadXpFactorsEnabled

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.isStarted

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.prefetcher

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.questsProgress

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers, Missions and Objectives

### battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.start

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.stop

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.update

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache"
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.waitForSync

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache"
}

**Additional Topics:** User Interface, Client-Server Communication, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.bonus_packer.MISSIONS_STATES

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 13, 
  "attribute_names": [
    "COMPLETED", 
    "DISABLED", 
    "EVENT_STATUS", 
    "FULL_COMPLETED", 
    "IN_PROGRESS", 
    "IS_ON_PAUSE", 
    "NONE", 
    "NOT_AVAILABLE", 
    "WRONG_TIME"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables, Missions and Objectives

### battle_royale.gui.impl.lobby.views.bonus_packer.R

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

**Additional Topics:** User Interface, XML and Game Configuration, Equipment and Consumables, Resources and Configuration

### battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 26, 
  "attribute_names": [
    "SIZE_ADAPTIVE", 
    "SIZE_BIG", 
    "SIZE_SMALL", 
    "_initialize", 
    "getBigIcon", 
    "getIcon", 
    "getId", 
    "getIsCollectionEntity", 
    "getItem", 
    "getItemType", 
    "getOverlayType", 
    "getType", 
    "getUserName", 
    "setBigIcon", 
    "setIcon", 
    "setId", 
    "setIsCollectionEntity", 
    "setItem", 
    "setItemType", 
    "setOverlayType", 
    "setType", 
    "setUserName"
  ], 
  "bases": [
    "gui.impl.gen.view_models.common.missions.bonuses.bonus_model.BonusModel"
  ]
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel.getBigIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel.getIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel.getId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel.getIsCollectionEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, BigWorld Engine, Entities and Components

### battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel.getItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel.getItemType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel.getOverlayType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel.getUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel.setBigIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel.setIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel.setId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel.setIsCollectionEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, BigWorld Engine, Entities and Components

### battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel.setItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel.setItemType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel.setOverlayType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel.setType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel.setUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Progression and Economy

### battle_royale.gui.impl.lobby.views.bonus_packer.STP_COIN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

stpcoin

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.bonus_packer.SimpleBonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_getBonusModel", 
    "_pack", 
    "_packSingleBonus"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.bonus_packer.SimpleBonusUIPacker._getBonusModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.SimpleBonusUIPacker"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.bonus_packer.SimpleBonusUIPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.SimpleBonusUIPacker"
}

**Additional Topics:** User Interface, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.bonus_packer.SimpleBonusUIPacker._packSingleBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.SimpleBonusUIPacker"
}

**Additional Topics:** User Interface, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 27, 
  "attribute_names": [
    "_BATTLE_BONUS_X5_TOKEN_SOURCE", 
    "_CREW_BONUS_X3_TOKEN_SOURCE", 
    "_GOLD_MISSION_TOKEN_SOURCE", 
    "_PM_POINTS_TOKEN_SOURCE", 
    "_RANKED_TOKEN_SOURCE", 
    "_TokenBonusUIPacker__getBonusFactorTooltip", 
    "_TokenBonusUIPacker__getComplexToolTip", 
    "_TokenBonusUIPacker__getExchangeRateTooltip", 
    "_TokenBonusUIPacker__getGoldMissionTooltip", 
    "_TokenBonusUIPacker__getPMPointsTooltip", 
    "_TokenBonusUIPacker__getRankedPointToolTip", 
    "_TokenBonusUIPacker__packBonusQuestToken", 
    "_TokenBonusUIPacker__packComplexToken", 
    "_TokenBonusUIPacker__packExchangeRateToken", 
    "_TokenBonusUIPacker__packGoldMissionToken", 
    "_TokenBonusUIPacker__packRankedToken", 
    "_eventsCache", 
    "_getContentId", 
    "_getTokenBonusPackers", 
    "_getTokenBonusType", 
    "_getToolTip", 
    "_getTooltipsPackers", 
    "_isTokenForTooltipValid", 
    "_pack", 
    "_packToken"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.BaseBonusUIPacker"
  ]
}

**Additional Topics:** User Interface, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__getBonusFactorTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker"
}

**Additional Topics:** User Interface, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__getComplexToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, complexToken, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker"
}

**Additional Topics:** User Interface, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__getExchangeRateTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, _, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker"
}

**Additional Topics:** User Interface, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__getGoldMissionTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, complexToken, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker"
}

**Additional Topics:** User Interface, Equipment and Consumables, Missions and Objectives

### battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__getPMPointsTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker"
}

**Additional Topics:** User Interface, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__getRankedPointToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__packBonusQuestToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker"
}

**Additional Topics:** User Interface, Equipment and Consumables, Missions and Objectives

### battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__packComplexToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, bonus, complexToken, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker"
}

**Additional Topics:** User Interface, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__packExchangeRateToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, bonus, _, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker"
}

**Additional Topics:** User Interface, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__packGoldMissionToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, bonus, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker"
}

**Additional Topics:** User Interface, Equipment and Consumables, Missions and Objectives

### battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__packRankedToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, bonus, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker"
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker._getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker"
}

**Additional Topics:** User Interface, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker._getTokenBonusPackers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker"
}

**Additional Topics:** User Interface, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker._getTokenBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tokenID, complexToken)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker"
}

**Additional Topics:** User Interface, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker._getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker"
}

**Additional Topics:** User Interface, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker._getTooltipsPackers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker"
}

**Additional Topics:** User Interface, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker._isTokenForTooltipValid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker"
}

**Additional Topics:** User Interface, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker"
}

**Additional Topics:** User Interface, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker._packToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusPacker, bonus, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker"
}

**Additional Topics:** User Interface, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.bonus_packer._buildDescription

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (conditionalModel)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.bonus_packer._getSortKey

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (order)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.bonus_packer.createTooltipData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tooltip=, isSpecial=False, specialAlias=, specialArgs=, isWulfTooltip=False)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.bonus_packer.findFirstConditionModel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (root)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.bonus_packer.getBattlePassBonusPacker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.bonus_packer.getBonusPacker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.bonus_packer.getEventUIDataPacker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (event)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables, Events and Handlers

### battle_royale.gui.impl.lobby.views.bonus_packer.getFirstConditionModelFromQuestModel

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (dailyQuestModel)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Battle Modes and Scenarios, Equipment and Consumables, Missions and Objectives

### battle_royale.gui.impl.lobby.views.bonus_packer.getLocalizedBonusName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.bonus_packer.makeTooltip

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (header=, body=, note=, attention=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.bonus_packer.mergeBonuses

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonuses)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables

### battle_royale.gui.impl.lobby.views.bonus_packer.packMissionItem

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables, Missions and Objectives

### battle_royale.gui.impl.lobby.views.bonus_packer.packQuestBonuses

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables, Missions and Objectives

### battle_royale.gui.impl.lobby.views.bonus_packer.splitBonuses

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (bonuses)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Equipment and Consumables

## Relationships

- battle_royale.gui.impl.lobby.views.bonus_packer.ConditionGroupModel - **INHERITS** -> gui.impl.gen.view_models.common.missions.conditions.condition_base_model.ConditionBaseModel (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.bonus_packer.ConditionGroupModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.bonus_packer.ConditionGroupModel.setItems (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.ConditionGroupModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.bonus_packer.ConditionGroupModel.getItems (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.ConditionGroupModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.bonus_packer.ConditionGroupModel._initialize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.CurrenciesBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.SimpleBonusUIPacker (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.bonus_packer.CurrenciesBonusUIPacker - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.bonus_packer.CurrenciesBonusUIPacker._packCommon (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.CurrenciesBonusUIPacker - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.bonus_packer.CurrenciesBonusUIPacker._packSingleBonus (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.CurrenciesBonusUIPacker - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.bonus_packer.CurrenciesBonusUIPacker._getContentId (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.CurrenciesBonusUIPacker - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.bonus_packer.CurrenciesBonusUIPacker._getBonusModel (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.CurrenciesBonusUIPacker - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.bonus_packer.CurrenciesBonusUIPacker._pack (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.BRBattlePassPointsBonusPacker - **INHERITS** -> gui.shared.missions.packers.bonus.BattlePassPointsBonusPacker (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.bonus_packer.BRBattlePassPointsBonusPacker - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.bonus_packer.BRBattlePassPointsBonusPacker._packSingleBonus (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.BRBattlePassPointsBonusPacker - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.bonus_packer.BRBattlePassPointsBonusPacker._getBonusModel (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer - **IMPORTS** -> typing (Runtime module namespace reference)
- battle_royale.gui.impl.lobby.views.bonus_packer.BattlePassPointsBonusPacker - **INHERITS** -> gui.shared.missions.packers.bonus.SimpleBonusUIPacker (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.bonus_packer.BattlePassPointsBonusPacker - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.bonus_packer.BattlePassPointsBonusPacker._packSingleBonus (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.BattlePassPointsBonusPacker - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.bonus_packer.BattlePassPointsBonusPacker._getToolTip (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.SimpleBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.bonus_packer.SimpleBonusUIPacker - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.bonus_packer.SimpleBonusUIPacker._packSingleBonus (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.SimpleBonusUIPacker - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.bonus_packer.SimpleBonusUIPacker._getBonusModel (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.SimpleBonusUIPacker - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.bonus_packer.SimpleBonusUIPacker._pack (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__getGoldMissionTooltip (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker._getToolTip (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker._getTokenBonusType (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker._getTooltipsPackers (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker._getTokenBonusPackers (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__getBonusFactorTooltip (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__packComplexToken (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker._getContentId (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker._pack (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__getPMPointsTooltip (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__packGoldMissionToken (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__packRankedToken (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker._isTokenForTooltipValid (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker._packToken (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__packBonusQuestToken (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__getComplexToolTip (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__getRankedPointToolTip (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__packExchangeRateToken (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.bonus_packer.TokenBonusUIPacker._TokenBonusUIPacker__getExchangeRateTooltip (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.MISSIONS_STATES - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.bonus_packer.BRTokenBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.TokenBonusUIPacker (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.bonus_packer.BRTokenBonusUIPacker - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.bonus_packer.BRTokenBonusUIPacker._getTokenBonusType (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.BRTokenBonusUIPacker - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.bonus_packer.BRTokenBonusUIPacker._getTooltipsPackers (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.BRTokenBonusUIPacker - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.bonus_packer.BRTokenBonusUIPacker._getTokenBonusPackers (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.BRTokenBonusUIPacker - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.bonus_packer.BRTokenBonusUIPacker._BRTokenBonusUIPacker__getBRProgressionTooltip (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.BonusModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.bonus_packer.BonusModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.bonus_packer.BonusModel.getTooltipId (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.BonusModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.bonus_packer.BonusModel.setValue (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.BonusModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.bonus_packer.BonusModel.setName (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.BonusModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.bonus_packer.BonusModel.setIndex (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.BonusModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.bonus_packer.BonusModel.getLabel (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.BonusModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.bonus_packer.BonusModel.setIsCompensation (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.BonusModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.bonus_packer.BonusModel.setTooltipContentId (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.BonusModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.bonus_packer.BonusModel.getProbability (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.BonusModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.bonus_packer.BonusModel.getIndex (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.BonusModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.bonus_packer.BonusModel.setLabel (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.BonusModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.bonus_packer.BonusModel.setProbability (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.BonusModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.bonus_packer.BonusModel.getName (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.BonusModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.bonus_packer.BonusModel.getTooltipContentId (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.BonusModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.bonus_packer.BonusModel.getValue (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.BonusModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.bonus_packer.BonusModel.getIsCompensation (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.BonusModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.bonus_packer.BonusModel.setTooltipId (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.BonusModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.bonus_packer.BonusModel._initialize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.Currency - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.bonus_packer.Currency - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.bonus_packer.Currency.currencyExternalName (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.Currency - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.bonus_packer.Currency.currencyInternalName (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.Currency - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.bonus_packer.Currency.convertExternal (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.dailyQuests (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getSquadXPFactor (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getGroups (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.prefetcher (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.fini (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getAnnouncedActions (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getActiveQuests (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getAllQuests (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.questsProgress (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getCompensation (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getQuestsByIDs (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getLobbyHeaderTabCounter (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.isBalancedSquadEnabled (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getBattleQuests (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getQuestsByTokenRequirement (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.isStarted (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getCurrentEvents (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.start (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.isSquadXpFactorsEnabled (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getQuests (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getPremiumQuests (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getMotiveQuests (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getDailyQuests (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.waitForSync (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.stop (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getLockedPersonalMissions (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getUngroupedBasicQuestByID (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getActionEntities (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getRankedQuests (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.init (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getAllEvents (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getWeeklyQuests (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.clear (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getHiddenQuests (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getQuestByID (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getAffectedAction (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getSquadBonusLevelDistance (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getProgressiveReward (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getRentAction (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getEvents (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getEconomicsAction (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getLockedQuestTypes (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.hasQuestDelayedRewards (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getActions (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getSquadZeroBonuses (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getBalancedSquadBounds (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.update (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getAdvisableQuests (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getPersonalMissions (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getQuestsByTokenBonus (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getItemAction (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getBoosterAction (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getDailyEpicQuest (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getSquadPenaltyLevelDistance (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getQuestsDossierBonuses (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.bonus_packer.IEventsCache.getFutureEvents (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel - **INHERITS** -> gui.impl.gen.view_models.common.missions.bonuses.bonus_model.BonusModel (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel.setUserName (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel.getItem (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel.getOverlayType (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel.getType (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel.setItem (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel.setBigIcon (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel.setOverlayType (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel.getBigIcon (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel.setType (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel.setIsCollectionEntity (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel.getIsCollectionEntity (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel.setItemType (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel.getIcon (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel._initialize (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel.getItemType (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel.getId (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel.setId (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel.getUserName (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.bonus_packer.RewardItemModel.setIcon (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.IBRProgressionOnTokensController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.bonus_packer.IBRProgressionOnTokensController - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.bonus_packer.IBRProgressionOnTokensController.isFinished (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.bonus_packer.IBRProgressionOnTokensController - **DECLARES_PROPERTY** -> battle_royale.gui.impl.lobby.views.bonus_packer.IBRProgressionOnTokensController.isEnabled (Runtime property descriptor)
- battle_royale.gui.impl.lobby.views.bonus_packer.IBRProgressionOnTokensController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.bonus_packer.IBRProgressionOnTokensController.getPrevPoints (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.IBRProgressionOnTokensController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.bonus_packer.IBRProgressionOnTokensController.getCurPoints (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.IBRProgressionOnTokensController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.bonus_packer.IBRProgressionOnTokensController.fini (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.IBRProgressionOnTokensController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.bonus_packer.IBRProgressionOnTokensController.init (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.IBRProgressionOnTokensController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.bonus_packer.IBRProgressionOnTokensController.saveCurPoints (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.IBRProgressionOnTokensController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.bonus_packer.IBRProgressionOnTokensController.setSettings (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.IBRProgressionOnTokensController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.bonus_packer.IBRProgressionOnTokensController.getProgressionData (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.IBRProgressionOnTokensController - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.bonus_packer.IBRProgressionOnTokensController.getProgessionPointsData (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.ExtendedCurrencyBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.SimpleBonusUIPacker (Runtime class __bases__)
- battle_royale.gui.impl.lobby.views.bonus_packer.ExtendedCurrencyBonusUIPacker - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.bonus_packer.ExtendedCurrencyBonusUIPacker._packSingleBonus (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.ExtendedCurrencyBonusUIPacker - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.bonus_packer.ExtendedCurrencyBonusUIPacker._getBonusModel (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer.ExtendedCurrencyBonusUIPacker - **DECLARES_METHOD** -> battle_royale.gui.impl.lobby.views.bonus_packer.ExtendedCurrencyBonusUIPacker._pack (Runtime class dictionary)
- battle_royale.gui.impl.lobby.views.bonus_packer - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)