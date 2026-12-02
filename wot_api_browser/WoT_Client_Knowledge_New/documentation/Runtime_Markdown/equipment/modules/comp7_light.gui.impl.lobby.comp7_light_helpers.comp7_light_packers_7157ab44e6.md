# comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers
- **Objects:** 87
- **Updated:** 2026-12-02 10:58:42

## Objects

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7_light/scripts/client/comp7_light/gui/impl/lobby/comp7_light_helpers/comp7_light_packers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 29, 
  "attribute_names": [
    "COMPLEX_TOKEN", 
    "Comp7LightDailyQuestUIDataPacker", 
    "Comp7LightTokenBonusUIPacker", 
    "Currency", 
    "DailyQuestUIDataPacker", 
    "EVENT_TYPE", 
    "IComp7LightProgressionController", 
    "R", 
    "RewardItemModel", 
    "SimpleBonusUIPacker", 
    "TokenBonusUIPacker", 
    "_CurrencyBonusUIPacker", 
    "absolute_import", 
    "backport", 
    "createTooltipData", 
    "dependency", 
    "getBattlePassBonusPacker", 
    "getComp7LightBonusPacker", 
    "getComp7LightEventUIDataPacker", 
    "getLocalizedBonusName", 
    "makeTooltip", 
    "packQuestBonusModelAndTooltipData", 
    "typing"
  ]
}

**Additional Topics:** User Interface

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.COMPLEX_TOKEN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

complex_token

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** User Interface

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.Comp7LightDailyQuestUIDataPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 3, 
  "attribute_names": [
    "_packBonuses"
  ], 
  "bases": [
    "gui.shared.missions.packers.events.DailyQuestUIDataPacker"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.Comp7LightDailyQuestUIDataPacker._packBonuses

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.Comp7LightDailyQuestUIDataPacker"
}

**Additional Topics:** User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.Comp7LightTokenBonusUIPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_COMP7_LIGHT_PROGRESSION_TOKEN", 
    "_Comp7LightTokenBonusUIPacker__getComp7LightProgressionTooltip", 
    "_comp7LightProgressionController", 
    "_getTokenBonusPackers", 
    "_getTokenBonusType", 
    "_getTooltipsPackers"
  ], 
  "bases": [
    "gui.shared.missions.packers.bonus.TokenBonusUIPacker"
  ]
}

**Additional Topics:** User Interface

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.Comp7LightTokenBonusUIPacker._Comp7LightTokenBonusUIPacker__getComp7LightProgressionTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.Comp7LightTokenBonusUIPacker"
}

**Additional Topics:** User Interface, Progression and Economy

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.Comp7LightTokenBonusUIPacker._getTokenBonusPackers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.Comp7LightTokenBonusUIPacker"
}

**Additional Topics:** User Interface

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.Comp7LightTokenBonusUIPacker._getTokenBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tokenID, complexToken)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.Comp7LightTokenBonusUIPacker"
}

**Additional Topics:** User Interface

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.Comp7LightTokenBonusUIPacker._getTooltipsPackers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.Comp7LightTokenBonusUIPacker"
}

**Additional Topics:** User Interface

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.Currency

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

**Additional Topics:** User Interface, Progression and Economy

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.Currency.convertExternal

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, **kwargs)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.Currency"
}

**Additional Topics:** User Interface, Localization and Text, Progression and Economy

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.Currency.currencyExternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.Currency"
}

**Additional Topics:** User Interface, Progression and Economy

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.Currency.currencyInternalName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, currencyName)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.Currency"
}

**Additional Topics:** User Interface, Progression and Economy

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.DailyQuestUIDataPacker

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 5, 
  "attribute_names": [
    "_resolveQuestIcon", 
    "eventsCache", 
    "pack"
  ], 
  "bases": [
    "gui.shared.missions.packers.events.BattleQuestUIDataPacker"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.DailyQuestUIDataPacker._resolveQuestIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, model)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.DailyQuestUIDataPacker"
}

**Additional Topics:** User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.DailyQuestUIDataPacker.pack

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.DailyQuestUIDataPacker"
}

