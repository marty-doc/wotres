# gui.veh_post_progression.vo_builders.base_page_vos

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.veh_post_progression.vo_builders.base_page_vos
- **Objects:** 8
- **Updated:** 2026-12-02 11:17:47

## Objects

### gui.veh_post_progression.vo_builders.base_page_vos

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/veh_post_progression/vo_builders/base_page_vos.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "R", 
    "backport", 
    "getBaseButtonsVO", 
    "getBaseDataVO", 
    "getBaseTitleVO", 
    "getIconResourceName", 
    "getNationLessName", 
    "getRoleTextWithIcon", 
    "text_styles", 
    "typing"
  ]
}

**Additional Topics:** User Interface, Progression and Economy

### gui.veh_post_progression.vo_builders.base_page_vos.R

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

**Additional Topics:** XML and Game Configuration, User Interface, Progression and Economy, Resources and Configuration

### gui.veh_post_progression.vo_builders.base_page_vos.getBaseButtonsVO

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### gui.veh_post_progression.vo_builders.base_page_vos.getBaseDataVO

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### gui.veh_post_progression.vo_builders.base_page_vos.getBaseTitleVO

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicle)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### gui.veh_post_progression.vo_builders.base_page_vos.getIconResourceName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy, Resources and Configuration

### gui.veh_post_progression.vo_builders.base_page_vos.getNationLessName

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleName)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Progression and Economy

### gui.veh_post_progression.vo_builders.base_page_vos.getRoleTextWithIcon

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (role, roleLabel)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Localization and Text, Progression and Economy

## Relationships

- gui.veh_post_progression.vo_builders.base_page_vos - **IMPORTS** -> gui.impl.backport (Runtime module namespace reference)
- gui.veh_post_progression.vo_builders.base_page_vos - **IMPORTS** -> gui.shared.formatters.text_styles (Runtime module namespace reference)
- gui.veh_post_progression.vo_builders.base_page_vos - **IMPORTS** -> typing (Runtime module namespace reference)