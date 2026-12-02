# comp7.helpers.tips

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/comp7.helpers.tips
- **Objects:** 11
- **Updated:** 2026-12-02 10:58:27

## Objects

### comp7.helpers.tips

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7/scripts/client/comp7/helpers/tips.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "ARENA_GUI_TYPE", 
    "Comp7BaseTipsCriteria", 
    "Comp7TipsCriteria", 
    "_COMP7_TIPS_PATTERN", 
    "_comp7Tips", 
    "absolute_import", 
    "readTips", 
    "typing"
  ]
}

### comp7.helpers.tips.ARENA_GUI_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 7, 
  "attribute_names": [
    "COMP7", 
    "COMP7_RANGE", 
    "TOURNAMENT_COMP7", 
    "TRAINING_COMP7", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.ARENA_GUI_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Battle Logic

### comp7.helpers.tips.Comp7BaseTipsCriteria

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 8, 
  "attribute_names": [
    "_getRegularTips", 
    "_getSubModeTips", 
    "_getTargetList", 
    "_sessionProvider"
  ], 
  "bases": [
    "helpers.tips.TipsCriteria"
  ]
}

### comp7.helpers.tips.Comp7BaseTipsCriteria._getRegularTips

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.helpers.tips.Comp7BaseTipsCriteria"
}

### comp7.helpers.tips.Comp7BaseTipsCriteria._getSubModeTips

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.helpers.tips.Comp7BaseTipsCriteria"
}

**Additional Topics:** Battle Modes and Scenarios

### comp7.helpers.tips.Comp7BaseTipsCriteria._getTargetList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.helpers.tips.Comp7BaseTipsCriteria"
}

### comp7.helpers.tips.Comp7TipsCriteria

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "_getArenaGuiType", 
    "_getRegularTips"
  ], 
  "bases": [
    "comp7_core.helpers.tips.Comp7BaseTipsCriteria"
  ]
}

### comp7.helpers.tips.Comp7TipsCriteria._getArenaGuiType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.helpers.tips.Comp7TipsCriteria"
}

**Additional Topics:** Battle Logic

### comp7.helpers.tips.Comp7TipsCriteria._getRegularTips

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.helpers.tips.Comp7TipsCriteria"
}

### comp7.helpers.tips._COMP7_TIPS_PATTERN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

^(comp7(Core|Ranked)\d+$)

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### comp7.helpers.tips.readTips

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (pattern)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- comp7.helpers.tips.ARENA_GUI_TYPE - **INHERITS** -> constants.ARENA_GUI_TYPE (Runtime class __bases__)
- comp7.helpers.tips.ARENA_GUI_TYPE - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- comp7.helpers.tips - **IMPORTS** -> typing (Runtime module namespace reference)
- comp7.helpers.tips.Comp7TipsCriteria - **INHERITS** -> comp7_core.helpers.tips.Comp7BaseTipsCriteria (Runtime class __bases__)
- comp7.helpers.tips.Comp7TipsCriteria - **DECLARES_METHOD** -> comp7.helpers.tips.Comp7TipsCriteria._getRegularTips (Runtime class dictionary)
- comp7.helpers.tips.Comp7TipsCriteria - **DECLARES_METHOD** -> comp7.helpers.tips.Comp7TipsCriteria._getArenaGuiType (Runtime class dictionary)
- comp7.helpers.tips.Comp7BaseTipsCriteria - **INHERITS** -> helpers.tips.TipsCriteria (Runtime class __bases__)
- comp7.helpers.tips.Comp7BaseTipsCriteria - **DECLARES_METHOD** -> comp7.helpers.tips.Comp7BaseTipsCriteria._getRegularTips (Runtime class dictionary)
- comp7.helpers.tips.Comp7BaseTipsCriteria - **DECLARES_METHOD** -> comp7.helpers.tips.Comp7BaseTipsCriteria._getTargetList (Runtime class dictionary)
- comp7.helpers.tips.Comp7BaseTipsCriteria - **DECLARES_METHOD** -> comp7.helpers.tips.Comp7BaseTipsCriteria._getSubModeTips (Runtime class dictionary)