**Additional Topics:** User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.EVENT_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 30, 
  "attribute_names": [
    "ACTION", 
    "BATTLE_QUEST", 
    "C11N_PROGRESSION", 
    "ELEN_QUEST", 
    "GROUP", 
    "HANGAR_QUEST", 
    "LAST", 
    "LIKE_BATTLE_QUESTS", 
    "LIKE_TOKEN_QUESTS", 
    "MISC_DATA_RANGE", 
    "MOTIVE_QUEST", 
    "NAME_TO_TYPE", 
    "NT_QUEST", 
    "ONE_BONUS_QUEST", 
    "PERSONAL_MISSION", 
    "PERSONAL_QUEST", 
    "POTAPOV_QUEST", 
    "QUESTS_WITH_SHOP_BUTTON", 
    "QUEST_RANGE", 
    "QUEST_USE_FOR_C11N_PROGRESS", 
    "QUEST_WITHOUT_DYNAMIC_UPDATE", 
    "QUEST_WITH_DYNAMIC_CLIENT_DATA", 
    "RANKED_QUEST", 
    "REF_SYSTEM_QUEST_DEPRECATED", 
    "SHARED_QUESTS", 
    "TOKEN_QUEST", 
    "TUTORIAL", 
    "TYPE_TO_NAME"
  ], 
  "bases": []
}

**Additional Topics:** Events and Handlers, User Interface

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.IComp7LightProgressionController

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 17, 
  "attribute_names": [
    "fini", 
    "getCurPoints", 
    "getCurrentStageData", 
    "getPrevPoints", 
    "getProgessionPointsData", 
    "getProgressionData", 
    "getProgressionLevelsData", 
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

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.IComp7LightProgressionController.fini

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.IComp7LightProgressionController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.IComp7LightProgressionController.getCurPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.IComp7LightProgressionController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.IComp7LightProgressionController.getCurrentStageData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.IComp7LightProgressionController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.IComp7LightProgressionController.getPrevPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.IComp7LightProgressionController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.IComp7LightProgressionController.getProgessionPointsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.IComp7LightProgressionController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.IComp7LightProgressionController.getProgressionData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.IComp7LightProgressionController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.IComp7LightProgressionController.getProgressionLevelsData

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.IComp7LightProgressionController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.IComp7LightProgressionController.init

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.IComp7LightProgressionController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.IComp7LightProgressionController.isEnabled

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.IComp7LightProgressionController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.IComp7LightProgressionController.isFinished

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.IComp7LightProgressionController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.IComp7LightProgressionController.progressionToken

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.IComp7LightProgressionController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.IComp7LightProgressionController.saveCurPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.IComp7LightProgressionController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.IComp7LightProgressionController.setSettings

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, settings)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.IComp7LightProgressionController"
}

**Additional Topics:** Entities and Components, User Interface, Progression and Economy, Resources and Configuration

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.R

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

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel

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

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel.getBigIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel.getIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel.getId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel.getIsCollectionEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, User Interface

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel.getItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel.getItemType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel.getOverlayType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel.getType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel.getUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel.setBigIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel.setIcon

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel.setId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel.setIsCollectionEntity

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, BigWorld Engine, Entities and Components, User Interface

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel.setItem

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel.setItemType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel.setOverlayType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel.setType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel.setUserName

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.SimpleBonusUIPacker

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

**Additional Topics:** User Interface

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.SimpleBonusUIPacker._getBonusModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.SimpleBonusUIPacker"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.SimpleBonusUIPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.SimpleBonusUIPacker"
}

**Additional Topics:** User Interface

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.SimpleBonusUIPacker._packSingleBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.SimpleBonusUIPacker"
}

**Additional Topics:** User Interface

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker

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

**Additional Topics:** User Interface

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker._TokenBonusUIPacker__getBonusFactorTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker"
}

**Additional Topics:** User Interface

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker._TokenBonusUIPacker__getComplexToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, complexToken, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker"
}

**Additional Topics:** User Interface

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker._TokenBonusUIPacker__getExchangeRateTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, _, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker"
}

