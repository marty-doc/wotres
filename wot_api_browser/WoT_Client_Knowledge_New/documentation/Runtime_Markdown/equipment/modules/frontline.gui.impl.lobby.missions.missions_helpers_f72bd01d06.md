# frontline.gui.impl.lobby.missions.missions_helpers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/frontline.gui.impl.lobby.missions.missions_helpers
- **Objects:** 7
- **Updated:** 2026-12-02 10:59:12

## Objects

### frontline.gui.impl.lobby.missions.missions_helpers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

frontline/scripts/client/frontline/gui/impl/lobby/missions/missions_helpers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "DefaultMissionsGuiHelper", 
    "FrontlineMissionsGuiHelper", 
    "absolute_import"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives

### frontline.gui.impl.lobby.missions.missions_helpers.DefaultMissionsGuiHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "isDailyMissionsSupported", 
    "isPM3MissionsSupported"
  ], 
  "bases": [
    "gui.impl.lobby.missions.missions_helpers.IMissionsGuiHelper"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives

### frontline.gui.impl.lobby.missions.missions_helpers.DefaultMissionsGuiHelper.isDailyMissionsSupported

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.missions.missions_helpers.DefaultMissionsGuiHelper"
}

**Additional Topics:** User Interface, Missions and Objectives

### frontline.gui.impl.lobby.missions.missions_helpers.DefaultMissionsGuiHelper.isPM3MissionsSupported

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.missions.missions_helpers.DefaultMissionsGuiHelper"
}

**Additional Topics:** User Interface, Missions and Objectives

### frontline.gui.impl.lobby.missions.missions_helpers.FrontlineMissionsGuiHelper

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 4, 
  "attribute_names": [
    "isDailyMissionsSupported", 
    "isPM3MissionsSupported"
  ], 
  "bases": [
    "gui.impl.lobby.missions.missions_helpers.DefaultMissionsGuiHelper"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives

### frontline.gui.impl.lobby.missions.missions_helpers.FrontlineMissionsGuiHelper.isDailyMissionsSupported

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.missions.missions_helpers.FrontlineMissionsGuiHelper"
}

**Additional Topics:** User Interface, Missions and Objectives

### frontline.gui.impl.lobby.missions.missions_helpers.FrontlineMissionsGuiHelper.isPM3MissionsSupported

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "frontline.gui.impl.lobby.missions.missions_helpers.FrontlineMissionsGuiHelper"
}

**Additional Topics:** User Interface, Missions and Objectives

## Relationships

- frontline.gui.impl.lobby.missions.missions_helpers.DefaultMissionsGuiHelper - **INHERITS** -> gui.impl.lobby.missions.missions_helpers.IMissionsGuiHelper (Runtime class __bases__)
- frontline.gui.impl.lobby.missions.missions_helpers.DefaultMissionsGuiHelper - **DECLARES_METHOD** -> frontline.gui.impl.lobby.missions.missions_helpers.DefaultMissionsGuiHelper.isDailyMissionsSupported (Runtime class dictionary)
- frontline.gui.impl.lobby.missions.missions_helpers.DefaultMissionsGuiHelper - **DECLARES_METHOD** -> frontline.gui.impl.lobby.missions.missions_helpers.DefaultMissionsGuiHelper.isPM3MissionsSupported (Runtime class dictionary)
- frontline.gui.impl.lobby.missions.missions_helpers.FrontlineMissionsGuiHelper - **INHERITS** -> gui.impl.lobby.missions.missions_helpers.DefaultMissionsGuiHelper (Runtime class __bases__)
- frontline.gui.impl.lobby.missions.missions_helpers.FrontlineMissionsGuiHelper - **DECLARES_METHOD** -> frontline.gui.impl.lobby.missions.missions_helpers.FrontlineMissionsGuiHelper.isDailyMissionsSupported (Runtime class dictionary)
- frontline.gui.impl.lobby.missions.missions_helpers.FrontlineMissionsGuiHelper - **DECLARES_METHOD** -> frontline.gui.impl.lobby.missions.missions_helpers.FrontlineMissionsGuiHelper.isPM3MissionsSupported (Runtime class dictionary)