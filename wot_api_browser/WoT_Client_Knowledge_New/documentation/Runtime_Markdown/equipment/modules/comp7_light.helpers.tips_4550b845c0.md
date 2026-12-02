# comp7_light.helpers.tips

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/comp7_light.helpers.tips
- **Objects:** 11
- **Updated:** 2026-12-02 10:58:47

## Objects

### comp7_light.helpers.tips

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7_light/scripts/client/comp7_light/helpers/tips.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 14, 
  "attribute_names": [
    "ARENA_GUI_TYPE", 
    "Comp7BaseTipsCriteria", 
    "Comp7LightTipsCriteria", 
    "_COMP7_LIGHT_TIPS_PATTERN", 
    "_comp7LightTips", 
    "absolute_import", 
    "readTips", 
    "typing"
  ]
}

### comp7_light.helpers.tips.ARENA_GUI_TYPE

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "COMP7_LIGHT", 
    "_extra_attrs"
  ], 
  "bases": [
    "constants.ARENA_GUI_TYPE", 
    "constants_utils.ConstInjector"
  ]
}

**Additional Topics:** Battle Logic

### comp7_light.helpers.tips.Comp7BaseTipsCriteria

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

### comp7_light.helpers.tips.Comp7BaseTipsCriteria._getRegularTips

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.helpers.tips.Comp7BaseTipsCriteria"
}

### comp7_light.helpers.tips.Comp7BaseTipsCriteria._getSubModeTips

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.helpers.tips.Comp7BaseTipsCriteria"
}

**Additional Topics:** Battle Modes and Scenarios

### comp7_light.helpers.tips.Comp7BaseTipsCriteria._getTargetList

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.helpers.tips.Comp7BaseTipsCriteria"
}

### comp7_light.helpers.tips.Comp7LightTipsCriteria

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

### comp7_light.helpers.tips.Comp7LightTipsCriteria._getArenaGuiType

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.helpers.tips.Comp7LightTipsCriteria"
}

**Additional Topics:** Battle Logic

### comp7_light.helpers.tips.Comp7LightTipsCriteria._getRegularTips

- Type: method
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7_light.helpers.tips.Comp7LightTipsCriteria"
}

### comp7_light.helpers.tips._COMP7_LIGHT_TIPS_PATTERN

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

^(comp7(Core|Light)\d+$)

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

### comp7_light.helpers.tips.readTips

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (pattern)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

## Relationships

- comp7_light.helpers.tips.ARENA_GUI_TYPE - **INHERITS** -> constants.ARENA_GUI_TYPE (Runtime class __bases__)
- comp7_light.helpers.tips.ARENA_GUI_TYPE - **INHERITS** -> constants_utils.ConstInjector (Runtime class __bases__)
- comp7_light.helpers.tips - **IMPORTS** -> typing (Runtime module namespace reference)
- comp7_light.helpers.tips.Comp7LightTipsCriteria - **INHERITS** -> comp7_core.helpers.tips.Comp7BaseTipsCriteria (Runtime class __bases__)
- comp7_light.helpers.tips.Comp7LightTipsCriteria - **DECLARES_METHOD** -> comp7_light.helpers.tips.Comp7LightTipsCriteria._getRegularTips (Runtime class dictionary)
- comp7_light.helpers.tips.Comp7LightTipsCriteria - **DECLARES_METHOD** -> comp7_light.helpers.tips.Comp7LightTipsCriteria._getArenaGuiType (Runtime class dictionary)
- comp7_light.helpers.tips.Comp7BaseTipsCriteria - **INHERITS** -> helpers.tips.TipsCriteria (Runtime class __bases__)
- comp7_light.helpers.tips.Comp7BaseTipsCriteria - **DECLARES_METHOD** -> comp7_light.helpers.tips.Comp7BaseTipsCriteria._getRegularTips (Runtime class dictionary)
- comp7_light.helpers.tips.Comp7BaseTipsCriteria - **DECLARES_METHOD** -> comp7_light.helpers.tips.Comp7BaseTipsCriteria._getTargetList (Runtime class dictionary)
- comp7_light.helpers.tips.Comp7BaseTipsCriteria - **DECLARES_METHOD** -> comp7_light.helpers.tips.Comp7BaseTipsCriteria._getSubModeTips (Runtime class dictionary)