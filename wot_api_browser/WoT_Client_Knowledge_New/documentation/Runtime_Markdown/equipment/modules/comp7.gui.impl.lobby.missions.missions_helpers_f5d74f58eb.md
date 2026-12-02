# comp7.gui.impl.lobby.missions.missions_helpers

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/comp7.gui.impl.lobby.missions.missions_helpers
- **Objects:** 7
- **Updated:** 2026-12-02 10:58:20

## Objects

### comp7.gui.impl.lobby.missions.missions_helpers

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

comp7/scripts/client/comp7/gui/impl/lobby/missions/missions_helpers.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 9, 
  "attribute_names": [
    "Comp7MissionsGuiHelper", 
    "DefaultMissionsGuiHelper", 
    "absolute_import"
  ]
}

**Additional Topics:** User Interface, Missions and Objectives

### comp7.gui.impl.lobby.missions.missions_helpers.Comp7MissionsGuiHelper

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

### comp7.gui.impl.lobby.missions.missions_helpers.Comp7MissionsGuiHelper.isDailyMissionsSupported

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.missions.missions_helpers.Comp7MissionsGuiHelper"
}

**Additional Topics:** User Interface, Missions and Objectives

### comp7.gui.impl.lobby.missions.missions_helpers.Comp7MissionsGuiHelper.isPM3MissionsSupported

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.missions.missions_helpers.Comp7MissionsGuiHelper"
}

**Additional Topics:** User Interface, Missions and Objectives

### comp7.gui.impl.lobby.missions.missions_helpers.DefaultMissionsGuiHelper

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

### comp7.gui.impl.lobby.missions.missions_helpers.DefaultMissionsGuiHelper.isDailyMissionsSupported

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.missions.missions_helpers.DefaultMissionsGuiHelper"
}

**Additional Topics:** User Interface, Missions and Objectives

### comp7.gui.impl.lobby.missions.missions_helpers.DefaultMissionsGuiHelper.isPM3MissionsSupported

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (cls)

**Attributes and Metadata (JSON):**

{
  "owner_class": "comp7.gui.impl.lobby.missions.missions_helpers.DefaultMissionsGuiHelper"
}

**Additional Topics:** User Interface, Missions and Objectives

## Relationships

- comp7.gui.impl.lobby.missions.missions_helpers.DefaultMissionsGuiHelper - **INHERITS** -> gui.impl.lobby.missions.missions_helpers.IMissionsGuiHelper (Runtime class __bases__)
- comp7.gui.impl.lobby.missions.missions_helpers.DefaultMissionsGuiHelper - **DECLARES_METHOD** -> comp7.gui.impl.lobby.missions.missions_helpers.DefaultMissionsGuiHelper.isDailyMissionsSupported (Runtime class dictionary)
- comp7.gui.impl.lobby.missions.missions_helpers.DefaultMissionsGuiHelper - **DECLARES_METHOD** -> comp7.gui.impl.lobby.missions.missions_helpers.DefaultMissionsGuiHelper.isPM3MissionsSupported (Runtime class dictionary)
- comp7.gui.impl.lobby.missions.missions_helpers.Comp7MissionsGuiHelper - **INHERITS** -> gui.impl.lobby.missions.missions_helpers.DefaultMissionsGuiHelper (Runtime class __bases__)
- comp7.gui.impl.lobby.missions.missions_helpers.Comp7MissionsGuiHelper - **DECLARES_METHOD** -> comp7.gui.impl.lobby.missions.missions_helpers.Comp7MissionsGuiHelper.isDailyMissionsSupported (Runtime class dictionary)
- comp7.gui.impl.lobby.missions.missions_helpers.Comp7MissionsGuiHelper - **DECLARES_METHOD** -> comp7.gui.impl.lobby.missions.missions_helpers.Comp7MissionsGuiHelper.isPM3MissionsSupported (Runtime class dictionary)