**Additional Topics:** User Interface

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker._TokenBonusUIPacker__getGoldMissionTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, complexToken, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker._TokenBonusUIPacker__getPMPointsTooltip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker"
}

**Additional Topics:** User Interface

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker._TokenBonusUIPacker__getRankedPointToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, *_)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker._TokenBonusUIPacker__packBonusQuestToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, name)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker._TokenBonusUIPacker__packComplexToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, bonus, complexToken, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker"
}

**Additional Topics:** User Interface

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker._TokenBonusUIPacker__packExchangeRateToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, bonus, _, token)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker"
}

**Additional Topics:** User Interface

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker._TokenBonusUIPacker__packGoldMissionToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, bonus, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker"
}

**Additional Topics:** User Interface, Missions and Objectives

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker._TokenBonusUIPacker__packRankedToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, model, bonus, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker._getContentId

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker"
}

**Additional Topics:** User Interface

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker._getTokenBonusPackers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker"
}

**Additional Topics:** User Interface

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker._getTokenBonusType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tokenID, complexToken)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker"
}

**Additional Topics:** User Interface

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker._getToolTip

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker"
}

**Additional Topics:** User Interface

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker._getTooltipsPackers

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker"
}

**Additional Topics:** User Interface

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker._isTokenForTooltipValid

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, tokenID)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker"
}

**Additional Topics:** User Interface

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker"
}

**Additional Topics:** User Interface

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker._packToken

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonusPacker, bonus, *args)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker"
}

**Additional Topics:** User Interface

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers._CurrencyBonusUIPacker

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

**Additional Topics:** User Interface, Progression and Economy

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers._CurrencyBonusUIPacker._getBonusModel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers._CurrencyBonusUIPacker"
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Progression and Economy

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers._CurrencyBonusUIPacker._pack

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers._CurrencyBonusUIPacker"
}

**Additional Topics:** User Interface, Progression and Economy

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers._CurrencyBonusUIPacker._packSingleBonus

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls, bonus, label)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers._CurrencyBonusUIPacker"
}

**Additional Topics:** User Interface, Progression and Economy

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.createTooltipData

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (tooltip=, isSpecial=False, specialAlias=, specialArgs=, isWulfTooltip=False)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.getBattlePassBonusPacker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Logic, User Interface

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.getComp7LightBonusPacker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.getComp7LightEventUIDataPacker

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (event)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.getLocalizedBonusName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (name)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.makeTooltip

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (header=, body=, note=, attention=)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface

### comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.packQuestBonusModelAndTooltipData

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Battle Modes and Scenarios, User Interface, Missions and Objectives

## Relationships

- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.SimpleBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.SimpleBonusUIPacker - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.SimpleBonusUIPacker._packSingleBonus (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.SimpleBonusUIPacker - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.SimpleBonusUIPacker._getBonusModel (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.SimpleBonusUIPacker - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.SimpleBonusUIPacker._pack (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.BaseBonusUIPacker (Runtime class __bases__)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker._TokenBonusUIPacker__getGoldMissionTooltip (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker._getToolTip (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker._getTokenBonusType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker._getTooltipsPackers (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker._getTokenBonusPackers (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker._TokenBonusUIPacker__getBonusFactorTooltip (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker._TokenBonusUIPacker__packComplexToken (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker._getContentId (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker._pack (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker._TokenBonusUIPacker__getPMPointsTooltip (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker._TokenBonusUIPacker__packGoldMissionToken (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker._TokenBonusUIPacker__packRankedToken (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker._isTokenForTooltipValid (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker._packToken (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker._TokenBonusUIPacker__packBonusQuestToken (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker._TokenBonusUIPacker__getComplexToolTip (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker._TokenBonusUIPacker__getRankedPointToolTip (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker._TokenBonusUIPacker__packExchangeRateToken (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.TokenBonusUIPacker._TokenBonusUIPacker__getExchangeRateTooltip (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.Comp7LightDailyQuestUIDataPacker - **INHERITS** -> gui.shared.missions.packers.events.DailyQuestUIDataPacker (Runtime class __bases__)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.Comp7LightDailyQuestUIDataPacker - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.Comp7LightDailyQuestUIDataPacker._packBonuses (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers - **IMPORTS** -> helpers.dependency (Runtime module namespace reference)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.DailyQuestUIDataPacker - **INHERITS** -> gui.shared.missions.packers.events.BattleQuestUIDataPacker (Runtime class __bases__)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.DailyQuestUIDataPacker - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.DailyQuestUIDataPacker._resolveQuestIcon (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.DailyQuestUIDataPacker - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.DailyQuestUIDataPacker.pack (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.IComp7LightProgressionController - **INHERITS** -> skeletons.gui.game_control.IGameController (Runtime class __bases__)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.IComp7LightProgressionController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.IComp7LightProgressionController.getProgressionLevelsData (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.IComp7LightProgressionController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.IComp7LightProgressionController.setSettings (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.IComp7LightProgressionController - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.IComp7LightProgressionController.isFinished (Runtime property descriptor)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.IComp7LightProgressionController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.IComp7LightProgressionController.getPrevPoints (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.IComp7LightProgressionController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.IComp7LightProgressionController.fini (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.IComp7LightProgressionController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.IComp7LightProgressionController.getCurrentStageData (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.IComp7LightProgressionController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.IComp7LightProgressionController.getProgressionData (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.IComp7LightProgressionController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.IComp7LightProgressionController.getProgessionPointsData (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.IComp7LightProgressionController - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.IComp7LightProgressionController.progressionToken (Runtime property descriptor)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.IComp7LightProgressionController - **DECLARES_PROPERTY** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.IComp7LightProgressionController.isEnabled (Runtime property descriptor)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.IComp7LightProgressionController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.IComp7LightProgressionController.getCurPoints (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.IComp7LightProgressionController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.IComp7LightProgressionController.init (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.IComp7LightProgressionController - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.IComp7LightProgressionController.saveCurPoints (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel - **INHERITS** -> gui.impl.gen.view_models.common.missions.bonuses.bonus_model.BonusModel (Runtime class __bases__)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel.setUserName (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel.getItem (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel.getOverlayType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel.getType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel.setItem (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel.setBigIcon (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel.setOverlayType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel.getBigIcon (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel.setType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel.setIsCollectionEntity (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel.getIsCollectionEntity (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel.setItemType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel.getIcon (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel._initialize (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel.getItemType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel.getId (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel.setId (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel.getUserName (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.RewardItemModel.setIcon (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.Currency - **INHERITS** -> shared_utils.CONST_CONTAINER (Runtime class __bases__)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.Currency - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.Currency.currencyExternalName (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.Currency - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.Currency.currencyInternalName (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.Currency - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.Currency.convertExternal (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.Comp7LightTokenBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.TokenBonusUIPacker (Runtime class __bases__)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.Comp7LightTokenBonusUIPacker - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.Comp7LightTokenBonusUIPacker._getTokenBonusType (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.Comp7LightTokenBonusUIPacker - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.Comp7LightTokenBonusUIPacker._getTooltipsPackers (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.Comp7LightTokenBonusUIPacker - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.Comp7LightTokenBonusUIPacker._getTokenBonusPackers (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.Comp7LightTokenBonusUIPacker - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers.Comp7LightTokenBonusUIPacker._Comp7LightTokenBonusUIPacker__getComp7LightProgressionTooltip (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers - **IMPORTS** -> typing (Runtime module namespace reference)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers._CurrencyBonusUIPacker - **INHERITS** -> gui.shared.missions.packers.bonus.SimpleBonusUIPacker (Runtime class __bases__)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers._CurrencyBonusUIPacker - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers._CurrencyBonusUIPacker._packSingleBonus (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers._CurrencyBonusUIPacker - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers._CurrencyBonusUIPacker._getBonusModel (Runtime class dictionary)
- comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers._CurrencyBonusUIPacker - **DECLARES_METHOD** -> comp7_light.gui.impl.lobby.comp7_light_helpers.comp7_light_packers._CurrencyBonusUIPacker._pack (Runtime class dictionary)