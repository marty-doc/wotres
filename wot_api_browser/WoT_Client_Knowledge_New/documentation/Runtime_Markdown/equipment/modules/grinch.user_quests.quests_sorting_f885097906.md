# grinch.user_quests.quests_sorting

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/grinch.user_quests.quests_sorting
- **Objects:** 5
- **Updated:** 2026-12-02 11:00:32

## Objects

### grinch.user_quests.quests_sorting

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

grinch/scripts/client/grinch/user_quests/quests_sorting.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 12, 
  "attribute_names": [
    "WINTER_RAID_GROUP_ID", 
    "absolute_import", 
    "registerGrinchQuestsSorting", 
    "registerQuestsGroupSortingFunc", 
    "statusOrderedQuestsSortFunc", 
    "typing"
  ]
}

**Additional Topics:** Missions and Objectives

### grinch.user_quests.quests_sorting.WINTER_RAID_GROUP_ID

- Type: constant
- Evidence Levels: CONFIRMED

**Representation:**

winter_raid

**Attributes and Metadata (JSON):**

{
  "value_type": "__builtin__.str"
}

**Additional Topics:** Missions and Objectives

### grinch.user_quests.quests_sorting.registerGrinchQuestsSorting

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives

### grinch.user_quests.quests_sorting.registerQuestsGroupSortingFunc

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (groupID, sortFunc)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives

### grinch.user_quests.quests_sorting.statusOrderedQuestsSortFunc

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (q)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Missions and Objectives

## Relationships

- grinch.user_quests.quests_sorting - **IMPORTS** -> typing (Runtime module namespace reference)