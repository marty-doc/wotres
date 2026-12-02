# gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** User Interface
- **Identifier:** REPL://module/gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model
- **Objects:** 46
- **Updated:** 2026-12-02 11:09:56

## Objects

### gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/impl/gen/view_models/views/lobby/user_missions/widget/battle_pass_model.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "AppearAnimationState", 
    "BaseBattlePassModel", 
    "BattlePassModel", 
    "Enum", 
    "WidgetState"
  ]
}

### gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.AppearAnimationState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "PLAYED", 
    "READY", 
    "WAITING", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.AppearAnimationState._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.AppearAnimationState"
}

### gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BaseBattlePassModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 11, 
  "attribute_names": [
    "_initialize", 
    "getLevel", 
    "getPointsEarned", 
    "getRewardsHash", 
    "setLevel", 
    "setPointsEarned", 
    "setRewardsHash"
  ], 
  "bases": [
    "frameworks.wulf.view.view_model.ViewModel"
  ]
}

### gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BaseBattlePassModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BaseBattlePassModel"
}

### gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BaseBattlePassModel.getLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BaseBattlePassModel"
}

### gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BaseBattlePassModel.getPointsEarned

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BaseBattlePassModel"
}

### gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BaseBattlePassModel.getRewardsHash

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BaseBattlePassModel"
}

### gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BaseBattlePassModel.setLevel

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BaseBattlePassModel"
}

### gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BaseBattlePassModel.setPointsEarned

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BaseBattlePassModel"
}

### gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BaseBattlePassModel.setRewardsHash

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BaseBattlePassModel"
}

### gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BattlePassModel

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 36, 
  "attribute_names": [
    "_initialize", 
    "getAppearAnimationState", 
    "getChapterID", 
    "getHasExtraChapter", 
    "getIsBought", 
    "getIsExtraChapter", 
    "getIsExtraChapterHighlighted", 
    "getIsHoliday", 
    "getIsPaused", 
    "getLastSeenStateType", 
    "getLevelPoints", 
    "getSeason", 
    "getTimeLeft", 
    "getTooltipID", 
    "getWidgetState", 
    "lastSeenState", 
    "onIntroAnimationPlayed", 
    "onOpenBattlePass", 
    "onWidgetUnmounted", 
    "setAppearAnimationState", 
    "setChapterID", 
    "setHasExtraChapter", 
    "setIsBought", 
    "setIsExtraChapter", 
    "setIsExtraChapterHighlighted", 
    "setIsHoliday", 
    "setIsPaused", 
    "setLevelPoints", 
    "setSeason", 
    "setTimeLeft", 
    "setTooltipID", 
    "setWidgetState"
  ], 
  "bases": [
    "gui.impl.gen.view_models.views.lobby.user_missions.widget.base_battle_pass_model.BaseBattlePassModel"
  ]
}

### gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BattlePassModel._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BattlePassModel"
}

### gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BattlePassModel.getAppearAnimationState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BattlePassModel"
}

### gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BattlePassModel.getChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BattlePassModel"
}

### gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BattlePassModel.getHasExtraChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BattlePassModel"
}

### gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BattlePassModel.getIsBought

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BattlePassModel"
}

### gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BattlePassModel.getIsExtraChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BattlePassModel"
}

### gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BattlePassModel.getIsExtraChapterHighlighted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BattlePassModel"
}

### gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BattlePassModel.getIsHoliday

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BattlePassModel"
}

### gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BattlePassModel.getIsPaused

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BattlePassModel"
}

### gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BattlePassModel.getLastSeenStateType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BattlePassModel"
}

### gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BattlePassModel.getLevelPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BattlePassModel"
}

### gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BattlePassModel.getSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BattlePassModel"
}

### gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BattlePassModel.getTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BattlePassModel"
}

### gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BattlePassModel.getTooltipID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BattlePassModel"
}

### gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BattlePassModel.getWidgetState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BattlePassModel"
}

### gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BattlePassModel.lastSeenState

- Type: property
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "has_deleter": false, 
  "has_getter": true, 
  "has_setter": false, 
  "owner_class": "gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BattlePassModel"
}

### gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BattlePassModel.setAppearAnimationState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BattlePassModel"
}

### gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BattlePassModel.setChapterID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BattlePassModel"
}

### gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BattlePassModel.setHasExtraChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BattlePassModel"
}

### gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BattlePassModel.setIsBought

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BattlePassModel"
}

### gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BattlePassModel.setIsExtraChapter

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BattlePassModel"
}

### gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BattlePassModel.setIsExtraChapterHighlighted

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BattlePassModel"
}

### gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BattlePassModel.setIsHoliday

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BattlePassModel"
}

### gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BattlePassModel.setIsPaused

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BattlePassModel"
}

### gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BattlePassModel.setLevelPoints

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BattlePassModel"
}

### gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BattlePassModel.setSeason

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BattlePassModel"
}

### gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BattlePassModel.setTimeLeft

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BattlePassModel"
}

### gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BattlePassModel.setTooltipID

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BattlePassModel"
}

### gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BattlePassModel.setWidgetState

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self, value)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BattlePassModel"
}

### gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.Enum

- Type: class
- Evidence Levels: CONFIRMED

**Documentation:**

Generic enumeration.

    Derive from this class to define new enumerations.

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "_convert", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_", 
    "name", 
    "value"
  ], 
  "bases": [
    "__builtin__.object"
  ]
}

### gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.Enum._convert

- Type: method
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.Enum"
}

### gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.Enum._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.Enum"
}

### gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.WidgetState

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "COMPLETED", 
    "INTRO", 
    "PROGRESSION", 
    "_member_map_", 
    "_member_names_", 
    "_member_type_", 
    "_value2member_map_"
  ], 
  "bases": [
    "enum.Enum"
  ]
}

### gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.WidgetState._member_type_

- Type: method
- Evidence Levels: CONFIRMED

**Documentation:**

The most base type

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.WidgetState"
}

## Relationships

- gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.WidgetState - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.WidgetState - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.WidgetState._member_type_ (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.AppearAnimationState - **INHERITS** -> enum.Enum (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.AppearAnimationState - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.AppearAnimationState._member_type_ (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BattlePassModel - **INHERITS** -> gui.impl.gen.view_models.views.lobby.user_missions.widget.base_battle_pass_model.BaseBattlePassModel (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BattlePassModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BattlePassModel.getIsExtraChapterHighlighted (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BattlePassModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BattlePassModel.getIsExtraChapter (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BattlePassModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BattlePassModel.getWidgetState (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BattlePassModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BattlePassModel.setIsBought (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BattlePassModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BattlePassModel.getIsPaused (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BattlePassModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BattlePassModel.setIsPaused (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BattlePassModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BattlePassModel.getTooltipID (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BattlePassModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BattlePassModel.setIsExtraChapter (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BattlePassModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BattlePassModel.setSeason (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BattlePassModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BattlePassModel.getLevelPoints (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BattlePassModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BattlePassModel.getIsBought (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BattlePassModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BattlePassModel.setHasExtraChapter (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BattlePassModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BattlePassModel.getAppearAnimationState (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BattlePassModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BattlePassModel.setIsExtraChapterHighlighted (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BattlePassModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BattlePassModel.setAppearAnimationState (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BattlePassModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BattlePassModel.getHasExtraChapter (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BattlePassModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BattlePassModel.getLastSeenStateType (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BattlePassModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BattlePassModel.setChapterID (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BattlePassModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BattlePassModel.setWidgetState (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BattlePassModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BattlePassModel.getSeason (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BattlePassModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BattlePassModel.getTimeLeft (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BattlePassModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BattlePassModel.getIsHoliday (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BattlePassModel - **DECLARES_PROPERTY** -> gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BattlePassModel.lastSeenState (Runtime property descriptor)
- gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BattlePassModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BattlePassModel.setTimeLeft (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BattlePassModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BattlePassModel.setIsHoliday (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BattlePassModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BattlePassModel._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BattlePassModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BattlePassModel.setLevelPoints (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BattlePassModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BattlePassModel.getChapterID (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BattlePassModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BattlePassModel.setTooltipID (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.Enum - **INHERITS** -> __builtin__.object (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.Enum - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.Enum._member_type_ (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.Enum - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.Enum._convert (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BaseBattlePassModel - **INHERITS** -> frameworks.wulf.view.view_model.ViewModel (Runtime class __bases__)
- gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BaseBattlePassModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BaseBattlePassModel.getRewardsHash (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BaseBattlePassModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BaseBattlePassModel.setLevel (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BaseBattlePassModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BaseBattlePassModel.getLevel (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BaseBattlePassModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BaseBattlePassModel.getPointsEarned (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BaseBattlePassModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BaseBattlePassModel.setRewardsHash (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BaseBattlePassModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BaseBattlePassModel._initialize (Runtime class dictionary)
- gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BaseBattlePassModel - **DECLARES_METHOD** -> gui.impl.gen.view_models.views.lobby.user_missions.widget.battle_pass_model.BaseBattlePassModel.setPointsEarned (Runtime class dictionary)