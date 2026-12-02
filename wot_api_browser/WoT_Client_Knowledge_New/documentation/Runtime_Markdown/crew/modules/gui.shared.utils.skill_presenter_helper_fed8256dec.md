# gui.shared.utils.skill_presenter_helper

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Crew and Skills
- **Identifier:** REPL://module/gui.shared.utils.skill_presenter_helper
- **Objects:** 15
- **Updated:** 2026-12-02 11:17:33

## Objects

### gui.shared.utils.skill_presenter_helper

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/shared/utils/skill_presenter_helper.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 23, 
  "attribute_names": [
    "EMPTY_STRING", 
    "LOG_WARNING", 
    "R", 
    "absolute_import", 
    "backport", 
    "getSkillAltDescription", 
    "getSkillAltInfo", 
    "getSkillBigIconPath", 
    "getSkillCurrentLvlDescription", 
    "getSkillDescrArgs", 
    "getSkillIconName", 
    "getSkillMaxLvlDescription", 
    "getSkillTypeName", 
    "getSkillUserDescription", 
    "getSkillUserName", 
    "getSkillsConfig", 
    "typing"
  ]
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.utils.skill_presenter_helper.EMPTY_STRING

- Type: constant
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.utils.skill_presenter_helper.LOG_WARNING

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (msg, *kargs, **kwargs)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Logging and Diagnostics

### gui.shared.utils.skill_presenter_helper.R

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

**Additional Topics:** XML and Game Configuration, Equipment and Consumables, User Interface, Resources and Configuration

### gui.shared.utils.skill_presenter_helper.getSkillAltDescription

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (skillName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.utils.skill_presenter_helper.getSkillAltInfo

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (skillName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.utils.skill_presenter_helper.getSkillBigIconPath

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, File System and Packages, User Interface

### gui.shared.utils.skill_presenter_helper.getSkillCurrentLvlDescription

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (skillName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.utils.skill_presenter_helper.getSkillDescrArgs

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (skillName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.utils.skill_presenter_helper.getSkillIconName

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.utils.skill_presenter_helper.getSkillMaxLvlDescription

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (skillName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.utils.skill_presenter_helper.getSkillTypeName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (skillName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.utils.skill_presenter_helper.getSkillUserDescription

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (skillName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.utils.skill_presenter_helper.getSkillUserName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (skillName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface

### gui.shared.utils.skill_presenter_helper.getSkillsConfig

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Equipment and Consumables, User Interface, Resources and Configuration

## Relationships

- gui.shared.utils.skill_presenter_helper - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.shared.utils.skill_presenter_helper - **IMPORTS** -> typing (Runtime module namespace reference)