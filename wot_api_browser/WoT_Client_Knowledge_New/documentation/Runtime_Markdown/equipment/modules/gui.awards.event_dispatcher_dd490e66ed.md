# gui.awards.event_dispatcher

- **Source:** REPL
- **Source Status:** CONFIRMED
- **Topic:** Equipment and Consumables
- **Identifier:** REPL://module/gui.awards.event_dispatcher
- **Objects:** 11
- **Updated:** 2026-12-02 11:03:52

## Objects

### gui.awards.event_dispatcher

- Type: module
- Evidence Levels: CONFIRMED

**Representation:**

scripts/client/gui/awards/event_dispatcher.pyc

**Attributes and Metadata (JSON):**

{
  "attribute_count": 16, 
  "attribute_names": [
    "DynamicRewardWindow", 
    "showAwardWindow", 
    "showBoosterAward", 
    "showClanJoinAward", 
    "showDynamicAward", 
    "showRecruiterAward", 
    "showTelecomAward", 
    "showVehicleCollectorAward", 
    "showVehicleCollectorOfEverythingAward", 
    "specialAwards"
  ]
}

**Additional Topics:** Events and Handlers, User Interface

### gui.awards.event_dispatcher.DynamicRewardWindow

- Type: class
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "attribute_count": 6, 
  "attribute_names": [
    "_eventName", 
    "_initialize"
  ], 
  "bases": [
    "gui.impl.lobby.reward_window.RewardWindowBase"
  ]
}

**Additional Topics:** User Interface, Crew and Skills, Events and Handlers, Progression and Economy

### gui.awards.event_dispatcher.DynamicRewardWindow._initialize

- Type: method
- Evidence Levels: CONFIRMED
- Signature: (self)

**Attributes and Metadata (JSON):**

{
  "owner_class": "gui.awards.event_dispatcher.DynamicRewardWindow"
}

**Additional Topics:** User Interface, Crew and Skills, Events and Handlers, Progression and Economy

### gui.awards.event_dispatcher.showAwardWindow

- Type: function
- Evidence Levels: CONFIRMED

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** User Interface, Events and Handlers

### gui.awards.event_dispatcher.showBoosterAward

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (booster)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface

### gui.awards.event_dispatcher.showClanJoinAward

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (clanAbbrev, clanName, clanDbID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Clans and Team Play, Events and Handlers, User Interface

### gui.awards.event_dispatcher.showDynamicAward

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (eventName, bonuses)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface

### gui.awards.event_dispatcher.showRecruiterAward

- Type: function
- Evidence Levels: CONFIRMED
- Signature: ()

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface

### gui.awards.event_dispatcher.showTelecomAward

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (vehicleDesrs, bundleID, hasCrew, hasBrotherhood)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface

### gui.awards.event_dispatcher.showVehicleCollectorAward

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (nationID)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

### gui.awards.event_dispatcher.showVehicleCollectorOfEverythingAward

- Type: function
- Evidence Levels: CONFIRMED
- Signature: (*args)

**Attributes and Metadata (JSON):**

{
  "callable": true
}

**Additional Topics:** Events and Handlers, User Interface, Vehicles

## Relationships

- gui.awards.event_dispatcher - **IMPORTS** -> gui.awards.special_achievement_awards (Runtime module namespace reference)
- gui.awards.event_dispatcher.DynamicRewardWindow - **INHERITS** -> gui.impl.lobby.reward_window.RewardWindowBase (Runtime class __bases__)
- gui.awards.event_dispatcher.DynamicRewardWindow - **DECLARES_METHOD** -> gui.awards.event_dispatcher.DynamicRewardWindow._initialize (Runtime class dictionary)